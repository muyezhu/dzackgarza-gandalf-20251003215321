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
        self.assertIn("PASSED", result.message)
        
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
        self.assertIn("FAILED", result.message)
        
        # Clean up the temporary file
        tmpfile_path.unlink()

    def test_audit_file_not_found(self):
        """
        Tests that the auditor returns FAILURE when the file does not exist.
        """
        non_existent_file = Path("non_existent_file.py")
        result = initialize_auditor_agent_v1(non_existent_file)
        
        self.assertEqual(result.status, AuditStatus.FAILURE)
        self.assertIn("File not found", result.message)

if __name__ == '__main__':
    unittest.main()