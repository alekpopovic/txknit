# 004 · Immutable plan

Milestone v0.1.0 · Core model · 4/8 · Effort medium · Requires 003

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/01-v0.1.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 004.

## Deliverable

Implement the zero-value Plan[Q] and append-by-copy Then for named operations. Provide a context-aware callback with a read-only result view and internal storage for later typed projections.

Likely locations for this phase include go.mod, doc.go, plan.go, plan_test.go. Follow the existing layout where it differs. Phase goal — Build a plan without opening a database connection.

## Required evidence

Fork the same base into two plans with spare slice capacity. Appending to either branch must leave the other and the base unchanged.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/004.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.
