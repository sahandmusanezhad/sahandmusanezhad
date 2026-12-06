#!/usr/bin/env python3
"""Tests for profile_stats.py: the figures the stats card shows, how it talks to
the GitHub API, and that it draws a well-formed card. Standard library only:

    python3 .github/scripts/test_profile_stats.py
"""
import datetime as dt
import importlib.util
import io
import json
import re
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


def user(counts, repos=None, followers=None, prs=None):
    u = {"contributionsCollection": {"contributionCalendar": calendar(counts)}}
    if prs is not None:
        u["contributionsCollection"]["totalPullRequestContributions"] = prs
    if repos is not None:
        u["repositories"] = {"totalCount": len(repos), "nodes": repos}
    if followers is not None:
        u["followers"] = {"totalCount": followers}
    return u


def repo(stars, *langs):
    return {"stargazerCount": stars, "languages": {"edges": [
        {"size": size, "node": {"name": name, "color": color}} for name, size, color in langs]}}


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
            repo(3, ("Python", 900, "#3572A5"), ("Jupyter Notebook", 5000, "#DA5B0B"), ("HTML", 800, None)),
            repo(2, ("TypeScript", 95, "#3178c6"), ("Shell", 5, "#89e051"))]))
        names = [n for n, _, _ in s["langs"]]
        self.assertEqual(names, ["Python", "TypeScript"])     # Shell is 0.5%, under the 1% floor
        self.assertAlmostEqual(s["langs"][0][1], 0.9)
        self.assertEqual(s["stars"], 5)

    def test_a_language_without_a_colour_gets_violet(self):
        s = ps.summarize(user([1], repos=[repo(0, ("Starlark", 10, None))]))
        self.assertEqual(s["langs"][0][2], "#8B5CF6")

    def test_the_contributions_only_fallback_leaves_the_chips_empty(self):
        s = ps.summarize(user([1, 1]))
        self.assertEqual((s["stars"], s["repos"], s["followers"], s["prs"]), (None, None, None, None))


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

    def test_graphql_errors_are_not_retried(self):
        with self.assertRaises(ps.QueryError):
            self.run_fetch({"errors": [{"message": "Resource not accessible"}]})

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


class Render(unittest.TestCase):
    def test_the_demo_card_is_well_formed_and_described(self):
        svg = ps.render(ps.summarize(ps.demo()))
        root = ET.fromstring(svg)
        ns = "{http://www.w3.org/2000/svg}"
        self.assertEqual((root.get("width"), root.get("height")), ("1200", "340"))
        self.assertEqual(root.find(ns + "title").text, "GitHub activity")
        self.assertIn("contributions in the last 12 months", root.find(ns + "desc").text)

    def test_every_glyph_used_is_defined(self):
        svg = ps.render(ps.summarize(user([1, 2, 3], repos=[repo(7, ("Python", 1, "#3572A5"))], followers=57, prs=88)))
        used = set(re.findall(r'<use href="#([^"]+)"', svg))
        defined = set(re.findall(r'<path id="([^"]+)"', svg))
        self.assertTrue(used)
        self.assertLessEqual(used, defined)

    def test_a_zero_chip_is_left_out(self):
        with_stars = ps.render(ps.summarize(user([1], repos=[repo(4, ("Python", 1, "#3572A5"))], followers=0, prs=2)))
        no_stars = ps.render(ps.summarize(user([1], repos=[repo(0, ("Python", 1, "#3572A5"))], followers=0, prs=2)))
        self.assertEqual(with_stars.count('rx="16"') - no_stars.count('rx="16"'), 1)


if __name__ == "__main__":
    unittest.main()
