# 071 · External consumer matrix

Milestone v0.9.0 · Go integrations · 7/8 · Effort high · Requires 070

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/09-v0.9.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 071.

## Deliverable

Build a module inventory and test core, each adapter and examples outside go.work. Verify dependency direction, minimum Go version and all import paths. Define release ordering for dependent modules.

Likely locations for this phase include examples/sqlc, examples/gorm, examples/transfer, integration/consumers. Follow the existing layout where it differs. Phase goal — Make adoption straightforward in codebases using sqlc, GORM or handwritten SQL.

## Required evidence

A clean temporary module consumes each local candidate with explicit test-only replacements. Report any publishing dependency cycle and remove it.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/071.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.
