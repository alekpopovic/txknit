# 056 · Qualify v0.7.0

Milestone v0.7.0 · Transactional outbox · 8/8 · Effort high · Requires 055

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/07-v0.7.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 056.

## Deliverable

Audit the seven preceding deliverables against the milestone contract. Fix in-scope regressions and repeat checks. Write docs/releases/v0.7.0.md with the tested revision or tree description, supported scope, exact commands, results, unresolved risks, upgrade and rollback guidance. Keep as a local candidate.

Likely locations for this phase include outbox, integration/outbox, examples/outbox, docs/outbox.md. Follow the existing layout where it differs. Phase goal — Persist business writes and events together with at-least-once relay semantics.

## Required evidence

A real crash-window test demonstrates redelivery and consumer deduplication. No external publish happens in a transaction step. Reproduce one failure path from this phase and run the existing regression suite. Record a hold if a required test cannot run.

Review the seven evidence records and the release checklist. Include the milestone report path in the evidence. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/056.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.
