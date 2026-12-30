# 068 · Transfer recipe

Milestone v0.9.0 · Go integrations · 4/8 · Effort medium · Requires 067

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/09-v0.9.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 068.

## Deliverable

Implement a two-account transfer with ordered locking, positive integer minor units, distinct account IDs, guarded balance updates and a stable request key. Store a receipt with the effects.

Likely locations for this phase include examples/sqlc, examples/gorm, examples/transfer, integration/consumers. Follow the existing layout where it differs. Phase goal — Make adoption straightforward in codebases using sqlc, GORM or handwritten SQL.

## Required evidence

Opposing transfers, insufficient funds and a duplicate request leave total funds conserved. A changed payload on the same key is rejected.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/068.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.
