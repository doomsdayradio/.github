import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import sync_agents_md as s  # noqa: E402


class ApplyBlockTests(unittest.TestCase):
    def test_creates_file_content_when_empty(self):
        out = s.apply_block("", "Text")
        self.assertIn(s.START, out)
        self.assertIn("Text", out)
        self.assertIn(s.DEFAULT_TITLE, out)

    def test_prepends_to_existing_file_and_keeps_content(self):
        out = s.apply_block("# Eigene Regeln\n\nWichtig.\n", "Text")
        self.assertTrue(out.startswith(s.START))
        self.assertTrue(out.rstrip().endswith("Wichtig."))

    def test_updates_existing_block_only(self):
        first = s.apply_block("# Eigene Regeln\n\nWichtig.\n", "Alt")
        second = s.apply_block(first, "Neu")
        self.assertIn("Neu", second)
        self.assertNotIn("Alt", second)
        self.assertEqual(second.count(s.START), 1)
        self.assertIn("Wichtig.", second)

    def test_idempotent(self):
        first = s.apply_block("# Eigene Regeln\n", "Text")
        self.assertEqual(first, s.apply_block(first, "Text"))

    def test_cli_reports_changed_then_unchanged(self):
        with tempfile.TemporaryDirectory() as d:
            t, b = Path(d, "AGENTS.md"), Path(d, "block.md")
            b.write_text("Text\n", encoding="utf-8")
            self.assertEqual(s.main(["x", str(t), str(b)]), 0)
            first = t.read_text(encoding="utf-8")
            self.assertEqual(s.main(["x", str(t), str(b)]), 0)
            self.assertEqual(first, t.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
