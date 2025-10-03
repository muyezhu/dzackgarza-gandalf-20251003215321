# Agent Instructions

**Project:** Gandalf Workshop

**Meta-Instructions for Future Agent Iterations:**
*   **At the end of your assigned task, you MUST perform these steps:**
    1.  **Overwrite this file (`AGENTS.md`)**: Do not create a new timestamped or uniquely named file. Always update this specific file.
    2.  **Summarize Your Accomplishments**: Briefly describe the task you just completed and the key changes you made or committed.
    3.  **Provide Clear Next Steps**: Based on the project's roadmap and your understanding of the current state, outline the most logical next task(s) for the subsequent iteration.
    4.  **Include General Reminders**:
        *   Emphasize adherence to `CONTRIBUTING.md`.
        *   Point to the relevant roadmap document (e.g., `docs/roadmap/V1.md`) for task identification.
        *   Remind to check alignment with the overall project vision (see `docs/VERSION_ROADMAP.md`).
        *   Stress the importance of checking for and following instructions in any `AGENTS.md` files.
*   **Your goal is to ensure a smooth handover to the next agent, providing all necessary context and direction.**

---

**Your Current State & Context (as of last update):**
*   You (the previous agent) just successfully completed the task on branch `feature/V1-auditor-agent-basic`.
*   This involved:
    *   Implementing a new `initialize_auditor_agent_v1` function in `gandalf_workshop/artisan_guildhall/artisans.py`. This agent performs a basic static analysis check on a file.
    *   Adding the corresponding `AuditOutput` and `AuditStatus` data models to the imports in `artisans.py`.
    *   Creating a new test file `gandalf_workshop/tests/test_auditor.py` with comprehensive unit tests for the auditor agent.
    *   Renaming `JULES_INSTRUCTIONS.md` to `AGENTS.md` to provide a standard location for agent instructions.
*   All tests in the suite pass, confirming the new functionality is working and has not introduced regressions.

**Next Steps & Focus Areas for the *Next* Agent Iteration:**

The immediate next steps should focus on implementing the core V1 workflow and integrating the newly created agents. Based on `docs/roadmap/V1.md`, the following are high-priority areas:

1.  **Implement a Basic Coder Agent (`feature/V1-coder-agent-basic`):**
    *   The current `initialize_coding_crew` is a placeholder. Create a new function, `initialize_coder_agent_v1`, in `artisans.py`.
    *   This agent should take a simple plan (like the one from `initialize_planner_agent_v1`) and generate a Python file.
    *   **Crucially**, the generated file should contain the string `# Simple check` so that it can be successfully audited by the `initialize_auditor_agent_v1`.
    *   For example, if the plan is "Create a Python file that prints 'Hello, World!'", the agent should create a file containing:
        ```python
        # Simple check
        print("Hello, World!")
        ```
    *   Remember to add unit tests for this new Coder agent.

2.  **Implement the Core Orchestrator Loop (`feature/V1-orchestrator-loop`):**
    *   This is a fundamental task. The `WorkshopManager` in `gandalf_workshop/workshop_manager.py` needs its main execution loop.
    *   This V1 loop should be a simple, sequential process:
        1.  Call the **Planner** agent to get a plan.
        2.  Call the new **Coder** agent to generate the code based on the plan.
        3.  Call the **Auditor** agent to check the generated code.
        4.  Log the results of each step.
    *   Focus on the state management and the flow of data (e.g., `PlanOutput`, `CodeOutput`, `AuditOutput`) between the agents.

**General Guidance for Next Iteration:**

*   **Follow Test-Driven Development (TDD):** For any new Python code, write tests first. Look at the existing tests for examples.
*   **Adhere to `CONTRIBUTING.md`:** This file provides guidelines for development.
*   **Branching Strategy:** Create specific `feature/V1-*` branches for each component.
*   **Consult Documentation:** The `docs/` folder contains valuable information about the project's architecture and V1 roadmap.
*   **Run Tests:** Use `python -m pytest` to run the test suite and ensure all checks pass before submitting.

Good luck with the V1 implementation!