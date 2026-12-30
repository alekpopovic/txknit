# 089 · InnoDB fixture

Milestone v1.2.0 · MySQL adapter · 1/8 · Effort high · Requires 088

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/12-v1.2.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 089.

## Deliverable

Pin a supported MySQL image and driver. Build an isolated test database with explicit InnoDB tables, strict SQL mode and UTC handling. Reject accidental use of non-test hosts.

Likely locations for this phase include adapters/mysql, integration/mysql, docs/mysql.md. Follow the existing layout where it differs. Phase goal — Add a carefully bounded MySQL InnoDB profile.

## Required evidence

Run two concurrent fixtures, query effective engine and modes, and verify teardown after failed setup.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/089.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.
