# Jules Instructions

**Project:** Gandalf Workshop

**Meta-Instructions for Future Jules Iterations:**
* **At the end of your task you MUST update this file (`AGENTS.md`).** Do not create alternates or timestamped copies.
* **Summarize Your Accomplishments.** Capture the key changes you made and the status of the assigned branch.
* **Provide Clear Next Steps.** Use the current roadmap to outline the most logical follow-on tasks.
* **Include General Reminders:**
  * Reinforce adherence to `CONTRIBUTING.md`.
  * Point to the appropriate roadmap documents (e.g., `docs/roadmap/V1.md`, `docs/roadmap/V2.md`).
  * Confirm alignment with the broader vision in `docs/VERSION_ROADMAP.md` and related strategy docs.
  * Highlight the requirement to look for and follow any relevant `AGENTS.md` files in subdirectories.
* Your goal is to set the next Jules up for a smooth hand-off with all necessary context.

---

## Current State (after `feature/V1-auditor-agent-basic`)
* Implemented the V1 Auditor agent with lightweight static checks (`gandalf_workshop/artisan_guildhall/artisans.py`).
* Workshop Manager now invokes the real V1 Auditor and propagates its results (`gandalf_workshop/workshop_manager.py`).
* Expanded unit tests to cover the Auditor’s behavior and updated manager workflow coverage (`gandalf_workshop/tests/test_workshop_manager.py`).
* Marked the auditor milestone as complete in the roadmap (`docs/roadmap/V1.md`).
* All tests pass via `pytest`.

## Recommended Next Steps
1. **`feature/V1-coder-agent-basic`:** Implement a minimal Coder agent that consumes `PlanOutput` and produces code artifacts instead of relying on inline mocks. Keep it simple but deterministic so the auditor can validate the output.
2. **Integration Feedback Loop:** Once a real coder exists, update `WorkshopManager` (and tests) so failed audits can loop back to the coder or surface actionable remediation guidance, matching the behavior outlined in `docs/roadmap/V1.md`.
3. **Prepare for E2E Testing:** Begin outlining the structure for `feature/V1-e2e-testing-framework` (smoke tests around the hello-world commission) so we can rapidly verify the orchestrator once coder + auditor are real.
4. **Branch Hygiene:** Ensure work continues to flow through `feature/V1-*` branches and lands in `develop/V1` when integration-ready.

## General Reminders
* Follow the practices in `CONTRIBUTING.md` (style, testing, commit hygiene).
* Use `docs/roadmap/V1.md` for near-term priorities and check `docs/VERSION_ROADMAP.md` to keep aligned with the multi-version plan.
* Before editing any file, inspect for scoped `AGENTS.md` files to honor local instructions.
* Maintain TDD discipline—extend or add tests alongside new functionality, and run `make test`/`pytest` before hand-off.

Good luck, and keep the Workshop humming!
