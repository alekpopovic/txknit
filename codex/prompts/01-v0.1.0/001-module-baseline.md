# 001 · Module baseline

Milestone v0.1.0 · Core model · 1/8 · Effort medium · Requires none

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/01-v0.1.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 001.

## Deliverable

Inspect remotes and Go toolchain first. Initialize the proposed module only in an empty project. Declare the minimum supported Go version in go.mod and document a two-version CI policy. Add a real package comment and import smoke test.

Likely locations for this phase include go.mod, doc.go, plan.go, plan_test.go. Follow the existing layout where it differs. Phase goal — Build a plan without opening a database connection.

## Required evidence

Use a separate temporary consumer module with a local replace. A clean checkout must build without a go.work file.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/001.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.
