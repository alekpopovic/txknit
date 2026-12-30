# 077 · Dependency review

Milestone v1.0.0 · Stable PostgreSQL API · 5/8 · Effort medium · Requires 076

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/10-v1.0.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 077.

## Deliverable

Inventory licenses and dependencies, run reviewed Go vulnerability and static analysis tools, triage reachable findings and minimize transitive dependencies. Ask the owner for a license decision only if unresolved at publication.

Likely locations for this phase include docs/v1, testdata/api, .github/workflows, CHANGELOG.md. Follow the existing layout where it differs. Phase goal — Freeze a documented contract that downstream Go applications can rely on.

## Required evidence

Attach tool versions, redacted summaries and remediation notes. Verify a standalone core consumer does not inherit GORM, pgx or OTel.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/077.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.
