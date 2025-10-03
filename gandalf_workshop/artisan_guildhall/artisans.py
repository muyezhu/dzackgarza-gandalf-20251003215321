"""
artisans.py - The Assembly Hall for Specialist Artisan Crews

This module provides functions to initialize and configure "Artisan Crews"
(specialized AI agent teams). It's like a workshop assembly hall where the
Workshop Manager briefs craftsmen (Planner, Coder, Inspector crews) before
they start a commission. Each function here would typically set up agents
(e.g., using CrewAI, AutoGen, LangGraph) with charters, tools, and context.
This module provides functions to initialize and configure "Artisan Crews"
(specialized AI agent teams). It's like a workshop assembly hall where the
Workshop Manager briefs craftsmen (Planner, Coder, Inspector crews) before
they start a commission. Each function here would typically set up agents
(e.g., using CrewAI, AutoGen, LangGraph) with charters, tools, and context.
"""

# from .prompts import (PLANNER_CHARTER_PROMPT, CODER_CHARTER_PROMPT,
#                       GENERAL_INSPECTOR_CHARTER_PROMPT)
# Import necessary AI framework components here, e.g.:
# from crewai import Agent, Task, Crew, Process

import yaml
import logging
import ast
import json
import re
import subprocess
from pathlib import Path
from datetime import datetime, timezone
from typing import List, Dict, Tuple, Optional

# from .prompts import (PLANNER_CHARTER_PROMPT, CODER_CHARTER_PROMPT,
#                       GENERAL_INSPECTOR_CHARTER_PROMPT, AUDITOR_CHARTER_PROMPT)
# Import necessary AI framework components here, e.g.:
# from crewai import Agent, Task, Crew, Process
from gandalf_workshop.specs.data_models import (
    PlanOutput, 
    PMReview, 
    PMReviewDecision,
    AuditOutput,
    AuditStatus,
    CodeOutput
)


# Metaphor: These functions are like the Workshop Manager's assistants who
# know how to quickly assemble Planners, Coders, or Inspectors, providing
# them with their official charters (prompts) and tools.
# Metaphor: These functions are like the Workshop Manager's assistants who
# know how to quickly assemble Planners, Coders, or Inspectors, providing
# them with their official charters (prompts) and tools.


def initialize_planning_crew():
    """
    Assembles and initializes a "Planning Crew" of AI agents.
    Metaphor: Gathers the Master Draftsmen and Architectural Scribes in the
    Design Studio, handing them their charter and tools to create a new
    Blueprint.

    This crew would be responsible for taking a user prompt and generating
    a detailed `blueprint.yaml` file.
    """
    # Placeholder for actual crew initialization (e.g., CrewAI setup)
    # Example (conceptual):
    # planner_agent = Agent(
    #   role='Lead Blueprint Architect',
    #   goal='Create a comprehensive and actionable blueprint from a user '
    #        'request.',
    #   backstory='A seasoned architect renowned for clarity and foresight '
    #             'in design.',
    #   instructions=PLANNER_CHARTER_PROMPT,
    #   verbose=True
    # )
    # planning_task = Task(
    #   description='Analyze the user request and generate a blueprint.yaml '
    #               'file.',
    #   agent=planner_agent
    # )
    # planning_crew = Crew(
    #   agents=[planner_agent],
    #   tasks=[planning_task],
    #   process=Process.sequential
    # )
    # return planning_crew
    print("Artisan Assembly: Planning Crew initialized (placeholder).")


def initialize_coding_crew():
    """
    Assembles and initializes a "Coding Crew" of AI agents.
    Metaphor: Summons the Master Builders and Code Smiths to the Main
    Workbench, providing them with the Blueprint and tools to construct the
    Product.

    This crew takes a `blueprint.yaml` and (optionally) an
    `inspection_report.json` to generate or revise the product code.
    """
    # Placeholder for actual crew initialization
    # Example (conceptual):
    # coder_agent = Agent(
    #   role='Lead Software Artisan',
    #   goal='Implement the product specifications from the blueprint and '
    #        'address any reported flaws.',
    #   backstory='A meticulous craftsman dedicated to producing high-quality, '
    #             'functional code.',
    #   instructions=CODER_CHARTER_PROMPT,
    #   verbose=True
    # )
    # # ... more agents for testing, specific component development etc.
    # coding_task = Task(
    #   description='Develop or revise the product based on the blueprint and '
    #               'inspection report.',
    #   agent=coder_agent
    # )
    # coding_crew = Crew(
    #   agents=[coder_agent], # Potentially more agents
    #   tasks=[coding_task],
    #   process=Process.sequential
    # )
    # return coding_crew
    print("Artisan Assembly: Coding Crew initialized (placeholder).")


def initialize_inspection_crew():
    """
    Assembles and initializes an "Inspection Crew" of AI agents.
    Metaphor: Calls upon the Guild of Quality Assessors and Scrutineers
    to the Quality Control Lab, tasking them with examining a Product
    against its Blueprint.

    This crew takes a product and its `blueprint.yaml` to produce an
    `inspection_report.json`. It might include various specialized
    inspectors.
    """
    # Placeholder for actual crew initialization
    # Example (conceptual):
    # lead_inspector_agent = Agent(
    #   role='Chief Quality Inspector',
    #   goal='Conduct a thorough inspection of the product against its '
    #        'blueprint and generate a detailed inspection report.',
    #   backstory='An uncompromising guardian of quality with an eagle eye '
    #             'for detail.',
    #   instructions=GENERAL_INSPECTOR_CHARTER_PROMPT,  # May be specialized
    #   verbose=True
    # )
    # # Could add more specialized inspector agents here (e.g., security,
    # # compliance)
    # inspection_task = Task(
    #   description='Inspect the submitted product against the blueprint and '
    #               'document all findings.',
    #   agent=lead_inspector_agent
    # )
    # inspection_crew = Crew(
    #   agents=[lead_inspector_agent],  # Potentially more specialized
    #                                   # inspectors
    #   tasks=[inspection_task],
    #   process=Process.sequential
    # )
    # return inspection_crew
    print("Artisan Assembly: Inspection Crew initialized (placeholder).")


# V1 Basic Agents - these are simple functions for now, not full "crews"
# They will be integrated into the V1 WorkshopManager orchestrator loop.
# PlanOutput is already imported at the top of the file.


def initialize_planner_agent_v1(user_prompt: str, commission_id: str) -> PlanOutput:
    """
    Initializes and runs a basic V1 Planner Agent.
    For V1, this is a simple function that returns a predefined plan
    based on the user prompt. It does not involve a full LLM crew.

    Args:
        user_prompt: The initial request from the client.
        commission_id: A unique ID for this commission.

    Returns:
        A PlanOutput object.
    """
    print(
        f"Artisan Assembly: V1 Basic Planner Agent activated for commission "
        f"'{commission_id}'."
    )
    print(f"  User Prompt: {user_prompt[:100]}...")  # Log a snippet of the prompt

    if "hello world" in user_prompt.lower():
        plan = PlanOutput(
            tasks=["Create a Python file that prints 'Hello, World!'"], details=None
        )
        print("  V1 Planner: Generated 'Hello, World!' plan.")
    else:
        plan = PlanOutput(
            tasks=[f"Task 1: Implement feature based on: {user_prompt}"], details=None
        )
        print(f"  V1 Planner: Generated generic plan for: {user_prompt[:50]}...")

    return plan


def initialize_pm_review_crew(blueprint_path, commission_id, blueprint_version="1.0"):
    """
    Simulates the PM Review Crew analyzing a blueprint.
    Metaphor: The Chief Strategist pores over the Blueprint, comparing it
    against the original Commission's grand vision.

    For this mock implementation, it makes a simple decision.
    In a real system, this would involve an LLM agent using PM_CHARTER_PROMPT.

    Args:
        blueprint_path (pathlib.Path): Path to the blueprint.yaml file.
        commission_id (str): The ID of the commission.
        blueprint_version (str): The version of the blueprint being reviewed.

    Returns:
        pathlib.Path: Path to the generated PM_Review.json file.
    """
    # Imports moved to top of file

    print(
        f"Artisan Assembly: PM Review Crew activated for blueprint: "
        f"{blueprint_path}"
    )

    # Mock decision logic:
    # Read blueprint summary. If "simple" or "mvp", approve. Else, request revision.
    try:
        with open(blueprint_path, "r") as f:
            blueprint_content = yaml.safe_load(f)
        summary = blueprint_content.get("project_summary", "").lower()
        if "complex" in summary:
            decision = PMReviewDecision.REVISION_REQUESTED
            rationale = (
                "Mock PM Review: Blueprint needs revision. "
                "Summary indicates complexity. Please simplify."  # Added "Please simplify"
            )
            suggested_focus_areas = [
                "project_summary",
                "product_specifications.modules",
            ]
        elif "simple" in summary or "mvp" in summary:  # Only if not complex
            decision = PMReviewDecision.APPROVED
            rationale = (
                "Mock PM Review: Blueprint approved. "
                "Summary indicates a simple or MVP scope."
            )
            suggested_focus_areas = None
        else:  # Default if neither complex, simple, nor mvp explicitly mentioned
            decision = PMReviewDecision.REVISION_REQUESTED
            rationale = (
                "Mock PM Review: Blueprint needs revision. Scope clarity needed "
                "(neither explicitly simple/mvp nor complex)."
            )
            suggested_focus_areas = ["project_summary"]
    except Exception as e:  # pylint: disable=broad-except
        logger = logging.getLogger(__name__)
        logger.error(
            f"Mock PM Review: Error reading blueprint {blueprint_path}. "
            f"Defaulting to REVISION_REQUESTED.",
            exc_info=True,
        )
        decision = PMReviewDecision.REVISION_REQUESTED
        rationale = (
            f"Mock PM Review: Error reading blueprint. Defaulting to "
            f"REVISION_REQUESTED. Error: {e} (See logs for details)"
        )
        suggested_focus_areas = ["project_summary"]

    review_data = PMReview(
        commission_id=commission_id,
        blueprint_path=str(blueprint_path.resolve()),
        blueprint_version_reviewed=blueprint_version,
        review_timestamp=datetime.now(timezone.utc),
        pm_agent_id="Mock_PM_Agent_v0.1",
        decision=decision,
        rationale=rationale,
        suggested_focus_areas_for_revision=suggested_focus_areas,
    )

    # Define reviews directory
    reviews_dir = Path("gandalf_workshop/reviews") / commission_id
    reviews_dir.mkdir(parents=True, exist_ok=True)

    # Create a unique filename for the review
    timestamp_str = review_data.review_timestamp.strftime("%Y%m%d_%H%M%S_%f")
    review_file_path = reviews_dir / f"pm_review_{timestamp_str}.json"

    with open(review_file_path, "w") as f:
        f.write(review_data.model_dump_json(indent=2))

    print(f"Artisan Assembly: PM Review Crew generated report: {review_file_path}")
    return review_file_path


# The __main__ block below was moved to a test in:
# gandalf_workshop/tests/test_artisans.py
# to allow pytest to include its logic in coverage reports.


def initialize_auditor_agent_v1(code_output: CodeOutput, commission_id: str) -> AuditOutput:
    """
    Initializes and runs a basic V1 Auditor Agent.
    For V1, this performs static code analysis on the generated code.
    
    Args:
        code_output: The CodeOutput from the Coder Agent containing the code path.
        commission_id: A unique ID for this commission.
    
    Returns:
        An AuditOutput object with the audit results.
    """
    print(
        f"Artisan Assembly: V1 Basic Auditor Agent activated for commission "
        f"'{commission_id}'."
    )
    print(f"  Code Path: {code_output.code_path}")
    
    # Initialize audit findings
    findings = []
    critical_issues = []
    high_issues = []
    medium_issues = []
    low_issues = []
    
    # Check if the code path exists
    if not code_output.code_path.exists():
        return AuditOutput(
            status=AuditStatus.FAILURE,
            message=f"Code path does not exist: {code_output.code_path}",
            report_path=None
        )
    
    # Process Python files
    if code_output.code_path.is_file():
        files_to_audit = [code_output.code_path] if code_output.code_path.suffix == '.py' else []
    else:
        files_to_audit = list(code_output.code_path.rglob("*.py"))
    
    for file_path in files_to_audit:
        print(f"  Auditing file: {file_path}")
        file_findings = _audit_python_file(file_path)
        findings.extend(file_findings)
        
        # Categorize findings by severity
        for finding in file_findings:
            severity = finding.get("severity", "LOW")
            if severity == "CRITICAL":
                critical_issues.append(finding)
            elif severity == "HIGH":
                high_issues.append(finding)
            elif severity == "MEDIUM":
                medium_issues.append(finding)
            else:
                low_issues.append(finding)
    
    # Generate audit report
    audit_report_dir = Path("gandalf_workshop/audits") / commission_id
    audit_report_dir.mkdir(parents=True, exist_ok=True)
    
    timestamp_str = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    report_file_path = audit_report_dir / f"audit_report_{timestamp_str}.json"
    
    audit_report = {
        "commission_id": commission_id,
        "code_path": str(code_output.code_path.resolve()),
        "audit_timestamp": datetime.now(timezone.utc).isoformat(),
        "auditor_agent_id": "V1_Basic_Auditor_v0.1",
        "total_issues": len(findings),
        "critical_issues": len(critical_issues),
        "high_issues": len(high_issues),
        "medium_issues": len(medium_issues),
        "low_issues": len(low_issues),
        "findings": findings,
        "audit_score": _calculate_audit_score(critical_issues, high_issues, medium_issues, low_issues)
    }
    
    with open(report_file_path, "w") as f:
        json.dump(audit_report, f, indent=2, default=str)
    
    print(f"  Audit report generated: {report_file_path}")
    
    # Determine audit status
    if critical_issues or high_issues:
        status = AuditStatus.FAILURE
        message = (
            f"Audit failed: Found {len(critical_issues)} critical and "
            f"{len(high_issues)} high severity issues."
        )
    elif medium_issues:
        status = AuditStatus.SUCCESS
        message = (
            f"Audit passed with warnings: Found {len(medium_issues)} medium severity issues."
        )
    else:
        status = AuditStatus.SUCCESS
        message = f"Audit passed: Found only {len(low_issues)} low severity issues."
    
    print(f"  V1 Auditor: {message}")
    
    return AuditOutput(
        status=status,
        message=message,
        report_path=report_file_path
    )


def _audit_python_file(file_path: Path) -> List[Dict]:
    """
    Performs static analysis on a Python file.
    
    Args:
        file_path: Path to the Python file to audit.
    
    Returns:
        List of findings (issues) found in the file.
    """
    findings = []
    
    try:
        with open(file_path, "r") as f:
            content = f.read()
            lines = content.splitlines()
    except Exception as e:
        findings.append({
            "file": str(file_path),
            "severity": "CRITICAL",
            "type": "FILE_READ_ERROR",
            "message": f"Failed to read file: {e}",
            "line": None
        })
        return findings
    
    # 1. Syntax validation
    try:
        ast.parse(content)
    except SyntaxError as e:
        findings.append({
            "file": str(file_path),
            "severity": "CRITICAL",
            "type": "SYNTAX_ERROR",
            "message": f"Syntax error: {e}",
            "line": e.lineno if hasattr(e, 'lineno') else None
        })
        # If syntax is invalid, skip other checks
        return findings
    
    # 2. Check for dangerous imports
    dangerous_imports = {
        "pickle": "HIGH",
        "eval": "CRITICAL",
        "exec": "CRITICAL",
        "compile": "HIGH",
        "__import__": "HIGH",
        "os.system": "HIGH",
        "subprocess": "MEDIUM"
    }
    
    tree = ast.parse(content)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in dangerous_imports:
                    findings.append({
                        "file": str(file_path),
                        "severity": dangerous_imports[alias.name],
                        "type": "DANGEROUS_IMPORT",
                        "message": f"Potentially dangerous import: {alias.name}",
                        "line": node.lineno
                    })
        elif isinstance(node, ast.ImportFrom):
            module = node.module or ""
            for alias in node.names:
                full_name = f"{module}.{alias.name}" if module else alias.name
                if full_name in dangerous_imports or module in dangerous_imports:
                    severity = dangerous_imports.get(full_name) or dangerous_imports.get(module, "MEDIUM")
                    findings.append({
                        "file": str(file_path),
                        "severity": severity,
                        "type": "DANGEROUS_IMPORT",
                        "message": f"Potentially dangerous import: {full_name}",
                        "line": node.lineno
                    })
    
    # 3. Check for hardcoded credentials or secrets
    secret_patterns = [
        (r'(password|passwd|pwd)\s*=\s*["\'][^"\']+["\']', "HIGH", "HARDCODED_SECRET"),
        (r'(api_key|apikey|api_token)\s*=\s*["\'][^"\']+["\']', "HIGH", "HARDCODED_API_KEY"),
        (r'(secret|token)\s*=\s*["\'][^"\']+["\']', "HIGH", "HARDCODED_SECRET"),
        (r'(aws_access_key|aws_secret)\s*=\s*["\'][^"\']+["\']', "CRITICAL", "HARDCODED_AWS_CREDENTIAL"),
    ]
    
    for i, line in enumerate(lines, 1):
        line_lower = line.lower()
        for pattern, severity, issue_type in secret_patterns:
            if re.search(pattern, line_lower):
                findings.append({
                    "file": str(file_path),
                    "severity": severity,
                    "type": issue_type,
                    "message": f"Potential hardcoded credential found",
                    "line": i
                })
    
    # 4. Check for missing error handling in main code blocks
    has_try_except = False
    for node in ast.walk(tree):
        if isinstance(node, ast.Try):
            has_try_except = True
            # Check for bare except
            for handler in node.handlers:
                if handler.type is None:
                    findings.append({
                        "file": str(file_path),
                        "severity": "MEDIUM",
                        "type": "BARE_EXCEPT",
                        "message": "Bare except clause found (catches all exceptions)",
                        "line": handler.lineno
                    })
    
    # 5. Check for unused imports (basic check)
    imported_names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imported_names.add(alias.asname or alias.name.split('.')[0])
        elif isinstance(node, ast.ImportFrom):
            for alias in node.names:
                imported_names.add(alias.asname or alias.name)
    
    # Check which imports are used
    used_names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Name):
            used_names.add(node.id)
        elif isinstance(node, ast.Attribute):
            if isinstance(node.value, ast.Name):
                used_names.add(node.value.id)
    
    unused_imports = imported_names - used_names - {'__future__'}  # Exclude __future__ imports
    for unused in unused_imports:
        findings.append({
            "file": str(file_path),
            "severity": "LOW",
            "type": "UNUSED_IMPORT",
            "message": f"Unused import: {unused}",
            "line": None  # Would need more complex tracking to get line number
        })
    
    # 6. Check for print statements (should use logging in production)
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == 'print':
                findings.append({
                    "file": str(file_path),
                    "severity": "LOW",
                    "type": "PRINT_STATEMENT",
                    "message": "Print statement found (consider using logging)",
                    "line": node.lineno
                })
    
    # 7. Basic PEP 8 checks
    for i, line in enumerate(lines, 1):
        # Line length check
        if len(line) > 100:  # Being lenient, PEP 8 recommends 79
            findings.append({
                "file": str(file_path),
                "severity": "LOW",
                "type": "LINE_TOO_LONG",
                "message": f"Line too long ({len(line)} > 100 characters)",
                "line": i
            })
        
        # Trailing whitespace
        if line.endswith(' ') or line.endswith('\t'):
            findings.append({
                "file": str(file_path),
                "severity": "LOW",
                "type": "TRAILING_WHITESPACE",
                "message": "Trailing whitespace found",
                "line": i
            })
    
    return findings


def _calculate_audit_score(critical: List, high: List, medium: List, low: List) -> float:
    """
    Calculate an audit score based on the number and severity of issues.
    
    Args:
        critical: List of critical issues
        high: List of high severity issues
        medium: List of medium severity issues
        low: List of low severity issues
    
    Returns:
        A score between 0 and 100, where 100 is perfect (no issues).
    """
    # Weighted scoring system
    score = 100.0
    score -= len(critical) * 25  # Critical issues heavily impact score
    score -= len(high) * 10      # High issues moderately impact score
    score -= len(medium) * 3     # Medium issues slightly impact score
    score -= len(low) * 0.5      # Low issues minimally impact score
    
    # Ensure score doesn't go below 0
    return max(0.0, score)
