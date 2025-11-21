import unittest
from pathlib import Path
import tempfile
from gandalf_workshop.artisan_guildhall.artisans import initialize_auditor_agent_v1
from gandalf_workshop.specs.data_models import AuditStatus

class TestAuditorAgentV1(unittest.TestCase):

    def test_audit_success(self):
        """
        Tests that the auditor returns SUCCESS when the required string is present.
        """
        with tempfile.NamedTemporaryFile(mode='w+', delete=False, suffix=".py") as tmpfile:
            tmpfile.write("# Simple check\n\nprint('Hello, World!')")
            tmpfile_path = Path(tmpfile.name)

        result = initialize_auditor_agent_v1(tmpfile_path)

        self.assertEqual(result.status, AuditStatus.SUCCESS)
        self.assertEqual(result.message, "Audit PASSED. Required string '# Simple check' found.")

        # Clean up the temporary file
        tmpfile_path.unlink()

    def test_audit_failure(self):
        """
        Tests that the auditor returns FAILURE when the required string is absent.
        """
        with tempfile.NamedTemporaryFile(mode='w+', delete=False, suffix=".py") as tmpfile:
            tmpfile.write("print('Hello, World!')")
            tmpfile_path = Path(tmpfile.name)

        result = initialize_auditor_agent_v1(tmpfile_path)

        self.assertEqual(result.status, AuditStatus.FAILURE)
        self.assertEqual(result.message, "Audit FAILED. Required string '# Simple check' not found.")

        # Clean up the temporary file
        tmpfile_path.unlink()

    def test_audit_file_not_found(self):
        """
        Tests that the auditor returns FAILURE when the file does not exist.
        """
        non_existent_file = Path("/tmp/definitely_non_existent_test_file_12345.py")
        result = initialize_auditor_agent_v1(non_existent_file)

        self.assertEqual(result.status, AuditStatus.FAILURE)
        self.assertEqual(result.message, f"Audit FAILED. File not found at path: {non_existent_file}")

    def test_audit_general_exception(self):
        """
        Tests that the auditor handles general exceptions gracefully.
        """
        # Create a file that will trigger a UnicodeDecodeError when read as text
        with tempfile.NamedTemporaryFile(mode='wb', delete=False, suffix=".py") as tmpfile:
            # Write invalid UTF-8 bytes that will cause decoding error
            tmpfile.write(b'\x80\x81\x82\x83\x84')
            tmpfile_path = Path(tmpfile.name)

        try:
            result = initialize_auditor_agent_v1(tmpfile_path)

            self.assertEqual(result.status, AuditStatus.FAILURE)
            self.assertIn("Audit FAILED. An unexpected error occurred:", result.message)
            self.assertIn("'utf-8' codec can't decode", result.message)
        finally:
            # Clean up the temporary file
            tmpfile_path.unlink()

if __name__ == '__main__':
    unittest.main()