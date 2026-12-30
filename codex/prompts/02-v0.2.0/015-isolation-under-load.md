# 015 · Isolation under load

Milestone v0.2.0 · Execution engine · 7/8 · Effort high · Requires 014

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/02-v0.2.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 015.

## Deliverable

Run a shared immutable plan concurrently with independent state stores. Exercise success, cancellation, rollback failure and malformed adapters. Add race and leak regression coverage.

Likely locations for this phase include run.go, errors.go, internal/testkit, run_test.go. Follow the existing layout where it differs. Phase goal — Make every exit path and transaction outcome explicit.

## Required evidence

Run at least 100 coordinated executions under the race detector with unique sentinels and a bounded deadline. No state crosses executions.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/015.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.
