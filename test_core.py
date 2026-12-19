import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

from tidytools import main, summarize


class SummaryTests(unittest.TestCase):
    def test_groups_extensions_and_counts_bytes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "a.TXT").write_bytes(b"abc")
            (root / "b.txt").write_bytes(b"de")
            (root / "archive.tar.gz").write_bytes(b"x")
            (root / "LICENSE").write_bytes(b"")
            self.assertEqual(summarize(root), {
                "files": 4,
                "bytes": 6,
                "extensions": {
                    "": {"files": 1, "bytes": 0},
                    ".gz": {"files": 1, "bytes": 1},
                    ".txt": {"files": 2, "bytes": 5},
                },
            })

    def test_does_not_recurse(self):
        with tempfile.TemporaryDirectory() as directory:
            nested = Path(directory) / "nested.txt"
            nested.mkdir()
            (nested / "hidden.txt").write_bytes(b"ignored")
            self.assertEqual(summarize(directory), {
                "files": 0, "bytes": 0, "extensions": {},
            })

    def test_empty_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            self.assertEqual(summarize(directory), {
                "files": 0, "bytes": 0, "extensions": {},
            })

    def test_missing_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(FileNotFoundError):
                summarize(Path(directory) / "missing")

    def test_cli_emits_json_without_changing_files(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "note.md"
            source.write_bytes(b"hello")
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                status = main([directory])
            self.assertEqual(status, 0)
            self.assertEqual(json.loads(output.getvalue()), {
                "files": 1,
                "bytes": 5,
                "extensions": {".md": {"files": 1, "bytes": 5}},
            })
            self.assertEqual(source.read_bytes(), b"hello")
            self.assertEqual(list(Path(directory).iterdir()), [source])

    def test_cli_reports_invalid_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            error = io.StringIO()
            with contextlib.redirect_stderr(error):
                with self.assertRaises(SystemExit) as raised:
                    main([str(Path(directory) / "missing")])
            self.assertEqual(raised.exception.code, 2)
            self.assertIn("error:", error.getvalue())


if __name__ == "__main__":
    unittest.main()
