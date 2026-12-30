# 070 · Adoption guide

Milestone v0.9.0 · Go integrations · 6/8 · Effort medium · Requires 069

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/09-v0.9.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 070.

## Deliverable

Document moving one existing database/sql service method to a plan with typed errors, pool ownership, context propagation and a reversible feature flag. Avoid duplicate writes during comparison.

Likely locations for this phase include examples/sqlc, examples/gorm, examples/transfer, integration/consumers. Follow the existing layout where it differs. Phase goal — Make adoption straightforward in codebases using sqlc, GORM or handwritten SQL.

## Required evidence

Compile before/after examples and compare success and failure states against equivalent isolated fixtures. Include a revert test.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/070.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.
