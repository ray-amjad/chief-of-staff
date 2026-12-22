import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "inbox.py"


class InboxTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name) / "Private space"
        self.board = self.folder / "board.json"
        self.page = self.folder / "decision-inbox.html"
        self.command("init")

    def command(self, action, success=True):
        result = subprocess.run([sys.executable, SCRIPT, action, self.folder],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, success, result.stderr)

    def test_existing_files_survive(self):
        before = {}
        for file in self.folder.iterdir():
            file.write_text("custom " + file.name)
            before[file.name] = file.read_text()
        self.command("init")
        self.assertEqual(before, {p.name: p.read_text() for p in self.folder.iterdir()})

    def test_folder_rules(self):
        rules = (self.folder / "AGENTS.md").read_text()
        self.assertIn("full ownership of this folder", rules)
        self.assertIn("That covers this folder only", rules)
        self.assertEqual("@AGENTS.md", (self.folder / "CLAUDE.md").read_text().strip())

    def test_empty(self):
        self.command("render")
        self.assertIn('Decision Inbox', self.page.read_text())
        self.assertEqual(json.loads(self.board.read_text())["waiting"], [])

    def test_untrusted_text_and_privacy(self):
        (self.folder / "profile.md").write_text("PRIVATE PROFILE")
        self.board.write_text(json.dumps({"waiting": [{"title": "</div><script>alert(1)</script>"}]}))
        self.command("render")
        output = self.page.read_text()
        self.assertNotIn("<script>alert", output)
        self.assertNotIn("PRIVATE PROFILE", output)
        self.assertIn("&lt;script&gt;", output)

    def test_last_snapshot_survives_bad_data(self):
        self.command("render")
        good = self.page.read_bytes()
        card = {"title": "Decide", "id": "room"}
        for data in ['{', '{}', json.dumps({"waiting": [card], "handled": [card]})]:
            self.board.write_text(data)
            self.command("render", False)
            self.assertEqual(good, self.page.read_bytes())

    def test_private_metadata_is_excluded(self):
        item = {"title": "Public label", "internal": "PRIVATE", "replies": [
            {"text": "OK", "notes": "PRIVATE"}]}
        self.board.write_text(json.dumps({"waiting": [item], "internal": "PRIVATE"}))
        self.command("render")
        self.assertNotIn("PRIVATE", self.page.read_text())

    def test_old_board_and_refresh(self):
        for label in ["Earlier", "Current"]:
            self.board.write_text(json.dumps({"waiting": [], "review": [{"title": label}]}))
            self.command("render")
            self.assertIn(label, self.page.read_text())
        self.assertNotIn("Earlier\"", self.page.read_text())


if __name__ == "__main__":
    unittest.main()
