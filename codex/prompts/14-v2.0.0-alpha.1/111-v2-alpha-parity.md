# 111 · v2 alpha parity

Milestone v2.0.0-alpha.1 · Scoped v2 API · 7/8 · Effort medium · Requires 110

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/14-v2.0.0-alpha.1.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 111.

## Deliverable

Port the fake suite and PostgreSQL adapters first. Document remaining dialects and extension status in an alpha matrix. Re-run unknown outcome and replay safety tests.

Likely locations for this phase include v2 development line, docs/v2, migration, testdata/v1. Follow the existing layout where it differs. Phase goal — Make step lifetime and transaction ownership visible in the type system.

## Required evidence

Compare v1 and v2 persisted states across identical fixtures. Differences must trace to an approved decision. No automatic publishing of alpha tags.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/111.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.
