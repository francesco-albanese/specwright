import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("validate_line_limit.py")


class LineLimitTests(unittest.TestCase):
    def run_validator(self, directory: Path) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(SCRIPT), str(directory)],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_accepts_one_hundred_lines_without_final_newline(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)
            (path / "spec.md").write_text("\n".join(["line"] * 100))
            result = self.run_validator(path)
            self.assertEqual(result.returncode, 0, result.stderr)

    def test_reports_every_file_over_limit(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)
            (path / "spec.md").write_text("line\n" * 101)
            (path / "contracts.md").write_text("line\n" * 102)
            result = self.run_validator(path)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("spec.md: 101 lines", result.stderr)
            self.assertIn("contracts.md: 102 lines", result.stderr)

    def test_ignores_non_markdown_files_and_subdirectories(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)
            (path / "spec.md").write_text("line\n")
            (path / "notes.txt").write_text("line\n" * 101)
            (path / "nested").mkdir()
            (path / "nested" / "spec.md").write_text("line\n" * 101)
            result = self.run_validator(path)
            self.assertEqual(result.returncode, 0, result.stderr)

    def test_fails_for_empty_or_missing_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)
            self.assertNotEqual(self.run_validator(path).returncode, 0)
            self.assertNotEqual(self.run_validator(path / "missing").returncode, 0)


if __name__ == "__main__":
    unittest.main()
