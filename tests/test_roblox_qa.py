
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1])
)

from scripts.roblox_qa import scan_project


class RobloxQATests(unittest.TestCase):

    def test_detects_infinite_loop(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            (root / "main.luau").write_text(
                "while true do\n task.wait(1)\nend",
                encoding="utf-8"
            )

            findings = scan_project(root)

            self.assertTrue(
                any(f["id"] == "BUG001" for f in findings)
            )

    def test_detects_remote_handler(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            (root / "server.lua").write_text(
                "Remote.OnServerEvent:Connect(function(player) end)",
                encoding="utf-8"
            )

            findings = scan_project(root)

            self.assertTrue(
                any(f["id"] == "SEC001" for f in findings)
            )

    def test_ignores_non_lua_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)

            (root / "notes.txt").write_text(
                "while true do",
                encoding="utf-8"
            )

            self.assertEqual(
                scan_project(root),
                []
            )


if __name__ == "__main__":
    unittest.main()
