import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("scope_acceptance_ids.py")


class AcceptanceIdsTests(unittest.TestCase):
    def run_script(self, path):
        return subprocess.run([sys.executable, str(SCRIPT), str(path)], capture_output=True, text=True)

    def test_prefixes_definitions_and_references_idempotently(self):
        with tempfile.TemporaryDirectory() as directory:
            spec = Path(directory) / "reporecall-v1"
            spec.mkdir()
            criteria = spec / "acceptance-criteria.md"
            criteria.write_text("| ID | Then |\n| AC-01 | Pass |\n- AC-02 Given x\n")
            reference = spec / "spec.md"
            reference.write_text("See AC-01 and AC-02.\n")
            self.assertEqual(self.run_script(spec).returncode, 0)
            self.assertIn("REPORECALL-V1-AC-01", criteria.read_text())
            self.assertEqual(reference.read_text(), "See REPORECALL-V1-AC-01 and REPORECALL-V1-AC-02.\n")
            before = criteria.read_bytes(), reference.read_bytes()
            self.assertEqual(self.run_script(spec).returncode, 0)
            self.assertEqual(before, (criteria.read_bytes(), reference.read_bytes()))

    def test_rejects_duplicates_without_writing_files(self):
        with tempfile.TemporaryDirectory() as directory:
            spec = Path(directory) / "test-spec"
            spec.mkdir()
            criteria = spec / "acceptance-criteria.md"
            original = "| AC-01 | One |\n- AC-01 Two\n"
            criteria.write_text(original)
            self.assertNotEqual(self.run_script(spec).returncode, 0)
            self.assertEqual(criteria.read_text(), original)

    def test_rejects_wrong_prefix_and_invalid_slug(self):
        with tempfile.TemporaryDirectory() as directory:
            spec = Path(directory) / "test-spec"
            spec.mkdir()
            (spec / "acceptance-criteria.md").write_text("| OTHER-AC-01 | Text |\n")
            self.assertNotEqual(self.run_script(spec).returncode, 0)
            invalid = Path(directory) / "Bad Name"
            invalid.mkdir()
            self.assertNotEqual(self.run_script(invalid).returncode, 0)


if __name__ == "__main__":
    unittest.main()
