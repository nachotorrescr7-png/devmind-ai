import tempfile
import unittest
from pathlib import Path

from devmind_ai.scanner import scan_path


class ScannerTests(unittest.TestCase):
    def test_detects_todo_long_line_and_dynamic_exec(self):
        with tempfile.TemporaryDirectory() as directory:
            file_path = Path(directory) / "sample.py"
            file_path.write_text(
                "# TODO: finish this\n"
                "value = 1\n"
                + "x = '" + ("a" * 110) + "'\n"
                + "result = eval('1 + 1')\n",
                encoding="utf-8",
            )
            findings = scan_path(directory)
            codes = {finding.code for finding in findings}
            self.assertIn("TODO", codes)
            self.assertIn("LONG-LINE", codes)
            self.assertIn("DYNAMIC-EXEC", codes)

    def test_detects_syntax_error(self):
        with tempfile.TemporaryDirectory() as directory:
            file_path = Path(directory) / "broken.py"
            file_path.write_text("def broken(:\n", encoding="utf-8")
            findings = scan_path(directory)
            self.assertIn("SYNTAX", {finding.code for finding in findings})

    def test_missing_path_raises(self):
        with self.assertRaises(FileNotFoundError):
            scan_path("/path/that/does/not/exist/devmind")

    def test_ignores_non_python_files(self):
        with tempfile.TemporaryDirectory() as directory:
            (Path(directory) / "notes.txt").write_text("# TODO", encoding="utf-8")
            self.assertEqual(scan_path(directory), [])


if __name__ == "__main__":
    unittest.main()
