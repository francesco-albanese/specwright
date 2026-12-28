import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("scope_acceptance_ids.py")


class AcceptanceIdsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.spec = Path(self.tmp.name) / "reporecall-v1"
        self.spec.mkdir()
        self.criteria = self.spec / "acceptance-criteria.md"

    def run_script(self):
        return subprocess.run([sys.executable, str(SCRIPT), str(self.spec)], capture_output=True, text=True)

    def test_validates_original_given_when_then_format_without_changes(self):
        self.criteria.write_text("```text\nreporecall-v1-AC-01\nGIVEN x\nWHEN y\nTHEN z\n```\n")
        reference = self.spec / "spec.md"
        reference.write_text("See reporecall-v1-AC-01.\n")
        before = self.criteria.read_bytes(), reference.read_bytes()
        self.assertEqual(self.run_script().returncode, 0)
        self.assertEqual(before, (self.criteria.read_bytes(), reference.read_bytes()))

    def test_rejects_bare_ids_without_changes(self):
        self.criteria.write_text("AC-01\nGIVEN x\nWHEN y\nTHEN z\n")
        before = self.criteria.read_bytes()
        result = self.run_script()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("unprefixed", result.stderr)
        self.assertEqual(before, self.criteria.read_bytes())

    def test_rejects_duplicate_and_wrong_prefix(self):
        self.criteria.write_text("| reporecall-v1-AC-01 | x |\n| reporecall-v1-AC-01 | y |\n- other-AC-02 Given x\n")
        result = self.run_script()
        self.assertIn("duplicate", result.stderr)
        self.assertIn("expected reporecall-v1-AC-", result.stderr)

    def test_rejects_unidentified_given_and_bare_references(self):
        self.criteria.write_text("reporecall-v1-AC-01\nGIVEN x\nWHEN y\nTHEN z\nGIVEN another\nWHEN y\nTHEN z\n")
        (self.spec / "spec.md").write_text("See AC-01.\n")
        result = self.run_script()
        self.assertIn("GIVEN has no criterion ID", result.stderr)
        self.assertIn("unprefixed", result.stderr)

    def test_accepts_tables_and_review_lists(self):
        self.criteria.write_text("| ID | Given | When | Then |\n| --- | --- | --- | --- |\n| reporecall-v1-AC-01 | x | y | z |\n- reporecall-v1-AC-02 Given x, when y, then z.\n")
        self.assertEqual(self.run_script().returncode, 0)

    def test_rejects_table_rows_without_ids(self):
        self.criteria.write_text("| ID | Given | When | Then |\n| --- | --- | --- | --- |\n| reporecall-v1-AC-01 | x | y | z |\n| | x | y | z |\n")
        result = self.run_script()
        self.assertIn("table row needs", result.stderr)

    def test_rejects_missing_criteria(self):
        self.assertNotEqual(self.run_script().returncode, 0)


if __name__ == "__main__":
    unittest.main()
