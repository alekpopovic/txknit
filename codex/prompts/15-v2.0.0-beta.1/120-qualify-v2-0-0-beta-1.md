# 120 · Qualify v2.0.0-beta.1

Milestone v2.0.0-beta.1 · Migration and parity · 8/8 · Effort high · Requires 119

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/15-v2.0.0-beta.1.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 120.

## Deliverable

Audit the seven preceding deliverables against the milestone contract. Fix in-scope regressions and repeat checks. Write docs/releases/v2.0.0-beta.1.md with the tested revision or tree description, supported scope, exact commands, results, unresolved risks, upgrade and rollback guidance. Keep as a local candidate.

Likely locations for this phase include cmd/txknit-migrate, docs/migration, examples, adapters, contrib. Follow the existing layout where it differs. Phase goal — Move all supported integrations to v2 and rehearse reversible consumer upgrades.

## Required evidence

Dual consumers, migration tooling and dialect suites agree on all promised invariants. Reproduce one failure path from this phase and run the existing regression suite. Record a hold if a required test cannot run.

Review the seven evidence records and the release checklist. Include the milestone report path in the evidence. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/120.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.
