import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from urllib.error import HTTPError
from urllib.request import ProxyHandler, Request, build_opener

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

    def test_refuses_a_copy_of_this_repository(self):
        self.folder = self.folder.parent / "clone"
        (self.folder / "scripts").mkdir(parents=True)
        (self.folder / "scripts" / "inbox.py").touch()
        self.command("init", False)
        self.assertFalse((self.folder / "board.json").exists())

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

    def test_history_keeps_the_original_question(self):
        item = {"title": "Now", "since": "2027-01-08T09:00:00+00:00", "replies": [{"text": "Why?"}],
                "original": {"title": "FIRST TITLE", "ask": "FIRST QUESTION", "notes": "PRIVATE"}}
        self.board.write_text(json.dumps({"waiting": [item]}))
        self.command("render")
        output = self.page.read_text()
        for expected in ("2027-01-08T09:00:00+00:00", "FIRST TITLE", "FIRST QUESTION"):
            self.assertIn(expected, output)
        self.assertNotIn("PRIVATE", output)

    def test_old_board_and_refresh(self):
        for label in ["Earlier", "Current"]:
            self.board.write_text(json.dumps({"waiting": [], "review": [{"title": label}]}))
            self.command("render")
            self.assertIn(label, self.page.read_text())
        self.assertNotIn("Earlier\"", self.page.read_text())

    def test_session_start_rules(self):
        rules = (self.folder / "AGENTS.md").read_text()
        self.assertIn("Only one chief of staff runs at a time", rules)
        self.assertIn("turn the check back on", rules)


@unittest.skipIf(os.name == "nt" or os.environ.get("CODEX_SANDBOX_NETWORK_DISABLED"),
                 "needs a local port, and a shell script that stands in for Codex")
class LiveBoardTests(unittest.TestCase):
    CHAT = "00000000-0000-4000-8000-000000000001"
    CARD = {"id": "venue", "title": "Pick a room", "options": ["Smaller room", "Larger room"]}

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.folder, self.sent = root / "Private space", root / "sent.txt"
        codex = root / "bin" / "codex"
        codex.parent.mkdir()
        codex.write_text('#!/bin/sh\n[ -e "$SENT.fail" ] && exit 1\nprintf "%s\\n" "$@" > "$SENT"\n')
        codex.chmod(0o755)
        self.env = dict(os.environ, SENT=str(self.sent),
                        PATH=f"{codex.parent}{os.pathsep}{os.environ.get('PATH', '')}")
        for name in ("CODEX_THREAD_ID", "CODEX_SANDBOX", "CLAUDE_CODE_SESSION_ID"):
            self.env.pop(name, None)
        subprocess.run([sys.executable, SCRIPT, "init", self.folder], check=True)
        self.save(self.CARD)

    def save(self, card):
        (self.folder / "board.json").write_text(json.dumps({"waiting": [card]}))

    def script(self, action, *more):
        return subprocess.run([sys.executable, SCRIPT, action, self.folder, *more], env=self.env,
                              check=True, capture_output=True, text=True, timeout=20).stdout

    def serve(self, chat=CHAT):
        """Start the board. Returns its address and what it said about itself."""
        self.addCleanup(self.script, "stop")
        url, note = self.script("serve", "--thread", chat).split("\n", 1)
        return url, note

    def call(self, url, data=None, **headers):
        if data is not None:
            data = json.dumps(data).encode()
            origin = "/".join(url.split("/")[:3])
            headers = {"Content-Type": "application/json", "Origin": origin, **headers}
        try:
            with build_opener(ProxyHandler({})).open(Request(url, data, headers), timeout=10) as reply:
                return reply.status, reply.read().decode()
        except HTTPError as error:
            with error:
                return error.code, error.read().decode()

    def answer(self, url, text="Smaller room", card=None, **headers):
        return self.call(url + "reply", {"item": card or self.CARD, "answer": text}, **headers)[0]

    def test_answer_reaches_the_chat(self):
        url, _ = self.serve()
        self.assertTrue(url.startswith("http://127.0.0.1:"))
        self.assertIn("Pick a room", self.call(url)[1])
        self.assertEqual(200, self.answer(url, " Smaller room; $(touch nope) "))
        self.assertEqual(["queue", "--thread", self.CHAT, "--message", "Board venue: Smaller room; $(touch nope)"],
                         self.sent.read_text().splitlines())

    def test_work_in_progress_takes_answers_and_finished_work_does_not(self):
        url, _ = self.serve()
        for key, status in {"working": 200, "reminders": 200, "routines": 409, "handled": 409}.items():
            (self.folder / "board.json").write_text(json.dumps({"waiting": [], key: [self.CARD]}))
            self.assertEqual(status, self.answer(url), key)

    def test_board_updates_without_a_restart(self):
        url, _ = self.serve()
        self.save({"id": "venue", "title": "Now the menu"})
        board = json.loads(self.call(url + "board.json")[1])
        self.assertEqual("Now the menu", board["waiting"][0]["title"])
        (self.folder / "board.json").write_text("{")
        self.assertEqual(503, self.call(url + "board.json")[0])

    def test_only_this_page_can_send(self):
        url, _ = self.serve()
        start = "/".join(url.split("/")[:3])
        self.assertEqual(404, self.call(start + "/")[0])
        self.assertEqual(404, self.call(start + "/guess/board.json")[0])
        self.assertEqual(404, self.call(url, Host="evil.example")[0])
        self.assertEqual(403, self.answer(url, Origin="https://evil.example"))
        self.assertEqual(403, self.answer(url, **{"Content-Type": "text/plain"}))
        for bad in ["", "x" * 4001, "a\x1bb"]:
            self.assertEqual(400, self.answer(url, bad))
        self.assertEqual(409, self.answer(url, card={"id": "venue", "title": "An older card"}))
        self.assertFalse(self.sent.exists())
        self.assertEqual(0o600, (self.folder / ".board-server.json").stat().st_mode & 0o777)

    def test_refuses_the_codex_sandbox(self):
        self.env["CODEX_SANDBOX"] = "seatbelt"
        with self.assertRaises(subprocess.CalledProcessError) as caught:
            self.script("serve", "--thread", self.CHAT)
        self.assertIn("outside the sandbox", caught.exception.stderr)
        self.assertFalse((self.folder / ".board-server.json").exists())

    def test_failure_is_reported(self):
        url, _ = self.serve()
        Path(str(self.sent) + ".fail").touch()
        self.assertEqual(502, self.answer(url))

    def test_a_new_session_takes_over_the_same_page(self):
        url, _ = self.serve()
        newer = self.CHAT[:-1] + "2"
        again, note = self.serve(newer)
        self.assertEqual(url, again)
        self.assertIn("already running", note)
        self.assertEqual(200, self.answer(url))
        self.assertIn(newer, self.sent.read_text())

    def test_a_restart_keeps_the_address(self):
        url, _ = self.serve()
        self.assertIn("Stopped", self.script("stop"))
        with self.assertRaises(OSError):
            self.call(url)
        self.assertEqual(url, self.serve()[0])
        self.assertIn("Pick a room", self.call(url)[1])

    def test_without_a_chat_the_page_copies(self):
        url, note = self.serve("")
        self.assertIn("copies answers", note)
        self.assertFalse(json.loads(self.call(url + "board.json")[1])["live"]["send"])
        self.assertEqual(501, self.answer(url))


if __name__ == "__main__":
    unittest.main()
