"""Synthetic data only. Run with python3 -m unittest discover -s tests."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / "skills/study-library/scripts"


class QueueTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.module = self.base / "Unit with spaces"
        self.guide = "| Part | Lessons |\n| 1 · Basics | 001–002 |\n"
        self.file("AGENTS.md", self.guide)
        self.file("CLAUDE.md", "guide\n")
        self.file("04-courses/content/a01-course.md")
        self.one = "03-lessons/u01-basics/001-first.md"
        self.two = "03-lessons/u01-basics/002-second.md"
        self.brief = "03-lessons/u01-basics/briefing.md"
        self.file(self.one)
        self.file(self.two)

    def file(self, name, contents="# Example\n"):
        f = self.module / name
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(contents, encoding="utf-8")
        return f

    def run_cli(self, *args, ok=True, root=None):
        result = subprocess.run([sys.executable, SCRIPTS / "progress.py", root or self.module, *args],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, ok, result.stderr)
        return result.stdout

    def test_no_writes_and_module_only(self):
        self.assertIn(self.one, self.run_cli(root=self.base))
        self.run_cli("--record", "rewrite", self.one, root=self.base, ok=False)
        self.run_cli("--record", "rewrite", "AGENTS.md", ok=False)
        self.run_cli("--record", "rewrite", "../outside", ok=False)
        self.assertFalse((self.module / ".study-progress.json").exists())
        self.assertEqual((self.module / "AGENTS.md").read_text(encoding="utf-8"), self.guide)

    def test_resume_hold_and_stale_summary(self):
        self.run_cli("--record", "brief", self.brief, ok=False)
        self.run_cli("--record", "keep", self.one)
        self.assertNotIn(self.one, self.run_cli())
        self.assertIn("HOLD", self.run_cli("--record", "hold", self.two, "--note", "Review date"))
        self.file(self.brief)
        self.run_cli("--record", "brief", self.brief, ok=False)
        self.assertIn(self.brief, self.run_cli("--record", "light", self.two))
        self.run_cli("--record", "brief", self.brief)
        self.run_cli("--record", "card", "04-courses/content/a01-course.md")
        self.file("03-lessons/reading-map.md")
        self.assertIn("Queue complete", self.run_cli("--record", "index", "03-lessons/reading-map.md"))
        self.file(self.one, "# Revised\n")
        self.assertIn("changed lesson", self.run_cli())
        self.assertIn("changed briefing", self.run_cli("--record", "rewrite", self.one))
        self.assertEqual((self.module / "CLAUDE.md").read_text(encoding="utf-8"), "guide\n")

    def test_flat_and_singleton(self):
        for path in (self.one, self.two):
            f = self.module / path
            f.rename(self.module / "03-lessons" / f.name)
        self.file("03-lessons/000-intro.md")
        self.file("03-lessons/appendix-c-checklists.md")
        self.assertIn("3 lessons | 1 courses | 1 briefings", self.run_cli())
        for name in ("000-intro", "001-first", "002-second"):
            self.run_cli("--record", "keep", "03-lessons/" + name + ".md")
        self.assertIn("03-lessons/part-01-briefing.md", self.run_cli())

    def test_preservation(self):
        source = """# Test

## Key terms

| Term | Türkçe | العربية | Meaning |
|---|---|---|---|
| Page | Sayfa | صفحة | A page |

## Key numbers

| Figure | Value | Date | Tag | Source |
|---|---|---|---|---|
| Limit | 4 | 2025 | [V] | [Data](data.md) |

- [ ] Review
<details><summary>Question</summary>Answer</details>
"""
        a = self.file("before.md", source)
        for change in ("", "صفحة", "Sayfa", "4", "2025", "[V]", "data.md", "Review", "<summary>", "## Key terms"):
            b = self.file("after.md", source.replace(change, "") if change else source)
            result = subprocess.run([sys.executable, SCRIPTS / "check.py", a, b], capture_output=True)
            self.assertEqual(result.returncode, int(bool(change)), change)


if __name__ == "__main__":
    unittest.main()
