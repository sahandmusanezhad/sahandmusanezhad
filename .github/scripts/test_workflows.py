#!/usr/bin/env python3
"""Tests that every action the workflows use is pinned, as CLAUDE.md says. Standard library only:

    python3 .github/scripts/test_workflows.py
"""
import re
import unittest
from pathlib import Path

WORKFLOWS = sorted((Path(__file__).resolve().parents[1] / "workflows").glob("*.y*ml"))
USES = re.compile(r"^\s*(?:-\s+)?uses:\s*(.+?)\s*$", re.M)
PINNED = re.compile(r"([\w.-]+/[\w./-]+)@([0-9a-f]{40})\s+#\s+(v\d+\.\d+\.\d+)")


def actions():
    """(workflow, what its `uses:` line says) for every action."""
    return [(path.name, line) for path in WORKFLOWS for line in USES.findall(path.read_text(encoding="utf-8"))
            if not line.startswith("./")]                    # an action kept in this repository moves with it


class Actions(unittest.TestCase):
    def test_each_is_pinned_to_a_commit_with_its_release_named(self):
        self.assertTrue(actions())
        for workflow, line in actions():
            with self.subTest(workflow=workflow):
                self.assertRegex(line, f"^{PINNED.pattern}$")

    def test_a_release_is_the_same_commit_everywhere(self):
        commits = {}
        for _, line in actions():
            if m := PINNED.match(line):
                commits.setdefault((m[1], m[3]), set()).add(m[2])
        self.assertEqual({k: v for k, v in commits.items() if len(v) > 1}, {})


if __name__ == "__main__":
    unittest.main()
