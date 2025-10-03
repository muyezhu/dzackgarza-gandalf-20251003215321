import pytest
import shutil
from pathlib import Path
from unittest.mock import patch

from gandalf_workshop.workshop_manager import WorkshopManager
from gandalf_workshop.specs.data_models import (
    PlanOutput,
    CodeOutput,
    AuditOutput,
    AuditStatus,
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
    """Cleans up the commission work directory and audit directory before and after each test."""
    work_dir_base = Path("gandalf_workshop/commission_work")
    audit_dir_base = Path("gandalf_workshop/audits")

    # Clean before test, if it exists from a previous failed run
    test_specific_dir = work_dir_base / TEST_COMMISSION_ID
    if test_specific_dir.exists():
        shutil.rmtree(test_specific_dir)
    
    test_audit_dir = audit_dir_base / TEST_COMMISSION_ID
    if test_audit_dir.exists():
        shutil.rmtree(test_audit_dir)

    yield  # This is where the test runs

    # Clean after test
    if test_specific_dir.exists():
        shutil.rmtree(test_specific_dir)
    if test_audit_dir.exists():
        shutil.rmtree(test_audit_dir)
    # Clean up a generic dir too, if created by non-helloworld prompt tests
    generic_commission_id = "v1_commission"  # default id in run_v1_commission
    generic_dir = work_dir_base / generic_commission_id
    if generic_dir.exists():
        shutil.rmtree(generic_dir)
    generic_audit_dir = audit_dir_base / generic_commission_id
    if generic_audit_dir.exists():
        shutil.rmtree(generic_audit_dir)


def test_workshop_manager_v1_initialization(manager):
    """Tests basic initialization of the V1 WorkshopManager."""
    assert manager is not None
    # V1 __init__ is very simple, mainly checking it doesn't error.


def test_run_v1_commission_hello_world_success(manager, capsys):
    """
    Tests the V1 commission workflow for a 'hello world' prompt.
    Now uses the real auditor agent, so we don't mock it.
    """
    # Note: We're not mocking the auditor anymore - it's real now
    # So we need to adjust our test expectations
    
    result_path = manager.run_v1_commission(HELLO_WORLD_PROMPT, TEST_COMMISSION_ID)

    # The hello.py file should exist
    assert result_path.exists()
    assert result_path.name == "hello.py"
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
    planner_log_pattern = r"Workshop Manager: Planner Agent returned plan:.*?Create a Python file that prints 'Hello, Wor"
    assert re.search(
        planner_log_pattern, captured.out
    ), f"Expected planner log pattern not found in output. Pattern: {planner_log_pattern}\nOutput: {captured.out}"
    
    # Check for auditor output - it will find a print statement (low severity)
    assert "V1 Basic Auditor Agent activated" in captured.out
    assert "Audit passed" in captured.out  # Should pass even with low issues
    assert "AuditStatus.SUCCESS" in captured.out
    
    assert (
        f"===== V1 Workflow for Commission: {TEST_COMMISSION_ID} Completed Successfully ====="
        in captured.out
    )
    
    # Check that an audit report was created
    audit_dir = Path("gandalf_workshop/audits") / TEST_COMMISSION_ID
    assert audit_dir.exists()
    audit_reports = list(audit_dir.glob("audit_report_*.json"))
    assert len(audit_reports) > 0


def test_run_v1_commission_audit_with_dangerous_code(manager, capsys, tmp_path):
    """
    Tests the V1 commission workflow where the auditor detects dangerous code.
    """
    # Create a temporary Python file with dangerous code
    dangerous_file = tmp_path / "dangerous.py"
    dangerous_file.write_text("""
import pickle
import subprocess

password = "secret123"

def unsafe():
    eval("print('dangerous')")
    exec("x = 10")
""")
    
    # Manually create the commission directory and place the dangerous file
    commission_dir = Path("gandalf_workshop/commission_work") / TEST_COMMISSION_ID
    commission_dir.mkdir(parents=True, exist_ok=True)
    target_file = commission_dir / "dangerous.py"
    shutil.copy(dangerous_file, target_file)
    
    # Mock the workflow to use our dangerous file
    with patch("gandalf_workshop.workshop_manager.initialize_planner_agent_v1") as mock_planner:
        mock_planner.return_value = PlanOutput(tasks=["Create dangerous code"])
        
        # Mock the coder to return our dangerous file
        original_run = manager.run_v1_commission
        def mock_run(prompt, commission_id):
            # Let planner run
            plan_output = mock_planner(prompt, commission_id)
            # Skip coder, use our file
            code_output = CodeOutput(code_path=target_file, message="Dangerous code")
            # Now run the real auditor
            from gandalf_workshop.artisan_guildhall.artisans import initialize_auditor_agent_v1
            audit_output = initialize_auditor_agent_v1(code_output, commission_id)
            
            if audit_output.status == AuditStatus.FAILURE:
                raise Exception(f"Audit failed for commission '{commission_id}': {audit_output.message}")
            return code_output.code_path
        
        with patch.object(manager, 'run_v1_commission', mock_run):
            with pytest.raises(Exception) as excinfo:
                manager.run_v1_commission("Create dangerous code", TEST_COMMISSION_ID)
            
            assert "Audit failed" in str(excinfo.value)


def test_run_v1_commission_other_prompt_mock_success(manager, capsys):
    """
    Tests V1 commission with a non-"hello world" prompt, relying on current mock success.
    This test verifies the path for generic prompts in the current mock implementation.
    """
    commission_id = "v1_non_hw_commission"
    other_prompt_work_dir = Path("gandalf_workshop/commission_work") / commission_id
    other_audit_dir = Path("gandalf_workshop/audits") / commission_id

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
    finally:
        if other_prompt_work_dir.exists():
            shutil.rmtree(other_prompt_work_dir)
        if other_audit_dir.exists():
            shutil.rmtree(other_audit_dir)


# Future tests could involve patching the actual agent initialization functions
# (e.g., initialize_planner_agent_v1) once they are implemented in artisans.py,
# rather than patching the data models themselves.
# For now, the direct patching of data model instantiation within run_v1_commission
# is a workaround for the current direct instantiation in the manager.
