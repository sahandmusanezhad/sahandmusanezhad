#!/usr/bin/env python3
"""Tests that the pictures and the README keep the rules in CLAUDE.md. Standard library only:

    python3 .github/scripts/test_pictures.py
"""
import re
import unittest
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PICTURES = sorted((ROOT / "assets").glob("*.svg"))
README = (ROOT / "README.md").read_text(encoding="utf-8")
SVG = "{http://www.w3.org/2000/svg}"
# Arabic and its supplement, extensions and presentation forms: every letter Persian is written with.
PERSIAN = re.compile("[\u0600-\u06ff\u0750-\u077f\u08a0-\u08ff\ufb50-\ufdff\ufe70-\ufeff]")


class Images(HTMLParser):
    """The attributes of every <img> in a page."""
    def __init__(self, page):
        super().__init__()
        self.found = []
        self.feed(page)

    def handle_starttag(self, tag, attrs):
        if tag == "img":
            self.found.append(dict(attrs))


class Pictures(unittest.TestCase):
    def each(self, check):
        """Run check(text, root) on every picture, naming the one that fails."""
        self.assertTrue(PICTURES)
        for path in PICTURES:
            with self.subTest(picture=path.name):
                text = path.read_text(encoding="utf-8")
                check(text, ET.fromstring(text))

    def test_words_are_outlines(self):
        self.each(lambda text, root: self.assertEqual(
            [e.tag for e in root.iter() if e.tag in (SVG + "text", SVG + "foreignObject")], []))

    def test_no_filters(self):
        self.each(lambda text, root: self.assertNotRegex(text, r"<filter\b|filter\s*[:=]"))

    def test_english_only(self):
        self.each(lambda text, root: self.assertNotRegex(text, PERSIAN))

    def test_an_animated_picture_can_be_still(self):
        self.each(lambda text, root: self.assertTrue("@keyframes" not in text or "prefers-reduced-motion" in text))

    def test_nothing_is_loaded_from_elsewhere(self):
        # an SVG in an <img> may load nothing, so a reference outside the file would draw nothing
        self.each(lambda text, root: self.assertEqual(
            [ref for ref in re.findall(r'href="([^"]*)"', text) + re.findall(r"url\(['\"]?([^)'\"]*)", text)
             if not ref.startswith(("#", "data:"))], []))


class Page(unittest.TestCase):
    IMAGES = Images(README).found

    def test_every_picture_it_shows_is_there(self):
        local = [i["src"] for i in self.IMAGES if not i["src"].startswith("https://")]
        self.assertTrue(local)
        self.assertEqual([src for src in local if not (ROOT / src).is_file()], [])

    def test_every_picture_is_described(self):
        self.assertEqual([i["src"] for i in self.IMAGES if not (i.get("alt") or "").strip()], [])

    def test_every_picture_drawn_is_shown(self):
        shown = {i["src"] for i in self.IMAGES}
        unused = {f"assets/{p.name}" for p in PICTURES} - shown
        self.assertEqual(unused, {"assets/avatar.svg"})     # the profile picture, which the owner uploads

    def test_english_only(self):
        self.assertNotRegex(README, PERSIAN)


if __name__ == "__main__":
    unittest.main()
