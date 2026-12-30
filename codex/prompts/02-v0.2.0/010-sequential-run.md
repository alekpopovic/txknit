# 010 · Sequential run

Milestone v0.2.0 · Execution engine · 2/8 · Effort medium · Requires 009

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/02-v0.2.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 010.

## Deliverable

Implement Run with preflight, one Begin, ordered operations over the same Q and exactly one Commit on success. Keep tentative results private until Commit confirms success.

Likely locations for this phase include run.go, errors.go, internal/testkit, run_test.go. Follow the existing layout where it differs. Phase goal — Make every exit path and transaction outcome explicit.

## Required evidence

Assert begin → a → b → commit. A begin failure invokes no steps and no rollback. Reject an already canceled context before Begin.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/010.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.
