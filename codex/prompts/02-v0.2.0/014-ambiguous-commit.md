# 014 · Ambiguous commit

Milestone v0.2.0 · Execution engine · 6/8 · Effort high · Requires 013

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/02-v0.2.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 014.

## Deliverable

Classify a commit transport failure as unknown unless a driver supplies definitive abort evidence. Never return usable results, invoke another commit, or replay unknown outcomes. Define cleanup ownership after Commit.

Likely locations for this phase include run.go, errors.go, internal/testkit, run_test.go. Follow the existing layout where it differs. Phase goal — Make every exit path and transaction outcome explicit.

## Required evidence

Fake lost acknowledgement after server success and confirmed server rejection. Require different outcomes, no retry and no false rollback claims.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/014.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.
