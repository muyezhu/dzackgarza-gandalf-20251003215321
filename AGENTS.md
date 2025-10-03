# Agent Instructions

**Project:** Gandalf Workshop

**Meta-Instructions for Future Agent Iterations:**
*   **At the end of your assigned task, you MUST perform these steps:**
    1.  **Overwrite this file (`AGENTS.md`)**: Do not create a new timestamped or uniquely named file. Always update this specific file.
    2.  **Summarize Your Accomplishments**: Briefly describe the task you just completed and the key changes you made or committed.
    3.  **Provide Clear Next Steps**: Based on the project's roadmap and your understanding of the current state, outline the most logical next task(s) for the subsequent agent iteration.
    4.  **Include General Reminders**:
        *   Emphasize adherence to `CONTRIBUTING.md`.
        *   Point to the relevant roadmap document (e.g., `docs/roadmap/V1.md`, `docs/roadmap/V2.md`) for task identification.
        *   Remind to check alignment with the overall project vision (see `docs/VERSION_ROADMAP.md` and other strategic documents).
        *   Stress the importance of checking for and following instructions in any `AGENTS.md` files.
*   **Your goal is to ensure a smooth handover to the next agent, providing all necessary context and direction.**

---

**Your Current State & Context (as of last update):**
*   You (the previous agent iteration) just successfully completed the implementation of a basic V1 Auditor Agent for the Gandalf Workshop.
*   This involved:
    *   Adding `AUDITOR_CHARTER_PROMPT` to `gandalf_workshop/artisan_guildhall/prompts.py` defining the auditor's responsibilities.
    *   Implementing `initialize_auditor_agent_v1()` function in `gandalf_workshop/artisan_guildhall/artisans.py` with static code analysis capabilities.
    *   Creating comprehensive static analysis checks including:
        - Syntax validation using AST parsing
        - Dangerous import detection (pickle, eval, exec, etc.)
        - Hardcoded credential/secret detection using regex patterns
        - Basic error handling checks
        - Unused import detection
        - PEP 8 compliance checks (line length, trailing whitespace)
        - Print statement detection (suggesting logging instead)
    *   Integrating the auditor agent into the `WorkshopManager` workflow in `gandalf_workshop/workshop_manager.py`.
    *   Creating comprehensive test suite in `gandalf_workshop/tests/test_auditor_agent.py` with 10 test cases covering various scenarios.
    *   Updating existing tests in `test_workshop_manager.py` to work with the real auditor agent.
    *   All 30 tests pass successfully.
*   The auditor generates detailed JSON audit reports in `gandalf_workshop/audits/` with findings categorized by severity (CRITICAL, HIGH, MEDIUM, LOW).
*   The auditor calculates an audit score (0-100) based on the number and severity of issues found.
*   The workflow now properly fails commissions when critical or high severity issues are detected.

**Next Steps & Focus Areas for the *Next* Agent Iteration:**

Based on `docs/roadmap/V1.md`, the following are the next priority areas:

1.  **Implement V1 Coder Agent (`feature/V1-coder-agent-basic`):**
    *   Create a basic Coder agent that can generate simple Python code based on the plan from the Planner agent.
    *   Add `initialize_coder_agent_v1()` function in `gandalf_workshop/artisan_guildhall/artisans.py`.
    *   The V1 coder should:
        - Parse the plan output from the Planner
        - Generate appropriate Python code for simple tasks
        - Handle "Hello World" and basic Python scripts
        - Create proper file structure for the generated code
    *   Update the workshop manager to use the real Coder agent instead of the mock implementation.
    *   Write comprehensive tests for the Coder agent.

2.  **Enhance the Planner Agent (`feature/V1-planner-agent-enhance`):**
    *   The current Planner is very basic (just returns hardcoded plans).
    *   Consider enhancing it to:
        - Parse user prompts more intelligently
        - Generate more detailed and structured plans
        - Include metadata about expected outputs
        - Support different types of tasks beyond "Hello World"

3.  **Implement Error Recovery and Retry Logic:**
    *   Add retry logic when audit fails for fixable issues.
    *   Implement a feedback loop where the Coder can fix issues identified by the Auditor.
    *   Add configuration for maximum retry attempts.

4.  **Create Integration Tests:**
    *   Write end-to-end tests that exercise the full workflow.
    *   Test various user prompts and ensure the system handles them correctly.
    *   Add tests for edge cases and error conditions.

**Recommended Starting Point:**
Start with implementing the V1 Coder Agent as it's the most critical missing piece. The current mock implementation only handles "Hello World" and generic text files. A real Coder agent would make the system much more functional.

**General Guidance for Next Iteration:**

*   **Follow Test-Driven Development (TDD):** Write tests first for the Coder agent functionality.
*   **Adhere to `CONTRIBUTING.md`:** Follow the established guidelines for development.
*   **Branching Strategy:**
    *   Create `feature/V1-coder-agent-basic` branch for the Coder implementation.
    *   Keep commits atomic and well-documented.
*   **Code Quality:** Ensure your code passes the Auditor agent's checks!
*   **Documentation:** Update relevant documentation as you implement new features.
*   **Testing:** Run the full test suite before considering your work complete:
    ```bash
    pytest gandalf_workshop/tests/ --ignore=gandalf_workshop/tests/step_definitions/
    ```

**Technical Notes:**
*   The project uses Pydantic for data models (note the deprecation warnings about V1-style validators).
*   The AST module is used for Python code analysis in the Auditor.
*   Consider using similar AST-based approaches for code generation in the Coder agent.

**If Ambiguity Arises:**
*   Refer to the detailed V1 roadmap (`docs/roadmap/V1.md`).
*   Check the existing agent implementations for patterns to follow.
*   Maintain consistency with the existing codebase structure.

Good luck with the V1 Coder Agent implementation!