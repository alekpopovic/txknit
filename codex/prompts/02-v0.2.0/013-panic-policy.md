# 013 · Panic policy

Milestone v0.2.0 · Execution engine · 5/8 · Effort high · Requires 012

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/02-v0.2.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 013.

## Deliverable

Install deferred cleanup as soon as Begin succeeds. Re-propagate the original panic after best-effort rollback. Distinguish panic during commit from step panic and protect the original panic from cleanup errors.

Likely locations for this phase include run.go, errors.go, internal/testkit, run_test.go. Follow the existing layout where it differs. Phase goal — Make every exit path and transaction outcome explicit.

## Required evidence

Recover in the test only. Match the same sentinel pointer, verify rollback count and show a panicking observer cannot trigger a second finalization.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/013.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.
