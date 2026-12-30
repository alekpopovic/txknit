# 113 · Migration inventory

Milestone v2.0.0-beta.1 · Migration and parity · 1/8 · Effort high · Requires 112

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/15-v2.0.0-beta.1.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 113.

## Deliverable

Build a read-only Go AST scanner for v1 imports, aliases, callback forms, borrowed execution and key access. Classify mechanical versus manual migrations.

Likely locations for this phase include cmd/txknit-migrate, docs/migration, examples, adapters, contrib. Follow the existing layout where it differs. Phase goal — Move all supported integrations to v2 and rehearse reversible consumer upgrades.

## Required evidence

Golden-test comments, alias imports, generics, shadowed identifiers and unsupported patterns. No files change during analysis.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/113.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.
