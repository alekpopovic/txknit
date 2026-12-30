# 114 · Migration rewrite

Milestone v2.0.0-beta.1 · Migration and parity · 2/8 · Effort high · Requires 113

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/15-v2.0.0-beta.1.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 114.

## Deliverable

Implement explicit opt-in edits for safe import and signature rewrites only. Default to a diff, skip generated files and refuse ambiguous changes. Offer reviewable rollback instructions.

Likely locations for this phase include cmd/txknit-migrate, docs/migration, examples, adapters, contrib. Follow the existing layout where it differs. Phase goal — Move all supported integrations to v2 and rehearse reversible consumer upgrades.

## Required evidence

Apply twice to a scratch consumer with a clean Git index. Second run is empty, tests pass and a manual-review case remains untouched.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/114.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.
