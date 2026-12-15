## Make no mistakes

Run only in build mode. The goal is a working minimum viable product (MVP) someone can demonstrate from a clean start. For an existing product, finish the requested journey and preserve the rest.

### Decide where execution belongs

- **Here, with an authorized project.** Implement in that project. Respect existing work, local conventions and user constraints. If the destination, permission to edit or target folder remains unclear, keep work separate and state the assumption. Never guess which existing project to change.
- **Another builder.** Leave this workspace untouched. Produce one self-contained prompt for that destination with the brief, scope, revision plan, implementation steps, checks, per-file review instructions below and demo handoff. Spell them out so it works without this skill. Label the build pending. Do not send it.
- **Here, without file or execution tools.** Deliver the complete runnable files or patch, automated checks and launch instructions when possible. Work from supplied source for existing projects. If essential source is missing, name it and provide the builder prompt. Mark unexecuted work unverified.

### Build the smallest complete journey

1. Turn the rough idea into a short brief. Name the user, starting state, main action, observable result, constraints and what can wait. Use the category's terminology, stack and edge cases. Decide what would count as a successful demo.
2. Write a **revision plan** before editing and keep it current. For each acceptance case track the affected path, expected result, check, status and next correction. Start with the core flow, then failure recovery, independent review and a clean demo. Continue without waiting for sign-off unless an unresolved decision blocks the build.
3. Build from the real entry point through logic, storage or integrations to visible feedback. Use the simplest fitting design. Make promised controls functional. Handle relevant empty, invalid, boundary, duplicate, interrupted and retry states. For interfaces check keyboard access, readable errors and target screen sizes. For services and tools check their public input and output contracts.
4. Apply security and safety to the actual data flow. Validate external input, enforce intended permissions at the trusted boundary, minimize stored data and keep private values out of clients, logs and fixtures. Use safe defaults, isolated demo data and reversible changes. Simulate external side effects unless explicitly authorized. Identify simulations and their limits. Never substitute a mock for a promised working core feature.
5. Save and run a repeatable, isolated check through the real interface for the happy path, a relevant edge or failure case and a behavior to preserve. Assert specific outputs. Run applicable project checks and reproduce existing bugs before fixing when feasible. Record expected vs actual, including failures.

### Review, revise and demonstrate

1. After implementation, read the code again. Trace the entire journey a second time from the actual entry point through each boundary and back. Check registrations, imports, contracts, configuration and error handling against the running behavior. A passing build alone cannot establish that the pieces are connected.
2. Inventory **every first-party code file in the MVP**, including unchanged files on the path, new or untracked files, tests and executable configuration. Include removed or renamed files and their callers. For a new project cover the whole project. For a larger existing repo state the feature boundary. Identify exclusions such as vendor or generated output and check the sources and generation process instead.
3. For **each file**, spawn a **fresh** `vt_file_reviewer` with the instructions below, or a fresh generic agent with the same brief. Give it the path, current revision or snapshot, acceptance cases, neighboring interfaces and relevant test evidence. One primary file per new agent. Never reuse the implementer or a previous reviewer. Run in bounded batches if needed. Wait for each report. Track path, revision, reviewer, evidence and disposition in the plan.
4. If delegation is unavailable or limited, perform a separate read-only pass per remaining file using the same checklist. Mark it **self-reviewed**. Record any unread files as **pending**. Never invent independent review or count a missing report as a pass.
5. Reconcile findings with the code. Record confirmed issues in the plan, prioritize demo blockers, safety and correctness, then simplify where useful. Fix in scope, add a regression check for each confirmed defect, and rerun. Refresh the inventory. New edits invalidate review of those files and any affected contracts. Repeat the second pass and fresh reviews for those paths until resolved or a concrete blocker remains.
6. Start clean with safe sample data and walk the real demo again. Compare coverage with the final inventory. Report **ready** only after the core flow and required checks pass with no unresolved blockers or review gaps. If independent review was unavailable, report the functional result separately and label independent review incomplete. Never promise zero defects.

Deliver the working files, setup and start instructions, a short demo with expected results, one command or action to rerun checks, and the updated revision plan. Summarize review coverage, fixes, remaining risks and unverified steps. Keep detailed per-file evidence available in the handoff or a linked local report. If blocked, say exactly what remains and how to resume.
