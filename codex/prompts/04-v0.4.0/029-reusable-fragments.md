# 029 · Reusable fragments

Milestone v0.4.0 · Typed results · 5/8 · Effort medium · Requires 028

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/04-v0.4.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 029.

## Deliverable

Compose immutable plan fragments using a deterministic namespace for step names. Define collision rules for keys, declared dependencies and reused fragments.

Likely locations for this phase include key.go, result.go, compose.go, examples/typed. Follow the existing layout where it differs. Phase goal — Pass results across named operations using Go generics.

## Required evidence

Compose billing and shipping plans that both contain a validate step. Duplicate identity conflicts fail preflight and namespaces remain visible in errors.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/029.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.
