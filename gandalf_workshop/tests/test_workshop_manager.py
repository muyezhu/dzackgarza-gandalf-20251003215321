import pytest
import shutil
from pathlib import Path
from unittest.mock import patch

from gandalf_workshop.workshop_manager import WorkshopManager
from gandalf_workshop.specs.data_models import (
    CodeOutput,
    AuditOutput,
    AuditStatus,
)
from gandalf_workshop.artisan_guildhall.artisans import (
    initialize_auditor_agent_v1,
)

TEST_COMMISSION_ID = "test_v1_commission_001"
HELLO_WORLD_PROMPT = "Create a hello world program in Python."
OTHER_PROMPT = "Create something else."


@pytest.fixture(scope="function")
def manager():
    """Provides a WorkshopManager instance for V1 tests."""
    return WorkshopManager()


@pytest.fixture(scope="function", autouse=True)
def cleanup_commission_work_dir():
    """Cleans up the commission work directory before and after each test."""
    work_dir_base = Path("gandalf_workshop/commission_work")

    # Clean before test, if it exists from a previous failed run
    test_specific_dir = work_dir_base / TEST_COMMISSION_ID
    if test_specific_dir.exists():
        shutil.rmtree(test_specific_dir)

    yield  # This is where the test runs

    # Clean after test
    if test_specific_dir.exists():
        shutil.rmtree(test_specific_dir)
    # Clean up a generic dir too, if created by non-helloworld prompt tests
    generic_commission_id = "v1_commission"  # default id in run_v1_commission
    generic_dir = work_dir_base / generic_commission_id
    if generic_dir.exists():
        shutil.rmtree(generic_dir)


def test_workshop_manager_v1_initialization(manager):
    """Tests basic initialization of the V1 WorkshopManager."""
    assert manager is not None
    # V1 __init__ is very simple, mainly checking it doesn't error.


def test_run_v1_commission_hello_world_success(manager, capsys):
    """Tests the end-to-end V1 workflow for a 'hello world' prompt."""
    result_path = manager.run_v1_commission(HELLO_WORLD_PROMPT, TEST_COMMISSION_ID)
    mock_code_path = Path(
        f"gandalf_workshop/commission_work/{TEST_COMMISSION_ID}/hello.py"
    )
    assert result_path == mock_code_path
    assert result_path.exists()
    with open(result_path, "r") as f:
        content = f.read()
        assert content == "print('Hello, World!')\n"

    captured = capsys.readouterr()
    assert (
        f"===== Starting V1 Workflow for Commission: {TEST_COMMISSION_ID} ====="
        in captured.out
    )
    assert "Workshop Manager: Invoking Planner Agent" in captured.out
    assert "Workshop Manager: Invoking Coder Agent" in captured.out
    assert "Workshop Manager: Invoking Auditor Agent" in captured.out

    import re

    # Use regex for more flexible matching of the truncated planner log
    # Focusing on the key content due to inconsistencies in exact str representation
    planner_log_pattern = r"Workshop Manager: Planner Agent returned plan:.*?Create a Python file that prints 'Hello, Wor"
    assert re.search(
        planner_log_pattern, captured.out
    ), f"Expected planner log pattern not found in output. Pattern: {planner_log_pattern}\nOutput: {captured.out}"
    assert (
        f"Workshop Manager: Coder Agent generated code at: {mock_code_path}" in captured.out
    )
    assert "Workshop Manager: Auditor Agent reported: AuditStatus.SUCCESS" in captured.out
    assert "Syntax check passed for 1 Python file." in captured.out
    assert (
        f"===== V1 Workflow for Commission: {TEST_COMMISSION_ID} Completed Successfully ====="
        in captured.out
    )


@patch("gandalf_workshop.workshop_manager.initialize_auditor_agent_v1")
def test_run_v1_commission_audit_failure(
    MockInitializeAuditor, manager, capsys
):
    """
    Tests the V1 commission workflow where the auditor reports a failure.
    """
    mock_code_path = Path(
        f"gandalf_workshop/commission_work/{TEST_COMMISSION_ID}/output.txt"
    )

    mock_audit_failure_message = "Critical security flaw detected!"
    mock_audit_instance = AuditOutput(
        status=AuditStatus.FAILURE, message=mock_audit_failure_message
    )
    MockInitializeAuditor.return_value = mock_audit_instance

    with pytest.raises(Exception) as excinfo:
        manager.run_v1_commission(OTHER_PROMPT, TEST_COMMISSION_ID)

    MockInitializeAuditor.assert_called_once()
    assert (
        f"Audit failed for commission '{TEST_COMMISSION_ID}': {mock_audit_failure_message}"
        in str(excinfo.value)
    )

    # Check that the file was still created by the mock coder before audit failed
    assert mock_code_path.exists()

    captured = capsys.readouterr()
    assert (
        f"Workshop Manager: Commission '{TEST_COMMISSION_ID}' failed audit. Reason: {mock_audit_failure_message}"
        in captured.out
    )
    assert (
        f"===== V1 Workflow for Commission: {TEST_COMMISSION_ID} Completed Successfully ====="
        not in captured.out
    )


def test_run_v1_commission_other_prompt_success(manager, capsys):
    """Tests the V1 workflow for a non-"hello world" prompt."""
    commission_id = "v1_non_hw_commission"
    other_prompt_work_dir = Path("gandalf_workshop/commission_work") / commission_id

    try:
        result_path = manager.run_v1_commission(OTHER_PROMPT, commission_id)
        assert result_path.name == "output.txt"
        assert result_path.exists()
        with open(result_path, "r") as f:
            content = f.read()
            assert f"Content for: {OTHER_PROMPT}" in content
            assert f"Task 1: Implement feature based on: {OTHER_PROMPT}" in content

        captured = capsys.readouterr()
        assert (
            f"===== V1 Workflow for Commission: {commission_id} Completed Successfully ====="
            in captured.out
        )
        assert "Workshop Manager: Auditor Agent reported: AuditStatus.SUCCESS" in captured.out
        assert "Verified presence of 1 file." in captured.out
    finally:
        if other_prompt_work_dir.exists():
            shutil.rmtree(other_prompt_work_dir)


def test_initialize_auditor_agent_v1_valid_python(tmp_path):
    """The auditor should succeed on syntactically valid Python code."""

    code_file = tmp_path / "example.py"
    code_file.write_text("print('ok')\n", encoding="utf-8")
    code_output = CodeOutput(code_path=code_file, message="test")

    audit_result = initialize_auditor_agent_v1(code_output, TEST_COMMISSION_ID)

    assert audit_result.status == AuditStatus.SUCCESS
    assert "Syntax check passed for 1 Python file." in audit_result.message
    assert "Verified presence of 1 file." in audit_result.message


def test_initialize_auditor_agent_v1_reports_syntax_error(tmp_path):
    """The auditor should fail if Python code contains syntax errors."""

    code_file = tmp_path / "broken.py"
    code_file.write_text("def bad(:\n", encoding="utf-8")
    code_output = CodeOutput(code_path=code_file, message="test")

    audit_result = initialize_auditor_agent_v1(code_output, TEST_COMMISSION_ID)

    assert audit_result.status == AuditStatus.FAILURE
    assert "SyntaxError" in audit_result.message


def test_initialize_auditor_agent_v1_missing_file(tmp_path):
    """The auditor should fail gracefully if the expected file is missing."""

    missing_file = tmp_path / "missing.py"
    code_output = CodeOutput(code_path=missing_file, message="test")

    audit_result = initialize_auditor_agent_v1(code_output, TEST_COMMISSION_ID)

    assert audit_result.status == AuditStatus.FAILURE
    assert str(missing_file) in audit_result.message
