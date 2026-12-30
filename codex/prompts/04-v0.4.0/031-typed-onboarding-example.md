# 031 · Typed onboarding example

Milestone v0.4.0 · Typed results · 7/8 · Effort medium · Requires 030

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/04-v0.4.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 031.

## Deliverable

Create an external-package example that inserts an account, then uses its typed ID to create a profile. Include a domain validation error and a compile-tested Go documentation example.

Likely locations for this phase include key.go, result.go, compose.go, examples/typed. Follow the existing layout where it differs. Phase goal — Pass results across named operations using Go generics.

## Required evidence

Run against PostgreSQL, verify the FK and check the invalid case persists neither row. The consumer contains no type assertion.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/031.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.
