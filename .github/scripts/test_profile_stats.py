#!/usr/bin/env python3
"""Tests for profile_stats.py: the figures the skyline shows, how it talks to the
GitHub API, and that the picture says what the data says. Standard library only:

    python3 .github/scripts/test_profile_stats.py
"""
import datetime as dt
import importlib.util
import io
import json
import re
import subprocess
import sys
import tempfile
import unittest
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from unittest import mock

_spec = importlib.util.spec_from_file_location("profile_stats", Path(__file__).with_name("profile_stats.py"))
ps = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ps)


def calendar(counts, end=dt.date(2026, 11, 29)):
    """A contribution calendar whose last day is `end`, one count per day."""
    start = end - dt.timedelta(days=len(counts) - 1)
    days = [{"date": (start + dt.timedelta(days=i)).isoformat(), "contributionCount": c}
            for i, c in enumerate(counts)]
    weeks = [{"contributionDays": days[i:i + 7]} for i in range(0, len(days), 7)]
    return {"totalContributions": sum(counts), "weeks": weeks}


def user(counts, repos=None, followers=None, prs=None, hidden=0):
    u = {"contributionsCollection": {"contributionCalendar": calendar(counts), "restrictedContributionsCount": hidden}}
    if prs is not None:
        u["contributionsCollection"]["totalPullRequestContributions"] = prs
    if repos is not None:
        u["repositories"] = {"totalCount": len(repos), "nodes": repos}
    if followers is not None:
        u["followers"] = {"totalCount": followers}
    return u


def repo(stars, *langs):
    return {"stargazerCount": stars, "languages": {"edges": [
        {"size": size, "node": {"name": name}} for name, size in langs]}}


def year(*weekly):
    """53 weeks of data: `weekly` contributions at the end, all made on the first day of their week, nothing before."""
    counts = [0] * (53 - len(weekly)) + list(weekly)
    return user([c if d == 0 else 0 for c in counts for d in range(7)])


class Count(unittest.TestCase):
    def test_one_is_singular(self):
        self.assertEqual(ps.count(1, "day"), "1 day")

    def test_others_are_plural_with_thousands(self):
        self.assertEqual(ps.count(0, "day"), "0 days")
        self.assertEqual(ps.count(1575, "contribution"), "1,575 contributions")


class Summarize(unittest.TestCase):
    def test_today_without_contributions_does_not_end_the_streak(self):
        s = ps.summarize(user([0, 1, 1, 1, 0]))
        self.assertEqual(s["current"], 3)

    def test_today_with_contributions_counts(self):
        s = ps.summarize(user([0, 1, 1, 1, 2]))
        self.assertEqual(s["current"], 4)

    def test_a_gap_before_today_ends_the_streak(self):
        s = ps.summarize(user([1, 1, 0, 0, 1]))
        self.assertEqual(s["current"], 1)

    def test_longest_streak_active_days_and_total(self):
        s = ps.summarize(user([1, 2, 3, 0, 1, 0, 5, 5]))
        self.assertEqual((s["longest"], s["active"], s["total"]), (3, 6, 17))

    def test_updated_is_the_calendars_last_day(self):
        self.assertEqual(ps.summarize(user([1, 0]))["updated"], "2026-11-29")

    def test_weeks_keep_the_last_53(self):
        s = ps.summarize(user([1] * 400))
        self.assertEqual(len(s["weeks"]), 53)
        self.assertEqual(s["weeks"][-1][0], "2026-11-29")   # the last, one-day week

    def test_languages_skip_markup_and_notebooks_and_drop_slivers(self):
        s = ps.summarize(user([1], repos=[
            repo(3, ("Python", 900), ("Jupyter Notebook", 5000), ("HTML", 800)),
            repo(2, ("TypeScript", 95), ("Shell", 5))]))
        names = [n for n, _ in s["langs"]]
        self.assertEqual(names, ["Python", "TypeScript"])     # Shell is 0.5%, under the 1% floor
        self.assertAlmostEqual(s["langs"][0][1], 0.9)
        self.assertEqual(s["stars"], 5)

    def test_a_language_adds_up_across_repositories(self):
        s = ps.summarize(user([1], repos=[repo(0, ("Python", 10), ("Go", 70)), repo(0, ("Python", 120))]))
        self.assertEqual(s["langs"], [("Python", 0.65), ("Go", 0.35)])

    def test_a_week_knows_its_contributions_and_its_active_days(self):
        s = ps.summarize(user([0, 3, 0, 1, 0, 0, 9]))
        self.assertEqual(s["weeks"], [("2026-11-23", 13, 3)])

    def test_the_contributions_only_fallback_leaves_the_rest_unknown(self):
        s = ps.summarize(user([1, 1]))
        self.assertEqual((s["stars"], s["followers"], s["prs"], s["langs"]), (None, None, None, []))


class _Response(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


def answer(payload):
    return _Response(json.dumps(payload).encode())


def http_error(code):
    return urllib.error.HTTPError("https://api.github.com/graphql", code, "error", {}, io.BytesIO(b""))


class Fetch(unittest.TestCase):
    def run_fetch(self, *outcomes, query=None):
        """Run _fetch with urlopen giving `outcomes` in turn; return (result or exit text, waits, calls)."""
        waits, calls = [], []

        def urlopen(req, timeout=30):
            calls.append(req)
            outcome = outcomes[min(len(calls), len(outcomes)) - 1]
            if isinstance(outcome, BaseException):
                raise outcome
            return answer(outcome)

        with mock.patch.object(ps.urllib.request, "urlopen", urlopen), mock.patch.object(ps.time, "sleep", waits.append):
            try:
                result = ps._fetch(query or ps.QUERY, "someone", "token")
            except SystemExit as e:
                result = str(e)
        return result, waits, len(calls)

    def test_a_passing_error_is_retried_three_times(self):
        for error in (http_error(502), http_error(429), http_error(403), urllib.error.URLError("timed out")):
            with self.subTest(error=error):
                result, waits, calls = self.run_fetch(error)
                self.assertTrue(result.startswith("GitHub API failed"))
                self.assertEqual((waits, calls), ([3, 6, 12], 4))

    def test_an_error_a_retry_cannot_fix_ends_at_once(self):
        for code in (400, 401, 404, 422):
            with self.subTest(code=code):
                result, waits, calls = self.run_fetch(http_error(code))
                self.assertTrue(result.startswith("GitHub API refused the request"))
                self.assertEqual((waits, calls), ([], 1))

    def test_a_blip_then_an_answer(self):
        result, waits, calls = self.run_fetch(urllib.error.URLError("blip"), {"data": {"user": {"login": "x"}}})
        self.assertEqual((result, waits, calls), ({"login": "x"}, [3], 2))

    def test_a_refused_query_is_not_retried(self):
        refused = {"errors": [{"type": "FORBIDDEN", "message": "Resource not accessible by integration"}]}
        with self.assertRaises(ps.QueryError):          # a second try would have got the answer
            self.run_fetch(refused, {"data": {"user": {"login": "x"}}})

    PASSING = ({"type": "RATE_LIMITED", "message": "API rate limit exceeded"},
               {"message": "Something went wrong while executing your query. This may be the result of a timeout."})

    def test_githubs_own_trouble_is_retried_though_it_comes_with_a_200(self):
        for error in self.PASSING:
            with self.subTest(error=error):
                result, waits, calls = self.run_fetch({"data": None, "errors": [error]}, {"data": {"user": {"login": "x"}}})
                self.assertEqual((result, waits, calls), ({"login": "x"}, [3], 2))

    def test_trouble_that_does_not_pass_leaves_the_smaller_query_to_try(self):
        for error in self.PASSING:
            with self.subTest(error=error), self.assertRaises(ps.QueryError):
                self.run_fetch({"data": None, "errors": [error]})

    def test_a_login_nobody_has_is_said_plainly(self):
        result, waits, calls = self.run_fetch({"data": {"user": None}, "errors": [
            {"type": "NOT_FOUND", "path": ["user"], "message": "Could not resolve to a User with the login of 'someone'."}]})
        self.assertEqual((result, waits, calls), ("no such user: someone", [], 1))

    def test_a_refused_full_query_falls_back_to_contributions_only(self):
        queries = []

        def _fetch(query, login, token):
            queries.append(query)
            if query is ps.QUERY:
                raise ps.QueryError("forbidden")
            return {"login": login}

        with mock.patch.object(ps, "_fetch", _fetch), mock.patch("sys.stderr", io.StringIO()):
            self.assertEqual(ps.fetch("someone", "token"), {"login": "someone"})
        self.assertEqual(queries, [ps.QUERY, ps.QUERY_MIN])


class Facts(unittest.TestCase):
    """The lines beside the headline figure."""

    def test_they_say_what_the_data_says(self):
        s = ps.summarize(user([0, 1, 1, 1, 1, 0, 1, 1, 1], repos=[repo(41, ("Python", 9), ("TypeScript", 1))], followers=62, prs=165))
        self.assertEqual(ps.facts(s), ["7 active days, 3 days in a row right now, 4 at best",
                                       "165 pull requests, 41 stars, 62 followers", "Python 90%, TypeScript 10%"])

    def test_nothing_is_said_of_a_zero(self):
        s = ps.summarize(user([1], repos=[repo(0, ("Python", 1))], followers=0, prs=1))
        self.assertEqual(ps.facts(s), ["1 active day, 1 day in a row at best", "1 pull request"])

    def test_pull_requests_are_left_out_while_part_of_the_year_is_private(self):
        s = ps.summarize(user([1, 1], repos=[repo(38, ("Python", 1))], followers=81, prs=19, hidden=1400))
        self.assertEqual(ps.facts(s), ["2 active days, 2 days in a row right now, 2 at best", "38 stars, 81 followers"])

    def test_a_single_language_is_not_worth_a_line(self):
        self.assertEqual(len(ps.facts(ps.summarize(user([1], repos=[repo(0, ("Python", 1))])))), 1)

    def test_contributions_alone_are_enough(self):
        self.assertEqual(ps.facts(ps.summarize(user([1, 1, 0, 0]))), ["2 active days, 2 days in a row at best"])


class Render(unittest.TestCase):
    NS = "{http://www.w3.org/2000/svg}"

    def buildings(self, svg):
        """The height of each building in the picture, from left to right."""
        paths = re.findall(r'<path class="rise"[^>]* d="M([\d.]+) \d+V([\d.]+)', svg)
        return [ps.STREET - float(top) for _, top in sorted(paths, key=lambda p: float(p[0]))]

    def test_the_demo_is_well_formed_and_described(self):
        root = ET.fromstring(ps.render(ps.summarize(ps.demo())))
        self.assertEqual((root.get("width"), root.get("height")), ("1280", "560"))
        self.assertEqual(root.find(self.NS + "title").text, "GitHub activity")
        self.assertIn("contributions in the last 12 months", root.find(self.NS + "desc").text)

    def test_a_building_for_each_week_with_contributions_and_none_for_the_rest(self):
        self.assertEqual(len(self.buildings(ps.render(ps.summarize(year(4, 0, 0, 9, 1))))), 3)

    def test_the_busier_the_week_the_taller_its_building(self):
        weekly = [5, 1, 80, 12, 300, 13]
        tall = self.buildings(ps.render(ps.summarize(year(*weekly))))
        by_height = sorted(range(6), key=lambda i: tall[i])
        self.assertEqual(by_height, sorted(range(6), key=lambda i: weekly[i]))

    def test_the_busiest_week_is_named_with_its_figure(self):
        desc = ET.fromstring(ps.render(ps.summarize(year(5, 1363, 80)))).find(self.NS + "desc").text
        self.assertIn("the busiest had 1,363.", desc)

    def test_a_year_without_contributions_is_drawn_too(self):
        svg = ps.render(ps.summarize(user([0] * 371)))
        ET.fromstring(svg)
        self.assertEqual(self.buildings(svg), [])

    def test_every_reference_is_defined(self):
        svg = ps.render(ps.summarize(user([1, 2, 3], repos=[repo(7, ("C++", 3), ("Pok\u00e9mon", 2))], followers=57, prs=88)))
        used = set(re.findall(r'href="#([^"]+)"', svg)) | set(re.findall(r"url\(#([^)]+)\)", svg))
        defined = re.findall(r' id="([^"]+)"', svg)
        self.assertTrue(used)
        self.assertLessEqual(used, set(defined))
        self.assertEqual(len(defined), len(set(defined)), "an id is defined twice")

    def test_it_draws_with_the_standard_library_alone(self):
        # The workflow installs nothing, so nothing in art/ that this script imports may need a package.
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run([sys.executable, "-S", "-B", ps.__file__, "--demo", "--out", f"{tmp}/skyline.svg"], check=True, capture_output=True)
            ET.parse(f"{tmp}/skyline.svg")


if __name__ == "__main__":
    unittest.main()
