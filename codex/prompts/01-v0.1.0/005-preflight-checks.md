# 005 · Preflight checks

Milestone v0.1.0 · Core model · 5/8 · Effort medium · Requires 004

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/01-v0.1.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 005.

## Deliverable

Validate all names, UTF-8, byte limit, duplicate names, nil operations and empty plans before Begin. Add stable validation codes with step positions and support errors.Is.

Likely locations for this phase include go.mod, doc.go, plan.go, plan_test.go. Follow the existing layout where it differs. Phase goal — Build a plan without opening a database connection.

## Required evidence

Table-test boundaries 0, 1, 64, 65 bytes, duplicate names and empty input. Validation must make zero calls to Beginner.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/005.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.
