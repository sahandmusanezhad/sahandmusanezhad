#!/usr/bin/env python3
"""Draw the profile's live skyline from GitHub data: one building for each of the last 53 weeks.

Runs in GitHub Actions with nothing but the standard library. The night it draws (sky, mountain, car) is art/night.py
and art/car.py, the same code that draws the README's other scenes, and its lettering is art/glyphs.json, outlines of
Big Shoulders and Barlow Condensed (both SIL Open Font License), so it looks the same in every browser.

    GITHUB_TOKEN=... python3 profile_stats.py --user <login> --out dist/skyline.svg
    python3 profile_stats.py --demo --out skyline-demo.svg      # offline preview
"""
import argparse
import datetime as dt
import json
import os
import random
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ART = Path(__file__).resolve().parents[2] / "art"
sys.path.insert(0, str(ART))
import car as car_art      # noqa: E402  (art/ is not a package on the path until the line above)
import night               # noqa: E402

QUERY = """
query($login: String!) {
  user(login: $login) {
    followers { totalCount }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC,
                 orderBy: {field: STARGAZERS, direction: DESC}) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name } }
        }
      }
    }
    contributionsCollection {
      totalPullRequestContributions
      restrictedContributionsCount
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""
# Used when the token may not read everything above: contributions only.
QUERY_MIN = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""
# Notebook output and generated markup say little about what someone writes.
SKIP_LANGUAGES = {"Jupyter Notebook", "HTML", "CSS"}

GLYPHS = json.loads((ART / "glyphs.json").read_text(encoding="utf-8"))


class QueryError(RuntimeError):
    pass


def passing(errors):
    """Whether GraphQL's errors are GitHub's own trouble, which can pass: over the rate limit, or "Something went wrong
    while executing your query". Both come with a 200, so the HTTP status does not tell them from a refused query."""
    return any(e.get("type") in ("RATE_LIMITED", "RATE_LIMIT") or e.get("message", "").startswith("Something went wrong")
               for e in errors)


def fetch(login, token):
    try:
        return _fetch(QUERY, login, token)
    except QueryError as e:
        print(f"full query refused ({e}); falling back to contributions only", file=sys.stderr)
        return _fetch(QUERY_MIN, login, token)


def _fetch(query, login, token):
    body = json.dumps({"query": query, "variables": {"login": login}}).encode()
    last = None
    attempts = 4
    for attempt in range(attempts):
        req = urllib.request.Request("https://api.github.com/graphql", data=body, headers={
            "Authorization": f"bearer {token}", "Content-Type": "application/json",
            "User-Agent": "profile-stats"})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                data = json.load(r)
            if data.get("errors"):
                if any(e.get("type") == "NOT_FOUND" and e.get("path") == ["user"] for e in data["errors"]):
                    raise SystemExit(f"no such user: {login}")
                last = QueryError(json.dumps(data["errors"])[:500])
                if not passing(data["errors"]):
                    raise last
            else:
                return data["data"]["user"]
        except QueryError:
            raise
        except urllib.error.HTTPError as e:
            # A rate limit (403, 429) or a 5xx can pass; a bad token (401), a wrong
            # URL (404) or a refused query (400, 422) gets the same answer next time.
            if e.code < 500 and e.code not in (403, 429):
                raise SystemExit(f"GitHub API refused the request: {e}")
            last = e
        except Exception as e:  # network blips and timeouts are worth a retry
            last = e
        if attempt + 1 < attempts:  # after the last try there is nothing left to wait for
            time.sleep(2 ** attempt * 3)
    if isinstance(last, QueryError):  # a smaller query may still get through
        raise last
    raise SystemExit(f"GitHub API failed: {last}")


def summarize(user):
    cal = user["contributionsCollection"]["contributionCalendar"]
    days = [(d["date"], d["contributionCount"]) for w in cal["weeks"] for d in w["contributionDays"]]
    weeks = [(w["contributionDays"][0]["date"], sum(d["contributionCount"] for d in w["contributionDays"]),
              sum(1 for d in w["contributionDays"] if d["contributionCount"]))
             for w in cal["weeks"] if w["contributionDays"]]
    counts = [c for _, c in days]
    i = len(counts) - 1
    if i >= 0 and counts[i] == 0:      # today is not over yet
        i -= 1
    current = 0
    while i >= 0 and counts[i] > 0:
        current += 1
        i -= 1
    longest = run = 0
    for c in counts:
        run = run + 1 if c > 0 else 0
        longest = max(longest, run)
    langs = {}
    stars = 0
    repos = user.get("repositories") or {"totalCount": None, "nodes": []}
    for repo in repos["nodes"]:
        stars += repo["stargazerCount"]
        for e in repo["languages"]["edges"]:
            name = e["node"]["name"]
            if name in SKIP_LANGUAGES:
                continue
            langs[name] = langs.get(name, 0) + e["size"]
    # The job's token sees public repositories only. The calendar still counts private work, the pull requests do not,
    # so while some of the year is hidden their number would be a fraction passed off as the whole.
    made = user["contributionsCollection"]
    prs = None if made.get("restrictedContributionsCount") else made.get("totalPullRequestContributions")
    total = sum(langs.values()) or 1
    top = sorted(langs.items(), key=lambda kv: -kv[1])[:3]
    return dict(
        total=cal["totalContributions"], current=current, longest=longest, weeks=weeks[-53:],
        active=sum(1 for c in counts if c > 0),
        stars=stars if repos["totalCount"] is not None else None,
        followers=(user.get("followers") or {}).get("totalCount"),
        prs=prs,
        langs=[(n, s / total) for n, s in top if s / total >= 0.01],
        updated=days[-1][0] if days else dt.date.today().isoformat())


# ------------------------------------------------------------------ drawing
W, H = 1280, 560
STREET = 452                      # where the buildings stand
LEFT, RIGHT = 40, W - 40          # the 53 weeks run between these
HEADLINE, LABEL = "BigShoulders-900", "BarlowCondensed-600"


def width(font, s, size):
    f = GLYPHS[font]
    return sum(f.get(ch, f.get("?", [0, ""]))[0] for ch in s) * size / 100


def text(used, font, s, size, x, y, anchor="start", fill=night.PAPER, extra=""):
    """A line of text as <use> references to glyph outlines; `used` collects the glyphs to define."""
    f, x = GLYPHS[font], x - {"start": 0, "middle": .5, "end": 1}[anchor] * width(font, s, size)
    parts, cx = [], 0.0
    for ch in s:
        ch = ch if ch in f else "?"
        if f[ch][1]:
            used.add((font, ch))
            parts.append(f'<use href="#{font[:2]}{ord(ch):x}" x="{night.num(cx)}"/>')
        cx += f[ch][0]
    return f'<g transform="translate({night.num(x)} {night.num(y)}) scale({size / 100:.4f})" fill="{fill}"{extra}>{"".join(parts)}</g>'


def count(n, noun):
    """'1 day', '15 days'."""
    return f"{n:,} {noun}" if n == 1 else f"{n:,} {noun}s"


def facts(s):
    """The lines beside the headline: only what is there to say."""
    streak = f"{count(s['current'], 'day')} in a row right now, {s['longest']} at best" if s["current"] >= 2 else f"{count(s['longest'], 'day')} in a row at best"
    lines = [f"{count(s['active'], 'active day')}, {streak}"]
    more = [count(v, noun) for v, noun in ((s["prs"], "pull request"), (s["stars"], "star"), (s["followers"], "follower")) if v]
    if more:
        lines.append(", ".join(more))
    if len(s["langs"]) > 1:            # "Python 100%" tells nobody anything
        lines.append(", ".join(f"{name} {round(100 * share)}%" for name, share in s["langs"]))
    return lines


def building(rng, x, w, h, lit_share):
    """One week: (its outline, its lit windows, its dark ones)."""
    top = STREET - h
    d = f"M{night.num(x)} {STREET}V{night.num(top)}"
    roof = rng.random()
    if h > 60 and roof < .3:                                   # a stepped roof
        d += f"H{night.num(x + w * .22)}V{night.num(top - 9)}H{night.num(x + w * .78)}V{night.num(top)}"
    elif h > 40 and roof < .5:                                 # a water tank
        d += f"H{night.num(x + w * .55)}V{night.num(top - 7)}H{night.num(x + w * .85)}V{night.num(top)}"
    d += f"H{night.num(x + w)}V{STREET}Z"
    lit, dark, cols = [], [], 3
    pane, gap = (w - 8) / cols - 2.2, (w - 8) / cols
    for r in range(int((h - 10) // 10)):
        for c in range(cols):
            cell = (x + 4 + c * gap + 1.1, top + 7 + r * 10, pane, 5.6)
            (lit if rng.random() < lit_share else dark).append(cell)
    if not lit and dark:
        lit.append(dark.pop(rng.randrange(len(dark))))         # a week with a contribution always has a light on
    return d, lit, dark


def render(s):
    used, rng = set(), random.Random(53)
    weeks = s["weeks"]
    step = (RIGHT - LEFT) / max(len(weeks), 1)
    most = max([w[1] for w in weeks] + [1])
    o = [f'<rect width="{W}" height="{H}" fill="url(#sky)"/>', night.stars(rng, W, 230, 70),
         f'<ellipse cx="760" cy="{STREET - 40}" rx="700" ry="260" fill="url(#sun)"/>', night.mountain(975, 150, STREET + 2, half=620, nx=40, nz=9, seed=5),
         f'<path d="M0 {STREET}H{W}V{H}H0Z" fill="#0A0C24"/>']

    # empty weeks are open ground with a tree or two; the city stands where the work was
    groups, lit_groups, dark_all, trees, ticks, last_month, last_x = [], [[] for _ in range(6)], [], [], [], None, -99
    tall = None
    for i, (start, c, *rest) in enumerate(weeks):
        x, days = LEFT + i * step, rest[0] if rest else (7 if c else 0)
        if c:
            h = 24 + 170 * (c / most) ** .5                    # square root: one huge week does not flatten the rest
            d, lit, dark = building(rng, x + 1, step - 2, h, .12 + .8 * days / 7)
            groups.append(f'<path class="rise" style="animation-delay:{i * 26}ms" d="{d}" fill="{("#0B1030", "#10153A", "#0D1234")[i % 3]}"/>')
            for cell in lit:
                lit_groups[rng.randrange(6)].append(cell)
            dark_all += dark
            if c == most and tall is None:
                tall = (x + step / 2, STREET - h, c)
        elif rng.random() < .55:
            t, k = x + rng.uniform(3, step - 3), rng.uniform(.7, 1.25)
            trees.append(f"M{night.num(t)} {STREET}v{night.num(-6 * k)}h-{night.num(4.500 * k)}l{night.num(4.500 * k)} {night.num(-15 * k)}l{night.num(4.500 * k)} {night.num(15 * k)}h-{night.num(4.500 * k)}")
        month = start[:7]
        if month != last_month:
            if last_month is not None and x - last_x > 58 and x < RIGHT - 24:
                ticks.append(text(used, LABEL, dt.date(int(start[:4]), int(start[5:7]), 1).strftime("%b"), 25, x, H - 22, fill="#C9BFD6"))
                last_x = x
            last_month = month
    o.append(f'<path d="{"".join(trees)}" fill="#141A44" stroke="#141A44" stroke-width="1.4" stroke-linejoin="round"/>')
    o += groups
    o.append(f'<g class="windows"><path d="{night.rects(dark_all)}" fill="#1D2450"/>')
    for i, cells in enumerate(lit_groups):
        o.append(f'<path class="{"bk" if i == 5 else "on"}" style="animation-delay:{1.5 + i * .16:.2f}s" d="{night.rects(cells)}" fill="{(night.AMBER, night.PALE, night.AMBER, "#FFD28A", night.AMBER, night.PALE)[i]}"/>')
    o.append("</g>")
    if tall:                                                   # a billboard on its roof, so the figure reads over sky and snow alike
        x, y, c = tall
        label = f"Busiest week: {c:,}"
        bw = width(LABEL, label, 28) + 34
        bx = min(max(x - bw / 2, 26), W - 26 - bw)
        o.append(f'<path d="M{night.num(x - 7)} {night.num(y + 1)}v-12M{night.num(x + 7)} {night.num(y + 1)}v-12" stroke="#0B1030" stroke-width="3"/>'
                 f'<rect x="{night.num(bx)}" y="{night.num(y - 52)}" width="{night.num(bw)}" height="42" rx="5" fill="#0B1030"/>'
                 f'<rect x="{night.num(bx + 4)}" y="{night.num(y - 48)}" width="{night.num(bw - 8)}" height="34" rx="3" stroke="{night.AMBER}" stroke-width="1.8"/>')
        o.append(text(used, LABEL, label, 28, bx + bw / 2, y - 21.5, anchor="middle", fill=night.PALE))
        o.append(f'<circle class="bea" cx="{night.num(bx + bw - 12)}" cy="{night.num(y - 56)}" r="13" fill="url(#bea)"/><circle cx="{night.num(bx + bw - 12)}" cy="{night.num(y - 56)}" r="2.8" fill="#FF7A66"/>')

    # the street, and the red car crossing the year
    o.append(f'<path d="M0 {STREET}H{W}" stroke="#FF9A6B" stroke-opacity=".5" stroke-width="2"/><rect y="{STREET + 4}" width="{W}" height="34" fill="#171A3A"/>'
             f'<path d="M0 {STREET + 22}H{W}" stroke="{night.PAPER}" stroke-opacity=".45" stroke-width="2" stroke-dasharray="26 22"/>')
    o.append(f'<g class="cruise"><g transform="translate({W * .36:.0f} {STREET + 33 - 232 * .13:.1f}) scale(.13)">{car_art.car(sweep=False, spin="")}</g></g>')
    o += ticks

    # the year in one figure, and the facts beside it
    total = f"{s['total']:,}"
    o.append(text(used, HEADLINE, total, 172, 38, 172))
    fx = 40 + width(HEADLINE, total, 172) + 26
    o.append(text(used, LABEL, f"{'contribution' if s['total'] == 1 else 'contributions'} in the last 12 months", 37, fx, 82))
    for i, line in enumerate(facts(s)):
        o.append(text(used, LABEL, line, 28, fx, 121 + i * 34, fill="#E3D3D8"))

    defs = ["".join(f'<path id="{f[:2]}{ord(ch):x}" d="{GLYPHS[f][ch][1]}"/>' for f, ch in sorted(used)),
            night.vgrad("sky", 0, STREET + 10, night.SKY), night.glow("sun", "#FFB066", .6), night.glow("bea", "#FF4030", .9),
            car_art.defs()]
    css = (night.CSS + ".rise{transform-box:fill-box;transform-origin:bottom;animation:rise .9s cubic-bezier(.2,.8,.2,1) both}@keyframes rise{from{transform:scaleY(0)}}"
           ".windows{animation:on .4s ease-out 1.4s both}"
           f".cruise{{animation:cruise 30s linear infinite}}@keyframes cruise{{0%{{transform:none}}58%{{transform:translateX({W * .68:.0f}px)}}58.01%{{transform:translateX(-{W * .52:.0f}px)}}100%{{transform:none}}}}")
    desc = (f'{count(s["total"], "contribution")} in the last 12 months on {count(s["active"], "active day")}; current streak {count(s["current"], "day")}, '
            f'longest {count(s["longest"], "day")}. Each building is a week, taller the more contributions it had'
            + (f"; the busiest had {tall[2]:,}." if tall else "."))
    return night.svg(W, H, "GitHub activity", desc, "".join(o), "".join(defs), css)


def demo():
    """A made-up year, for trying the drawing out offline: quiet at first, busy from the summer on."""
    rng = random.Random(4)
    start = dt.date.today() - dt.timedelta(days=364)
    start -= dt.timedelta(days=(start.weekday() + 1) % 7)
    weeks, d = [], start
    while d <= dt.date.today():
        days, quiet = [], len(weeks) < 26
        for _ in range(7):
            if d <= dt.date.today():
                days.append({"date": d.isoformat(), "contributionCount": rng.choice([0] * 12 + [2]) if quiet else rng.choice([0, 0, 1, 2, 3, 5, 8, 13, 40])})
            d += dt.timedelta(days=1)
        weeks.append({"contributionDays": days})
    total = sum(x["contributionCount"] for w in weeks for x in w["contributionDays"])
    return {"followers": {"totalCount": 12},
            "repositories": {"totalCount": 14, "nodes": [
                {"stargazerCount": 3, "languages": {"edges": [
                    {"size": 500, "node": {"name": "Python"}},
                    {"size": 200, "node": {"name": "TypeScript"}},
                    {"size": 90, "node": {"name": "JavaScript"}},
                    {"size": 40, "node": {"name": "Shell"}},
                    {"size": 900, "node": {"name": "Jupyter Notebook"}}]}}]},
            "contributionsCollection": {"totalPullRequestContributions": 41,
                                        "contributionCalendar": {"totalContributions": total, "weeks": weeks}}}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--user")
    ap.add_argument("--out", required=True)
    ap.add_argument("--demo", action="store_true")
    a = ap.parse_args()
    if a.demo:
        user = demo()
    else:
        token = os.environ.get("GITHUB_TOKEN")
        if not token or not a.user:
            raise SystemExit("needs --user and GITHUB_TOKEN")
        user = fetch(a.user, token)
        if user is None:
            raise SystemExit(f"no such user: {a.user}")
    svg = render(summarize(user))
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"wrote {a.out} ({len(svg):,} bytes)")


if __name__ == "__main__":
    main()
