# 030 · Result lifetime

Milestone v0.4.0 · Typed results · 6/8 · Effort high · Requires 029

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/04-v0.4.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 030.

## Deliverable

Ensure step views cannot read results added after their lifetime. Separate per-run state from reusable plan metadata and document why stored values must be treated as immutable.

Likely locations for this phase include key.go, result.go, compose.go, examples/typed. Follow the existing layout where it differs. Phase goal — Pass results across named operations using Go generics.

## Required evidence

Hold an old view past the callback, finish the run and test late access under the race detector. No uncommitted value is returned by Run on failure.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/030.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.
