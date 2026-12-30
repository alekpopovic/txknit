# TxKnit · 128 ordered prompts

Use one section per execution from repository root.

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


---

# 002 · Local checks

Milestone v0.1.0 · Core model · 2/8 · Effort medium · Requires 001

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/01-v0.1.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 002.

## Deliverable

Add a portable check entry point that lists tracked Go files needing gofmt, runs vet and unit tests, and offers a separate race target. Record how to include new modules as they appear.

Likely locations for this phase include go.mod, doc.go, plan.go, plan_test.go. Follow the existing layout where it differs. Phase goal — Build a plan without opening a database connection.

## Required evidence

Prove a deliberately unformatted scratch fixture fails the formatting check without modifying tracked files.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/002.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 003 · Transaction ports

Milestone v0.1.0 · Core model · 3/8 · Effort high · Requires 002

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/01-v0.1.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 003.

## Deliverable

Define minimal generic Beginner[Q] and Tx[Q] contracts for Begin, Queries, Commit and Rollback with contexts. Keep control methods out of the application-facing query surface. Add compile-time fake conformance.

Likely locations for this phase include go.mod, doc.go, plan.go, plan_test.go. Follow the existing layout where it differs. Phase goal — Build a plan without opening a database connection.

## Required evidence

A fake handle with only Exec-like behavior composes. Neither a PostgreSQL import nor a pool is needed to test core.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/003.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 004 · Immutable plan

Milestone v0.1.0 · Core model · 4/8 · Effort medium · Requires 003

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/01-v0.1.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 004.

## Deliverable

Implement the zero-value Plan[Q] and append-by-copy Then for named operations. Provide a context-aware callback with a read-only result view and internal storage for later typed projections.

Likely locations for this phase include go.mod, doc.go, plan.go, plan_test.go. Follow the existing layout where it differs. Phase goal — Build a plan without opening a database connection.

## Required evidence

Fork the same base into two plans with spare slice capacity. Appending to either branch must leave the other and the base unchanged.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/004.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 005 · Preflight checks

Milestone v0.1.0 · Core model · 5/8 · Effort medium · Requires 004

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/01-v0.1.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 005.

## Deliverable

Validate all names, UTF-8, byte limit, duplicate names, nil operations and empty plans before Begin. Add stable validation codes with step positions and support errors.Is.

Likely locations for this phase include go.mod, doc.go, plan.go, plan_test.go. Follow the existing layout where it differs. Phase goal — Build a plan without opening a database connection.

## Required evidence

Table-test boundaries 0, 1, 64, 65 bytes, duplicate names and empty input. Validation must make zero calls to Beginner.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/005.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 006 · Plan inspection

Milestone v0.1.0 · Core model · 6/8 · Effort medium · Requires 005

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/01-v0.1.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 006.

## Deliverable

Expose Describe as ordered detached metadata without closures, user data, SQL or driver references. Establish a versioned description format for future tooling.

Likely locations for this phase include go.mod, doc.go, plan.go, plan_test.go. Follow the existing layout where it differs. Phase goal — Build a plan without opening a database connection.

## Required evidence

Golden-test deterministic JSON after multiple reads. Mutating returned slices cannot change the source plan.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/006.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 007 · Core fuzz harness

Milestone v0.1.0 · Core model · 7/8 · Effort medium · Requires 006

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/01-v0.1.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 007.

## Deliverable

Generate action sequences that append, branch and inspect plans. Compare against a simple immutable reference model. Seed malformed names and duplicates. Add a short local fuzz recipe.

Likely locations for this phase include go.mod, doc.go, plan.go, plan_test.go. Follow the existing layout where it differs. Phase goal — Build a plan without opening a database connection.

## Required evidence

Run the corpus and a timed fuzz session. Retain minimal regressions, record seed or corpus path, and check race builds.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/007.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 008 · Qualify v0.1.0

Milestone v0.1.0 · Core model · 8/8 · Effort high · Requires 007

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/01-v0.1.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 008.

## Deliverable

Audit the seven preceding deliverables against the milestone contract. Fix in-scope regressions and repeat checks. Write docs/releases/v0.1.0.md with the tested revision or tree description, supported scope, exact commands, results, unresolved risks, upgrade and rollback guidance. Keep as a local candidate.

Likely locations for this phase include go.mod, doc.go, plan.go, plan_test.go. Follow the existing layout where it differs. Phase goal — Build a plan without opening a database connection.

## Required evidence

Plan creation, validation and inspection are deterministic and core imports only the standard library. Reproduce one failure path from this phase and run the existing regression suite. Record a hold if a required test cannot run.

Review the seven evidence records and the release checklist. Include the milestone report path in the evidence. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/008.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 009 · Scripted driver

Milestone v0.2.0 · Execution engine · 1/8 · Effort high · Requires 008

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/02-v0.2.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 009.

## Deliverable

Build a deterministic test-only fake supporting error injection at begin, query, commit and rollback, ordered call capture and independently controlled blocking points.

Likely locations for this phase include run.go, errors.go, internal/testkit, run_test.go. Follow the existing layout where it differs. Phase goal — Make every exit path and transaction outcome explicit.

## Required evidence

Two fake sessions interleave with channels and retain distinct transaction IDs and ordered call histories.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/009.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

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


---

# 011 · Structured failures

Milestone v0.2.0 · Execution engine · 3/8 · Effort high · Requires 010

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/02-v0.2.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 011.

## Deliverable

Introduce an unwrap-compatible execution error with stage, step index/name, attempt, outcome and secondary cleanup error. Preserve the primary cause without reflecting payloads in the default string.

Likely locations for this phase include run.go, errors.go, internal/testkit, run_test.go. Follow the existing layout where it differs. Phase goal — Make every exit path and transaction outcome explicit.

## Required evidence

When step two fails, step three never starts, the prior write rolls back and errors.Is reaches the initial sentinel.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/011.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 012 · Cancellation and cleanup

Milestone v0.2.0 · Execution engine · 4/8 · Effort high · Requires 011

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/02-v0.2.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 012.

## Deliverable

Check cancellation before each operation and just before committing. Use a separately bounded cleanup context after cancellation. Preserve cancellation and rollback failures independently.

Likely locations for this phase include run.go, errors.go, internal/testkit, run_test.go. Follow the existing layout where it differs. Phase goal — Make every exit path and transaction outcome explicit.

## Required evidence

Cancel after step one with a channel barrier. Check no subsequent operation or commit, one cleanup call and no leaked goroutine.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/012.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 013 · Panic policy

Milestone v0.2.0 · Execution engine · 5/8 · Effort high · Requires 012

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/02-v0.2.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 013.

## Deliverable

Install deferred cleanup as soon as Begin succeeds. Re-propagate the original panic after best-effort rollback. Distinguish panic during commit from step panic and protect the original panic from cleanup errors.

Likely locations for this phase include run.go, errors.go, internal/testkit, run_test.go. Follow the existing layout where it differs. Phase goal — Make every exit path and transaction outcome explicit.

## Required evidence

Recover in the test only. Match the same sentinel pointer, verify rollback count and show a panicking observer cannot trigger a second finalization.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/013.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 014 · Ambiguous commit

Milestone v0.2.0 · Execution engine · 6/8 · Effort high · Requires 013

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/02-v0.2.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 014.

## Deliverable

Classify a commit transport failure as unknown unless a driver supplies definitive abort evidence. Never return usable results, invoke another commit, or replay unknown outcomes. Define cleanup ownership after Commit.

Likely locations for this phase include run.go, errors.go, internal/testkit, run_test.go. Follow the existing layout where it differs. Phase goal — Make every exit path and transaction outcome explicit.

## Required evidence

Fake lost acknowledgement after server success and confirmed server rejection. Require different outcomes, no retry and no false rollback claims.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/014.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 015 · Isolation under load

Milestone v0.2.0 · Execution engine · 7/8 · Effort high · Requires 014

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/02-v0.2.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 015.

## Deliverable

Run a shared immutable plan concurrently with independent state stores. Exercise success, cancellation, rollback failure and malformed adapters. Add race and leak regression coverage.

Likely locations for this phase include run.go, errors.go, internal/testkit, run_test.go. Follow the existing layout where it differs. Phase goal — Make every exit path and transaction outcome explicit.

## Required evidence

Run at least 100 coordinated executions under the race detector with unique sentinels and a bounded deadline. No state crosses executions.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/015.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 016 · Qualify v0.2.0

Milestone v0.2.0 · Execution engine · 8/8 · Effort high · Requires 015

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/02-v0.2.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 016.

## Deliverable

Audit the seven preceding deliverables against the milestone contract. Fix in-scope regressions and repeat checks. Write docs/releases/v0.2.0.md with the tested revision or tree description, supported scope, exact commands, results, unresolved risks, upgrade and rollback guidance. Keep as a local candidate.

Likely locations for this phase include run.go, errors.go, internal/testkit, run_test.go. Follow the existing layout where it differs. Phase goal — Make every exit path and transaction outcome explicit.

## Required evidence

Scripted drivers prove at most one commit attempt, bounded cleanup and zero usable results after failure. Reproduce one failure path from this phase and run the existing regression suite. Record a hold if a required test cannot run.

Review the seven evidence records and the release checklist. Include the milestone report path in the evidence. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/016.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 017 · Disposable database

Milestone v0.3.0 · PostgreSQL first · 1/8 · Effort medium · Requires 016

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/03-v0.3.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 017.

## Deliverable

Create an isolated PostgreSQL fixture with pinned image, random host port, readiness check, unique test schema and teardown on failure. Document explicit opt-in and reject non-test DSNs.

Likely locations for this phase include adapters/pgxv5, adapters/stdsql, internal/contract, integration/postgres. Follow the existing layout where it differs. Phase goal — Deliver the first working PostgreSQL path via pgx v5 and database/sql.

## Required evidence

Run two fixtures concurrently, verify schema isolation, then inject setup failure and check cleanup. No credentials appear in output.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/017.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 018 · pgx v5 adapter

Milestone v0.3.0 · PostgreSQL first · 2/8 · Effort medium · Requires 017

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/03-v0.3.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 018.

## Deliverable

Add a separate pgx Go module with explicit dependency on core. Wrap pgxpool BeginTx, expose a limited query interface and propagate tx options. Account for pgx cancellation semantics.

Likely locations for this phase include adapters/pgxv5, adapters/stdsql, internal/contract, integration/postgres. Follow the existing layout where it differs. Phase goal — Deliver the first working PostgreSQL path via pgx v5 and database/sql.

## Required evidence

Assert both steps see the same pg_backend_pid and transaction ID. A constraint failure leaves the pool usable with max connections set to one.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/018.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 019 · Standard SQL adapter

Milestone v0.3.0 · PostgreSQL first · 3/8 · Effort medium · Requires 018

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/03-v0.3.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 019.

## Deliverable

Implement a standard-library adapter wrapping BeginTx, ExecContext and QueryContext. Respect driver-owned automatic rollback on context cancellation. Preserve sql.ErrTxDone as secondary evidence when appropriate.

Likely locations for this phase include adapters/pgxv5, adapters/stdsql, internal/contract, integration/postgres. Follow the existing layout where it differs. Phase goal — Deliver the first working PostgreSQL path via pgx v5 and database/sql.

## Required evidence

Run with the pgx stdlib driver. A canceled transaction releases its connection and a follow-up query completes before a bounded deadline.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/019.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 020 · Common contract suite

Milestone v0.3.0 · PostgreSQL first · 4/8 · Effort high · Requires 019

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/03-v0.3.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 020.

## Deliverable

Factor a reusable driver suite with factory, fixture operations and independent verification connection. Test committed, failed, canceled and unknown outcomes plus affected-row checks.

Likely locations for this phase include adapters/pgxv5, adapters/stdsql, internal/contract, integration/postgres. Follow the existing layout where it differs. Phase goal — Deliver the first working PostgreSQL path via pgx v5 and database/sql.

## Required evidence

Execute both PostgreSQL adapters and report the same persisted counts after a mid-plan uniqueness failure and a success.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/020.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 021 · Isolation levels

Milestone v0.3.0 · PostgreSQL first · 5/8 · Effort high · Requires 020

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/03-v0.3.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 021.

## Deliverable

Map supported read-only and isolation options explicitly and return a capability error on unsupported requests. Document database defaults separately from explicit options.

Likely locations for this phase include adapters/pgxv5, adapters/stdsql, internal/contract, integration/postgres. Follow the existing layout where it differs. Phase goal — Deliver the first working PostgreSQL path via pgx v5 and database/sql.

## Required evidence

Verify effective settings inside the transaction. Exercise a write in a read-only transaction and validate the error classification.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/021.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 022 · Order example

Milestone v0.3.0 · PostgreSQL first · 6/8 · Effort medium · Requires 021

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/03-v0.3.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 022.

## Deliverable

Build a runnable place-order example using guarded stock decrement, order creation and a ledger entry. Use integer quantities, parameterized SQL and affected-row checks.

Likely locations for this phase include adapters/pgxv5, adapters/stdsql, internal/contract, integration/postgres. Follow the existing layout where it differs. Phase goal — Deliver the first working PostgreSQL path via pgx v5 and database/sql.

## Required evidence

Two buyers compete for one item. Exactly one order and one ledger row persist, stock never goes negative and the loser receives a domain error.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/022.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 023 · PostgreSQL CI

Milestone v0.3.0 · PostgreSQL first · 7/8 · Effort medium · Requires 022

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/03-v0.3.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 023.

## Deliverable

Create least-privilege CI jobs for the selected minimum and current Go versions, PostgreSQL integration, vet, race and all Go modules. Pin reviewed action revisions. Never use production credentials.

Likely locations for this phase include adapters/pgxv5, adapters/stdsql, internal/contract, integration/postgres. Follow the existing layout where it differs. Phase goal — Deliver the first working PostgreSQL path via pgx v5 and database/sql.

## Required evidence

Validate workflow syntax and reproduce commands locally. Demonstrate the dedicated integration command fails when the required database is absent instead of skipping.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/023.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 024 · Qualify v0.3.0

Milestone v0.3.0 · PostgreSQL first · 8/8 · Effort high · Requires 023

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/03-v0.3.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 024.

## Deliverable

Audit the seven preceding deliverables against the milestone contract. Fix in-scope regressions and repeat checks. Write docs/releases/v0.3.0.md with the tested revision or tree description, supported scope, exact commands, results, unresolved risks, upgrade and rollback guidance. Keep as a local candidate.

Likely locations for this phase include adapters/pgxv5, adapters/stdsql, internal/contract, integration/postgres. Follow the existing layout where it differs. Phase goal — Deliver the first working PostgreSQL path via pgx v5 and database/sql.

## Required evidence

The same contract suite runs against two real PostgreSQL adapters and shows externally visible atomicity. Reproduce one failure path from this phase and run the existing regression suite. Record a hold if a required test cannot run.

Review the seven evidence records and the release checklist. Include the milestone report path in the evidence. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/024.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 025 · Typed key identity

Milestone v0.4.0 · Typed results · 1/8 · Effort medium · Requires 024

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/04-v0.4.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 025.

## Deliverable

Design comparable Key[T] tokens with private identity and a readable label. Prevent zero-value or reconstructed tokens from impersonating a producer. Avoid zero-size pointer identity pitfalls.

Likely locations for this phase include key.go, result.go, compose.go, examples/typed. Follow the existing layout where it differs. Phase goal — Pass results across named operations using Go generics.

## Required evidence

Create two string keys with equal labels and a third int key. Reads by the wrong token fail even when printed labels match.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/025.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 026 · Generic producer

Milestone v0.4.0 · Typed results · 2/8 · Effort medium · Requires 025

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/04-v0.4.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 026.

## Deliverable

Add package-level Bind[Q,T] to associate a typed callback and key with a plan. Preserve existing plain operations. Register producer identity in preflight metadata.

Likely locations for this phase include key.go, result.go, compose.go, examples/typed. Follow the existing layout where it differs. Phase goal — Pass results across named operations using Go generics.

## Required evidence

Compile a producer returning a struct and one returning a nullable pointer. Reject duplicate producers before Begin and include a compile-fail fixture for mismatched result types.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/026.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 027 · Typed reads

Milestone v0.4.0 · Typed results · 3/8 · Effort medium · Requires 026

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/04-v0.4.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 027.

## Deliverable

Provide Get[T] for previous successful values from a callback view and committed results. Separate missing, zero and typed nil cases. Document ownership of pointer and slice values.

Likely locations for this phase include key.go, result.go, compose.go, examples/typed. Follow the existing layout where it differs. Phase goal — Pass results across named operations using Go generics.

## Required evidence

Read an int zero, a nil pointer and an absent key. After rollback all exported lookups must fail without exposing tentative data.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/027.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 028 · Dependency checks

Milestone v0.4.0 · Typed results · 4/8 · Effort medium · Requires 027

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/04-v0.4.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 028.

## Deliverable

Add explicit dependency declarations and verify each producer is earlier in the sequence. Reject undeclared forward dependencies when statically known. Preserve insertion order.

Likely locations for this phase include key.go, result.go, compose.go, examples/typed. Follow the existing layout where it differs. Phase goal — Pass results across named operations using Go generics.

## Required evidence

Test missing, self, cyclic and future references with clear diagnostics. Dynamic lookups must return a typed missing-key error.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/028.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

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


---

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


---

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


---

# 032 · Qualify v0.4.0

Milestone v0.4.0 · Typed results · 8/8 · Effort high · Requires 031

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/04-v0.4.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 032.

## Deliverable

Audit the seven preceding deliverables against the milestone contract. Fix in-scope regressions and repeat checks. Write docs/releases/v0.4.0.md with the tested revision or tree description, supported scope, exact commands, results, unresolved risks, upgrade and rollback guidance. Keep as a local candidate.

Likely locations for this phase include key.go, result.go, compose.go, examples/typed. Follow the existing layout where it differs. Phase goal — Pass results across named operations using Go generics.

## Required evidence

The examples compile without caller casts and invalid bindings fail before any SQL runs. Reproduce one failure path from this phase and run the existing regression suite. Record a hold if a required test cannot run.

Review the seven evidence records and the release checklist. Include the milestone report path in the evidence. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/032.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 033 · Replay contract

Milestone v0.5.0 · Retry policy · 1/8 · Effort high · Requires 032

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/05-v0.5.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 033.

## Deliverable

Add an opt-in replay-safe declaration and retry options. Default to one total attempt. Reject inconsistent limits, unbounded policies and non-replayable steps when retries are requested.

Likely locations for this phase include retry.go, retry_test.go, adapters/pgxv5, integration/retry. Follow the existing layout where it differs. Phase goal — Replay only an explicitly replayable plan after a confirmed abort.

## Required evidence

Invalid policy fails preflight. A normal plan with a retryable error still executes exactly once by default.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/033.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 034 · Driver classification

Milestone v0.5.0 · Retry policy · 2/8 · Effort high · Requires 033

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/05-v0.5.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 034.

## Deliverable

Use errors.As for SQLSTATE on both PostgreSQL paths. Allowlist serialization failure 40001 and deadlock 40P01 only when abort is confirmed. Keep business, unique and transport errors terminal by default.

Likely locations for this phase include retry.go, retry_test.go, adapters/pgxv5, integration/retry. Follow the existing layout where it differs. Phase goal — Replay only an explicitly replayable plan after a confirmed abort.

## Required evidence

Test wrapped driver errors, misleading error strings, 23505, EOF, canceled context and an unknown commit carrying a retryable-looking cause.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/034.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 035 · Backoff and jitter

Milestone v0.5.0 · Retry policy · 3/8 · Effort high · Requires 034

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/05-v0.5.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 035.

## Deliverable

Implement capped exponential backoff with full jitter, cancellation-aware waiting and injectable clock/randomness. Never allocate duration beyond remaining deadline.

Likely locations for this phase include retry.go, retry_test.go, adapters/pgxv5, integration/retry. Follow the existing layout where it differs. Phase goal — Replay only an explicitly replayable plan after a confirmed abort.

## Required evidence

Use deterministic sources to verify bounds, overflow saturation and immediate cancellation during a wait. No wall-clock sleeps in unit tests.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/035.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 036 · Fresh transaction attempts

Milestone v0.5.0 · Retry policy · 4/8 · Effort high · Requires 035

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/05-v0.5.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 036.

## Deliverable

Wrap the runner in an attempt loop that rebuilds result storage and begins a fresh transaction for every allowed replay. Do not hold a pool connection during backoff.

Likely locations for this phase include retry.go, retry_test.go, adapters/pgxv5, integration/retry. Follow the existing layout where it differs. Phase goal — Replay only an explicitly replayable plan after a confirmed abort.

## Required evidence

Script two aborted runs followed by success. Verify distinct transaction IDs, per-attempt key isolation and final committed output only.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/036.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 037 · Retry exhaustion

Milestone v0.5.0 · Retry policy · 5/8 · Effort high · Requires 036

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/05-v0.5.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 037.

## Deliverable

Expose a bounded attempt summary with final cause and terminal reason. Stop on failed cleanup with uncertain state, budget exhaustion or deadline. Preserve stable stage labels.

Likely locations for this phase include retry.go, retry_test.go, adapters/pgxv5, integration/retry. Follow the existing layout where it differs. Phase goal — Replay only an explicitly replayable plan after a confirmed abort.

## Required evidence

Exhaust exactly three total attempts and assert only two waits. No fourth Begin, stale data or unbounded error chain.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/037.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 038 · Serialization scenario

Milestone v0.5.0 · Retry policy · 6/8 · Effort high · Requires 037

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/05-v0.5.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 038.

## Deliverable

Use two real serializable transactions and a first-attempt barrier to force a serialization conflict. Recompute dependent reads and decisions inside the retryable plan.

Likely locations for this phase include retry.go, retry_test.go, adapters/pgxv5, integration/retry. Follow the existing layout where it differs. Phase goal — Replay only an explicitly replayable plan after a confirmed abort.

## Required evidence

One conflict is observed, both logical operations eventually commit and the final balance equals the serial reference. Record database settings and SQLSTATE.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/038.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 039 · Deadlock and ambiguity

Milestone v0.5.0 · Retry policy · 7/8 · Effort high · Requires 038

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/05-v0.5.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 039.

## Deliverable

Create an isolated two-row lock inversion with bounded timeouts and a separate lost-commit-ack adapter scenario. Require opt-in before replay and document reconciliation by operation ID.

Likely locations for this phase include retry.go, retry_test.go, adapters/pgxv5, integration/retry. Follow the existing layout where it differs. Phase goal — Replay only an explicitly replayable plan after a confirmed abort.

## Required evidence

One deadlock victim can replay after abort. A lost acknowledgement results in one commit attempt even with a large retry budget.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/039.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 040 · Qualify v0.5.0

Milestone v0.5.0 · Retry policy · 8/8 · Effort high · Requires 039

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/05-v0.5.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 040.

## Deliverable

Audit the seven preceding deliverables against the milestone contract. Fix in-scope regressions and repeat checks. Write docs/releases/v0.5.0.md with the tested revision or tree description, supported scope, exact commands, results, unresolved risks, upgrade and rollback guidance. Keep as a local candidate.

Likely locations for this phase include retry.go, retry_test.go, adapters/pgxv5, integration/retry. Follow the existing layout where it differs. Phase goal — Replay only an explicitly replayable plan after a confirmed abort.

## Required evidence

PostgreSQL serialization and deadlock cases are covered. Ambiguous commits and canceled requests never replay. Reproduce one failure path from this phase and run the existing regression suite. Record a hold if a required test cannot run.

Review the seven evidence records and the release checklist. Include the milestone report path in the evidence. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/040.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 041 · Backend capability

Milestone v0.6.0 · Savepoints · 1/8 · Effort high · Requires 040

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/06-v0.6.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 041.

## Deliverable

Define optional savepoint create, rollback-to and release operations. Require capability checks before processing a nested fragment and implement them for PostgreSQL.

Likely locations for this phase include savepoint.go, scope.go, adapters, integration/savepoints. Follow the existing layout where it differs. Phase goal — Support local recovery inside one parent transaction.

## Required evidence

An unsupported adapter rejects the plan before any writes. A plain plan continues to run unchanged.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/041.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 042 · Safe identifiers

Milestone v0.6.0 · Savepoints · 2/8 · Effort medium · Requires 041

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/06-v0.6.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 042.

## Deliverable

Generate bounded internal savepoint identifiers from a counter and depth. Never interpolate public names into SQL. Scope counters per transaction attempt.

Likely locations for this phase include savepoint.go, scope.go, adapters, integration/savepoints. Follow the existing layout where it differs. Phase goal — Support local recovery inside one parent transaction.

## Required evidence

Repeated names and unusual Unicode labels cannot influence generated SQL. Verify uniqueness at maximum supported depth.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/042.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 043 · Strict child scopes

Milestone v0.6.0 · Savepoints · 3/8 · Effort high · Requires 042

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/06-v0.6.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 043.

## Deliverable

Implement nested scopes on the same connection with savepoint creation and release. Default child failure aborts the parent after cleanup.

Likely locations for this phase include savepoint.go, scope.go, adapters, integration/savepoints. Follow the existing layout where it differs. Phase goal — Support local recovery inside one parent transaction.

## Required evidence

A successful child remains invisible to another connection until the outer commit. Outer rollback removes the child writes too.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/043.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 044 · Recoverable children

Milestone v0.6.0 · Savepoints · 4/8 · Effort high · Requires 043

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/06-v0.6.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 044.

## Deliverable

Introduce an explicit recovery predicate for selected domain failures only. Roll back to the savepoint and release it before invoking recovery. All cleanup failures poison the parent.

Likely locations for this phase include savepoint.go, scope.go, adapters, integration/savepoints. Follow the existing layout where it differs. Phase goal — Support local recovery inside one parent transaction.

## Required evidence

A handled optional coupon failure allows the order to commit. Failed rollback-to, cancellation or failed release prevents outer commit.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/044.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 045 · Key checkpoints

Milestone v0.6.0 · Savepoints · 5/8 · Effort high · Requires 044

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/06-v0.6.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 045.

## Deliverable

Journal child key additions and discard them when the scope rolls back. Preserve parent values and define how successful child keys become visible.

Likely locations for this phase include savepoint.go, scope.go, adapters, integration/savepoints. Follow the existing layout where it differs. Phase goal — Support local recovery inside one parent transaction.

## Required evidence

A failed child key cannot be read by a sibling. Verify parent, child and grandchild snapshots through a three-level rollback.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/045.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 046 · Borrowed transactions

Milestone v0.6.0 · Savepoints · 6/8 · Effort high · Requires 045

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/06-v0.6.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 046.

## Deliverable

Provide an explicit RunIn variant with caller-owned finalization, tentative output and no internal replay. Document responsibility for handling failure and commit outcome.

Likely locations for this phase include savepoint.go, scope.go, adapters, integration/savepoints. Follow the existing layout where it differs. Phase goal — Support local recovery inside one parent transaction.

## Required evidence

Assert RunIn never commits or rolls back its owner, even on failure. A caller rollback removes all successful borrowed operations.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/046.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 047 · Nesting stress

Milestone v0.6.0 · Savepoints · 7/8 · Effort medium · Requires 046

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/06-v0.6.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 047.

## Deliverable

Fuzz a bounded tree of child operations against a reference key journal. Exercise nested callbacks, maximum depth and retry boundaries with real PostgreSQL fixtures.

Likely locations for this phase include savepoint.go, scope.go, adapters, integration/savepoints. Follow the existing layout where it differs. Phase goal — Support local recovery inside one parent transaction.

## Required evidence

Depth overflow fails preflight for static plans. Generated valid trees match expected persisted rows and retry resets every savepoint counter.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/047.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 048 · Qualify v0.6.0

Milestone v0.6.0 · Savepoints · 8/8 · Effort high · Requires 047

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/06-v0.6.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 048.

## Deliverable

Audit the seven preceding deliverables against the milestone contract. Fix in-scope regressions and repeat checks. Write docs/releases/v0.6.0.md with the tested revision or tree description, supported scope, exact commands, results, unresolved risks, upgrade and rollback guidance. Keep as a local candidate.

Likely locations for this phase include savepoint.go, scope.go, adapters, integration/savepoints. Follow the existing layout where it differs. Phase goal — Support local recovery inside one parent transaction.

## Required evidence

Nested rollback correctly restores the key store, preserves parent ownership and cannot mask cleanup failures. Reproduce one failure path from this phase and run the existing regression suite. Record a hold if a required test cannot run.

Review the seven evidence records and the release checklist. Include the milestone report path in the evidence. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/048.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 049 · Outbox schema

Milestone v0.7.0 · Transactional outbox · 1/8 · Effort high · Requires 048

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/07-v0.7.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 049.

## Deliverable

Design explicit PostgreSQL up/down SQL for event ID, tenant, topic, payload, created time, available time, attempts, lease owner/token, expiry and delivered time. Add uniqueness and partial indexes.

Likely locations for this phase include outbox, integration/outbox, examples/outbox, docs/outbox.md. Follow the existing layout where it differs. Phase goal — Persist business writes and events together with at-least-once relay semantics.

## Required evidence

Exercise up, rollback on disposable data and reapply. Check pending lookup plan on representative rows and tenant-scoped idempotency.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/049.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 050 · Transactional insert

Milestone v0.7.0 · Transactional outbox · 2/8 · Effort high · Requires 049

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/07-v0.7.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 050.

## Deliverable

Build an append operation that accepts only the current query surface, validates metadata and size, and inserts parameterized JSON with a stable logical event ID.

Likely locations for this phase include outbox, integration/outbox, examples/outbox, docs/outbox.md. Follow the existing layout where it differs. Phase goal — Persist business writes and events together with at-least-once relay semantics.

## Required evidence

A later failure removes both event and order. Reusing an ID with different content produces a domain conflict, not silent loss.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/050.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 051 · Claim protocol

Milestone v0.7.0 · Transactional outbox · 3/8 · Effort high · Requires 050

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/07-v0.7.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 051.

## Deliverable

Claim ready rows in short transactions using FOR UPDATE SKIP LOCKED and an atomic lease update with a unique token. Use database time for expiry and publish only after claim commit.

Likely locations for this phase include outbox, integration/outbox, examples/outbox, docs/outbox.md. Follow the existing layout where it differs. Phase goal — Persist business writes and events together with at-least-once relay semantics.

## Required evidence

Two workers claim disjoint batches. An expired lease is reclaimed and a stale owner cannot acknowledge the row.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/051.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 052 · Relay lifecycle

Milestone v0.7.0 · Transactional outbox · 4/8 · Effort high · Requires 051

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/07-v0.7.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 052.

## Deliverable

Provide a bounded worker example with Publisher interface, cancellation, lease-aware acknowledgments and graceful drain. Keep external I/O outside claim and ack transactions.

Likely locations for this phase include outbox, integration/outbox, examples/outbox, docs/outbox.md. Follow the existing layout where it differs. Phase goal — Persist business writes and events together with at-least-once relay semantics.

## Required evidence

Block the publisher and demonstrate other workers still claim work. Stop mid-batch and recover outstanding leases without losing events.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/052.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 053 · Failure scheduling

Milestone v0.7.0 · Transactional outbox · 5/8 · Effort high · Requires 052

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/07-v0.7.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 053.

## Deliverable

Persist retry attempts with backoff, park exhausted events and supply an explicit audited requeue operation. Separate relay policy from database transaction retry.

Likely locations for this phase include outbox, integration/outbox, examples/outbox, docs/outbox.md. Follow the existing layout where it differs. Phase goal — Persist business writes and events together with at-least-once relay semantics.

## Required evidence

Mix transient and permanent failures in one batch. Good rows progress independently and poison rows leave the ready queue.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/053.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 054 · Consumer inbox

Milestone v0.7.0 · Transactional outbox · 6/8 · Effort high · Requires 053

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/07-v0.7.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 054.

## Deliverable

Provide a transactional deduplication example keyed by subscriber, tenant and event ID. Couple receipt insertion to the consumer state change in a single transaction.

Likely locations for this phase include outbox, integration/outbox, examples/outbox, docs/outbox.md. Follow the existing layout where it differs. Phase goal — Persist business writes and events together with at-least-once relay semantics.

## Required evidence

Deliver the same event twice concurrently. One business change persists. A failed consumer transaction does not suppress the next delivery.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/054.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 055 · Crash-window drill

Milestone v0.7.0 · Transactional outbox · 7/8 · Effort high · Requires 054

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/07-v0.7.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 055.

## Deliverable

Test worker death after publish but before acknowledgement, lease expiry and redelivery. Specify ordering limits, retention windows, lag monitoring and how operators replay safely.

Likely locations for this phase include outbox, integration/outbox, examples/outbox, docs/outbox.md. Follow the existing layout where it differs. Phase goal — Persist business writes and events together with at-least-once relay semantics.

## Required evidence

Use a controlled clock or test-only lease expiry. Capture two deliveries, one consumer side effect and a final acknowledged event without claiming exactly-once delivery.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/055.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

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


---

# 057 · Lifecycle events

Milestone v0.8.0 · Observability · 1/8 · Effort high · Requires 056

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/08-v0.8.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 057.

## Deliverable

Define versioned metadata for plan start/end, attempt, step, recovery and final outcome. Preserve ordering and distinguish failed attempt from failed run.

Likely locations for this phase include observer.go, contrib/otel, examples/observability, benchmarks. Follow the existing layout where it differs. Phase goal — Expose useful, low-cardinality events without leaking business data.

## Required evidence

Golden-test success, savepoint recovery, retry and unknown commit sequences. Every started event has exactly one paired finish.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/057.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 058 · Observer isolation

Milestone v0.8.0 · Observability · 2/8 · Effort high · Requires 057

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/08-v0.8.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 058.

## Deliverable

Guard observer calls against panic and prevent callbacks from obtaining transaction handles or mutating state. Document synchronous overhead and a bounded asynchronous exporter pattern.

Likely locations for this phase include observer.go, contrib/otel, examples/observability, benchmarks. Follow the existing layout where it differs. Phase goal — Expose useful, low-cardinality events without leaking business data.

## Required evidence

A panicking observer at commit-end cannot change success, start another transaction or drop the original failure.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/058.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 059 · Redaction

Milestone v0.8.0 · Observability · 3/8 · Effort medium · Requires 058

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/08-v0.8.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 059.

## Deliverable

Allowlist fields. Omit SQL, arguments, arbitrary error strings, DSNs, results, tenant identifiers and outbox payloads. Define safe name opt-in and default cardinality limits.

Likely locations for this phase include observer.go, contrib/otel, examples/observability, benchmarks. Follow the existing layout where it differs. Phase goal — Expose useful, low-cardinality events without leaking business data.

## Required evidence

Inject unique canaries in every excluded field and scan exported events, logs and traces. The default export contains zero canaries.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/059.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 060 · OpenTelemetry traces

Milestone v0.8.0 · Observability · 4/8 · Effort high · Requires 059

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/08-v0.8.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 060.

## Deliverable

Add an optional module using caller-provided providers and context propagation. Map run, attempt and step spans with explicit statuses. Do not install global providers.

Likely locations for this phase include observer.go, contrib/otel, examples/observability, benchmarks. Follow the existing layout where it differs. Phase goal — Expose useful, low-cardinality events without leaking business data.

## Required evidence

Use an in-memory exporter to verify parentage, closure, cancellation and retry counts. Core dependency graph excludes telemetry SDKs.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/060.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 061 · Metrics

Milestone v0.8.0 · Observability · 5/8 · Effort medium · Requires 060

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/08-v0.8.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 061.

## Deliverable

Add attempts, outcomes, retries and duration instruments. Keep tenant, raw errors, IDs and step labels out of default metric dimensions. Document units and bounded labels.

Likely locations for this phase include observer.go, contrib/otel, examples/observability, benchmarks. Follow the existing layout where it differs. Phase goal — Expose useful, low-cardinality events without leaking business data.

## Required evidence

Run 10000 distinct logical IDs and show constant series count under the same outcomes. Validate histogram units with a fake clock.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/061.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 062 · Structured logging

Milestone v0.8.0 · Observability · 6/8 · Effort high · Requires 061

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/08-v0.8.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 062.

## Deliverable

Build an opt-in slog observer with safe defaults and example correlation using caller-provided trace context. Include unknown-outcome and rollback-failed examples.

Likely locations for this phase include observer.go, contrib/otel, examples/observability, benchmarks. Follow the existing layout where it differs. Phase goal — Expose useful, low-cardinality events without leaking business data.

## Required evidence

Decode captured JSON into typed records and assert the primary stage, attempt count and safe correlation fields. No duplicate terminal log.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/062.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 063 · Performance baseline

Milestone v0.8.0 · Observability · 7/8 · Effort medium · Requires 062

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/08-v0.8.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 063.

## Deliverable

Benchmark direct fake execution versus plans of 1, 10 and 100 steps with telemetry disabled, no-op and recording. Record CPU, toolchain, sample count, allocations and methodology.

Likely locations for this phase include observer.go, contrib/otel, examples/observability, benchmarks. Follow the existing layout where it differs. Phase goal — Expose useful, low-cardinality events without leaking business data.

## Required evidence

Run repeated benchmark samples and preserve raw data plus a reproducible comparison. Separate fake overhead from database latency and set evidence-based regression thresholds.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/063.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 064 · Qualify v0.8.0

Milestone v0.8.0 · Observability · 8/8 · Effort high · Requires 063

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/08-v0.8.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 064.

## Deliverable

Audit the seven preceding deliverables against the milestone contract. Fix in-scope regressions and repeat checks. Write docs/releases/v0.8.0.md with the tested revision or tree description, supported scope, exact commands, results, unresolved risks, upgrade and rollback guidance. Keep as a local candidate.

Likely locations for this phase include observer.go, contrib/otel, examples/observability, benchmarks. Follow the existing layout where it differs. Phase goal — Expose useful, low-cardinality events without leaking business data.

## Required evidence

Instrumentation is optional, bounded and cannot reverse a committed outcome or disclose test secrets. Reproduce one failure path from this phase and run the existing regression suite. Record a hold if a required test cannot run.

Review the seven evidence records and the release checklist. Include the milestone report path in the evidence. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/064.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 065 · sqlc fixture

Milestone v0.9.0 · Go integrations · 1/8 · Effort medium · Requires 064

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/09-v0.9.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 065.

## Deliverable

Pin a reviewed sqlc version in a tools workflow. Supply schema and annotated PostgreSQL queries for two accounts, guarded debit and credit. Isolate generated files from handwritten code.

Likely locations for this phase include examples/sqlc, examples/gorm, examples/transfer, integration/consumers. Follow the existing layout where it differs. Phase goal — Make adoption straightforward in codebases using sqlc, GORM or handwritten SQL.

## Required evidence

Regenerate twice and compare bytes. Build generated code in its own consumer module and document the exact generator version.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/065.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 066 · sqlc integration

Milestone v0.9.0 · Go integrations · 2/8 · Effort high · Requires 065

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/09-v0.9.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 066.

## Deliverable

Bind generated queries to the active transaction via the generated DBTX interface or WithTx inside an adapter. Keep lifecycle controls out of step callbacks.

Likely locations for this phase include examples/sqlc, examples/gorm, examples/transfer, integration/consumers. Follow the existing layout where it differs. Phase goal — Make adoption straightforward in codebases using sqlc, GORM or handwritten SQL.

## Required evidence

Reject a credit after debit and verify both balances from an independent connection. Max pool size one must not deadlock.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/066.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 067 · GORM boundary

Milestone v0.9.0 · Go integrations · 3/8 · Effort medium · Requires 066

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/09-v0.9.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 067.

## Deliverable

Create a separate GORM example adapter using an explicitly owned transaction session and context. Explain default write transactions, nested transaction behavior and callback boundaries.

Likely locations for this phase include examples/sqlc, examples/gorm, examples/transfer, integration/consumers. Follow the existing layout where it differs. Phase goal — Make adoption straightforward in codebases using sqlc, GORM or handwritten SQL.

## Required evidence

Show both steps use the same connection and a failing hook rolls back the prior write. No extra top-level Begin occurs.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/067.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 068 · Transfer recipe

Milestone v0.9.0 · Go integrations · 4/8 · Effort medium · Requires 067

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/09-v0.9.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 068.

## Deliverable

Implement a two-account transfer with ordered locking, positive integer minor units, distinct account IDs, guarded balance updates and a stable request key. Store a receipt with the effects.

Likely locations for this phase include examples/sqlc, examples/gorm, examples/transfer, integration/consumers. Follow the existing layout where it differs. Phase goal — Make adoption straightforward in codebases using sqlc, GORM or handwritten SQL.

## Required evidence

Opposing transfers, insufficient funds and a duplicate request leave total funds conserved. A changed payload on the same key is rejected.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/068.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 069 · Reconciliation recipe

Milestone v0.9.0 · Go integrations · 5/8 · Effort high · Requires 068

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/09-v0.9.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 069.

## Deliverable

Implement read-after-unknown using a fresh primary connection and a unique operation receipt. Explain why a missing row alone is not proof of abort while commit may be in flight.

Likely locations for this phase include examples/sqlc, examples/gorm, examples/transfer, integration/consumers. Follow the existing layout where it differs. Phase goal — Make adoption straightforward in codebases using sqlc, GORM or handwritten SQL.

## Required evidence

Simulate committed-but-ack-lost and pending outcomes. Never repeat a debit solely because the first receipt lookup returned nothing.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/069.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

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


---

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


---

# 072 · Qualify v0.9.0

Milestone v0.9.0 · Go integrations · 8/8 · Effort high · Requires 071

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/09-v0.9.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 072.

## Deliverable

Audit the seven preceding deliverables against the milestone contract. Fix in-scope regressions and repeat checks. Write docs/releases/v0.9.0.md with the tested revision or tree description, supported scope, exact commands, results, unresolved risks, upgrade and rollback guidance. Keep as a local candidate.

Likely locations for this phase include examples/sqlc, examples/gorm, examples/transfer, integration/consumers. Follow the existing layout where it differs. Phase goal — Make adoption straightforward in codebases using sqlc, GORM or handwritten SQL.

## Required evidence

Consumers compile independently and demonstrate rollback without escaping the original transaction. Reproduce one failure path from this phase and run the existing regression suite. Record a hold if a required test cannot run.

Review the seven evidence records and the release checklist. Include the milestone report path in the evidence. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/072.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 073 · Exported surface review

Milestone v1.0.0 · Stable PostgreSQL API · 1/8 · Effort medium · Requires 072

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/10-v1.0.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 073.

## Deliverable

Inventory exported declarations, zero values, error matching and extension points across modules. Remove accidental exports before freeze and classify core versus optional stability levels.

Likely locations for this phase include docs/v1, testdata/api, .github/workflows, CHANGELOG.md. Follow the existing layout where it differs. Phase goal — Freeze a documented contract that downstream Go applications can rely on.

## Required evidence

Capture a machine-readable baseline and a negative compatibility fixture. Explain every intended pre-v1 break with a migration example.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/073.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 074 · Fault matrix

Milestone v1.0.0 · Stable PostgreSQL API · 2/8 · Effort high · Requires 073

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/10-v1.0.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 074.

## Deliverable

Execute every transition in docs/FAILURES.md on scripted drivers and real PostgreSQL where feasible. Add bounded fault injection for a connection loss at commit using a controlled local adapter.

Likely locations for this phase include docs/v1, testdata/api, .github/workflows, CHANGELOG.md. Follow the existing layout where it differs. Phase goal — Freeze a documented contract that downstream Go applications can rely on.

## Required evidence

Record observed state per case with a separate verification connection. Unknown outcomes remain unknown until independently reconciled.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/074.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 075 · Resource soak

Milestone v1.0.0 · Stable PostgreSQL API · 3/8 · Effort high · Requires 074

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/10-v1.0.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 075.

## Deliverable

Exercise small pools, heavy cancellation, slow observers and relay shutdown under a bounded load. Collect pool usage, goroutine profiles and allocations at steady state and after drain.

Likely locations for this phase include docs/v1, testdata/api, .github/workflows, CHANGELOG.md. Follow the existing layout where it differs. Phase goal — Freeze a documented contract that downstream Go applications can rely on.

## Required evidence

Compare to idle baseline with declared tolerances. No borrowed connections remain and any non-draining goroutine has an explanation or fix.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/075.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 076 · Supported toolchains

Milestone v1.0.0 · Stable PostgreSQL API · 4/8 · Effort medium · Requires 075

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/10-v1.0.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 076.

## Deliverable

Test selected Go versions, Linux amd64 and arm64 builds, supported PostgreSQL majors and the minimum dependency graph. Separate native execution from cross-compilation in the report.

Likely locations for this phase include docs/v1, testdata/api, .github/workflows, CHANGELOG.md. Follow the existing layout where it differs. Phase goal — Freeze a documented contract that downstream Go applications can rely on.

## Required evidence

Run a clean build without go.work and verify all examples. Label unavailable native checks blocked and never report cross-compilation as runtime coverage.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/076.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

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


---

# 078 · Public documentation

Milestone v1.0.0 · Stable PostgreSQL API · 6/8 · Effort high · Requires 077

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/10-v1.0.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 078.

## Deliverable

Replace planning copy with verified features only. Add quickstart, API reference, transaction outcomes, retry checklist, support policy and working examples. Keep current GitHub branding and accessible alt text.

Likely locations for this phase include docs/v1, testdata/api, .github/workflows, CHANGELOG.md. Follow the existing layout where it differs. Phase goal — Freeze a documented contract that downstream Go applications can rely on.

## Required evidence

Run every Go snippet as a documentation test or link to a compiled example. Check local links and confirm the license matches the owner's decision.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/078.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 079 · Release rehearsal

Milestone v1.0.0 · Stable PostgreSQL API · 7/8 · Effort high · Requires 078

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/10-v1.0.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 079.

## Deliverable

Produce a v1 candidate changelog, module/tag map, compatibility report, rollback instructions and draft release notes. Verify from an isolated checkout and test a downstream upgrade without publishing.

Likely locations for this phase include docs/v1, testdata/api, .github/workflows, CHANGELOG.md. Follow the existing layout where it differs. Phase goal — Freeze a documented contract that downstream Go applications can rely on.

## Required evidence

Compare pre-release and candidate consumer outcomes and API baselines. No local replacement directive in shippable manifests. Record candidate commit and any unresolved prerequisite.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/079.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 080 · Qualify v1.0.0

Milestone v1.0.0 · Stable PostgreSQL API · 8/8 · Effort high · Requires 079

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/10-v1.0.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 080.

## Deliverable

Audit the seven preceding deliverables against the milestone contract. Fix in-scope regressions and repeat checks. Write docs/releases/v1.0.0.md with the tested revision or tree description, supported scope, exact commands, results, unresolved risks, upgrade and rollback guidance. Keep as a local candidate.

Likely locations for this phase include docs/v1, testdata/api, .github/workflows, CHANGELOG.md. Follow the existing layout where it differs. Phase goal — Freeze a documented contract that downstream Go applications can rely on.

## Required evidence

Public API, examples, integration evidence, licensing decision and recovery instructions are reviewed before a v1 candidate. Reproduce one failure path from this phase and run the existing regression suite. Record a hold if a required test cannot run.

Review the seven evidence records and the release checklist. Include the milestone report path in the evidence. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/080.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 081 · Driver selection

Milestone v1.1.0 · SQLite adapter · 1/8 · Effort high · Requires 080

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/11-v1.1.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 081.

## Deliverable

Record a decision comparing pure-Go and CGO drivers for platform support, maintenance, licenses, error inspection and binary size. Select one and isolate dependencies.

Likely locations for this phase include adapters/sqlite, integration/sqlite, docs/sqlite.md. Follow the existing layout where it differs. Phase goal — Provide a documented SQLite compatibility profile without weakening PostgreSQL defaults.

## Required evidence

Build the minimum supported version and run a file-backed transaction. Record selected version and any architecture restrictions.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/081.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 082 · SQLite lifecycle

Milestone v1.1.0 · SQLite adapter · 2/8 · Effort high · Requires 081

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/11-v1.1.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 082.

## Deliverable

Map the selected driver onto the standard SQL adapter with an explicit capability description. Apply per-connection foreign-key and timeout settings using supported driver configuration.

Likely locations for this phase include adapters/sqlite, integration/sqlite, docs/sqlite.md. Follow the existing layout where it differs. Phase goal — Provide a documented SQLite compatibility profile without weakening PostgreSQL defaults.

## Required evidence

Open multiple connections to the same temp file. All enforce foreign keys and a failed second insert rolls back the first.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/082.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 083 · Lock contention

Milestone v1.1.0 · SQLite adapter · 3/8 · Effort medium · Requires 082

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/11-v1.1.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 083.

## Deliverable

Use two independent connections and controlled writer contention. Classify BUSY and LOCKED separately, keep automatic retry off without confirmed abort and honor bounded timeouts.

Likely locations for this phase include adapters/sqlite, integration/sqlite, docs/sqlite.md. Follow the existing layout where it differs. Phase goal — Provide a documented SQLite compatibility profile without weakening PostgreSQL defaults.

## Required evidence

Hold a writer, time out a competing operation and prove pool recovery. No retry of an uncertain commit or infinite busy loop.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/083.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 084 · SQLite scopes

Milestone v1.1.0 · SQLite adapter · 4/8 · Effort high · Requires 083

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/11-v1.1.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 084.

## Deliverable

Verify savepoint creation, rollback-to, release and nesting under both journal modes where supported. Restrict operations with implicit ownership changes.

Likely locations for this phase include adapters/sqlite, integration/sqlite, docs/sqlite.md. Follow the existing layout where it differs. Phase goal — Provide a documented SQLite compatibility profile without weakening PostgreSQL defaults.

## Required evidence

Persist the recovered parent and verify rejected child rows are absent after reopen. Test depth limits and cancellation.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/084.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 085 · SQLite options

Milestone v1.1.0 · SQLite adapter · 5/8 · Effort high · Requires 084

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/11-v1.1.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 085.

## Deliverable

Document effective isolation and read-only behavior for the chosen driver. Reject unsupported options, PostgreSQL claim strategies and assumptions about multiple in-memory connections.

Likely locations for this phase include adapters/sqlite, integration/sqlite, docs/sqlite.md. Follow the existing layout where it differs. Phase goal — Provide a documented SQLite compatibility profile without weakening PostgreSQL defaults.

## Required evidence

Run negative capability tests with zero business writes and demonstrate the correct shared-file fixture across connections.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/085.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 086 · Embedded example

Milestone v1.1.0 · SQLite adapter · 6/8 · Effort medium · Requires 085

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/11-v1.1.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 086.

## Deliverable

Provide a local inventory CLI with a file-backed database, explicit migrations and named steps for a stock movement. Include Windows-friendly path handling.

Likely locations for this phase include adapters/sqlite, integration/sqlite, docs/sqlite.md. Follow the existing layout where it differs. Phase goal — Provide a documented SQLite compatibility profile without weakening PostgreSQL defaults.

## Required evidence

Run twice on the same temporary path with a repeated request ID. Validate persistent state, rejected overdraw and orderly close.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/086.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 087 · SQLite compatibility

Milestone v1.1.0 · SQLite adapter · 7/8 · Effort high · Requires 086

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/11-v1.1.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 087.

## Deliverable

Add a native CI lane and compare shared contract results with PostgreSQL. Publish an explicit supported/unsupported table and memory database limitations.

Likely locations for this phase include adapters/sqlite, integration/sqlite, docs/sqlite.md. Follow the existing layout where it differs. Phase goal — Provide a documented SQLite compatibility profile without weakening PostgreSQL defaults.

## Required evidence

Execute integration and race tests where supported. Re-run the v1 consumer fixture to demonstrate additive API evolution.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/087.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 088 · Qualify v1.1.0

Milestone v1.1.0 · SQLite adapter · 8/8 · Effort high · Requires 087

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/11-v1.1.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 088.

## Deliverable

Audit the seven preceding deliverables against the milestone contract. Fix in-scope regressions and repeat checks. Write docs/releases/v1.1.0.md with the tested revision or tree description, supported scope, exact commands, results, unresolved risks, upgrade and rollback guidance. Keep as a local candidate.

Likely locations for this phase include adapters/sqlite, integration/sqlite, docs/sqlite.md. Follow the existing layout where it differs. Phase goal — Provide a documented SQLite compatibility profile without weakening PostgreSQL defaults.

## Required evidence

Real file-backed tests prove transaction, lock and savepoint behavior. PostgreSQL-only features fail explicitly. Reproduce one failure path from this phase and run the existing regression suite. Record a hold if a required test cannot run.

Review the seven evidence records and the release checklist. Include the milestone report path in the evidence. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/088.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 089 · InnoDB fixture

Milestone v1.2.0 · MySQL adapter · 1/8 · Effort high · Requires 088

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/12-v1.2.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 089.

## Deliverable

Pin a supported MySQL image and driver. Build an isolated test database with explicit InnoDB tables, strict SQL mode and UTC handling. Reject accidental use of non-test hosts.

Likely locations for this phase include adapters/mysql, integration/mysql, docs/mysql.md. Follow the existing layout where it differs. Phase goal — Add a carefully bounded MySQL InnoDB profile.

## Required evidence

Run two concurrent fixtures, query effective engine and modes, and verify teardown after failed setup.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/089.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 090 · MySQL transaction wrapper

Milestone v1.2.0 · MySQL adapter · 2/8 · Effort high · Requires 089

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/12-v1.2.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 090.

## Deliverable

Implement BeginTx options through database/sql and MySQL capability declarations. Keep multi-statements off by default and restrict documented atomicity to transactional DML.

Likely locations for this phase include adapters/mysql, integration/mysql, docs/mysql.md. Follow the existing layout where it differs. Phase goal — Add a carefully bounded MySQL InnoDB profile.

## Required evidence

Shared suite verifies atomic updates and cancellation. An unsupported option fails before application SQL.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/090.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 091 · Deadlock mapping

Milestone v1.2.0 · MySQL adapter · 3/8 · Effort high · Requires 090

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/12-v1.2.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 091.

## Deliverable

Classify driver code 1213 separately from 1205 and duplicate key 1062. Treat a lock wait timeout as potentially statement-only until a full abort is established.

Likely locations for this phase include adapters/mysql, integration/mysql, docs/mysql.md. Follow the existing layout where it differs. Phase goal — Add a carefully bounded MySQL InnoDB profile.

## Required evidence

Force contention on disposable rows. No statement-level retry occurs and no partial write escapes after a timeout.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/091.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 092 · MySQL savepoints

Milestone v1.2.0 · MySQL adapter · 4/8 · Effort high · Requires 091

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/12-v1.2.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 092.

## Deliverable

Run the common nested scope suite with server-safe generated identifiers. Map missing savepoints and release errors to terminal failure.

Likely locations for this phase include adapters/mysql, integration/mysql, docs/mysql.md. Follow the existing layout where it differs. Phase goal — Add a carefully bounded MySQL InnoDB profile.

## Required evidence

Rollback a nested optional change and retain an earlier parent change. Force missing savepoint handling and verify no false success.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/092.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 093 · Implicit commit boundary

Milestone v1.2.0 · MySQL adapter · 5/8 · Effort high · Requires 092

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/12-v1.2.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 093.

## Deliverable

Document DDL and transaction-control statements that can defeat atomicity. Keep schema migrations outside the step API. Provide a deliberately isolated educational fixture explaining the limitation.

Likely locations for this phase include adapters/mysql, integration/mysql, docs/mysql.md. Follow the existing layout where it differs. Phase goal — Add a carefully bounded MySQL InnoDB profile.

## Required evidence

Verify the fixture uses a disposable schema. Documentation states the library cannot guarantee arbitrary user-supplied SQL is safe.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/093.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 094 · MySQL order sample

Milestone v1.2.0 · MySQL adapter · 6/8 · Effort medium · Requires 093

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/12-v1.2.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 094.

## Deliverable

Adapt the order example for MySQL with explicit affected-row checks, uniqueness handling, UTC dates and deterministic lock ordering.

Likely locations for this phase include adapters/mysql, integration/mysql, docs/mysql.md. Follow the existing layout where it differs. Phase goal — Add a carefully bounded MySQL InnoDB profile.

## Required evidence

Run concurrent duplicate orders plus an out-of-stock case. Confirm no oversell or double decrement on a separate connection.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/094.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 095 · Cross-driver matrix

Milestone v1.2.0 · MySQL adapter · 7/8 · Effort high · Requires 094

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/12-v1.2.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 095.

## Deliverable

Run all advertised contract cases on PostgreSQL, MySQL and SQLite. Document dialect differences, unsupported outbox storage and tested platform versions.

Likely locations for this phase include adapters/mysql, integration/mysql, docs/mysql.md. Follow the existing layout where it differs. Phase goal — Add a carefully bounded MySQL InnoDB profile.

## Required evidence

A missing database fails its selected CI lane. Capability gaps are asserted with explicit errors and cannot silently degrade.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/095.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 096 · Qualify v1.2.0

Milestone v1.2.0 · MySQL adapter · 8/8 · Effort high · Requires 095

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/12-v1.2.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 096.

## Deliverable

Audit the seven preceding deliverables against the milestone contract. Fix in-scope regressions and repeat checks. Write docs/releases/v1.2.0.md with the tested revision or tree description, supported scope, exact commands, results, unresolved risks, upgrade and rollback guidance. Keep as a local candidate.

Likely locations for this phase include adapters/mysql, integration/mysql, docs/mysql.md. Follow the existing layout where it differs. Phase goal — Add a carefully bounded MySQL InnoDB profile.

## Required evidence

InnoDB rollback, savepoints, timeout semantics and error codes are validated on an actual server. Reproduce one failure path from this phase and run the existing regression suite. Record a hold if a required test cannot run.

Review the seven evidence records and the release checklist. Include the milestone report path in the evidence. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/096.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 097 · Plan interchange

Milestone v1.3.0 · Plan inspection tools · 1/8 · Effort medium · Requires 096

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/13-v1.3.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 097.

## Deliverable

Extend the detached v1 description with stable identifiers, dependencies, scope boundaries and replay declarations. Define a documented format version independent of module versions.

Likely locations for this phase include cmd/txknit, inspect, docs/inspection.md, testdata/plans. Follow the existing layout where it differs. Phase goal — Generate readable execution plans, compare revisions and diagnose unsafe changes offline.

## Required evidence

Round-trip current and older fixtures. Preserve order, reject unsupported major formats and exclude payloads, Go types with private fields and SQL.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/097.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 098 · Offline validation

Milestone v1.3.0 · Plan inspection tools · 2/8 · Effort medium · Requires 097

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/13-v1.3.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 098.

## Deliverable

Implement an inspect CLI reading a local JSON file or stdin with size and depth limits, stable exit codes and line-oriented diagnostics. Never import arbitrary plan code.

Likely locations for this phase include cmd/txknit, inspect, docs/inspection.md, testdata/plans. Follow the existing layout where it differs. Phase goal — Generate readable execution plans, compare revisions and diagnose unsafe changes offline.

## Required evidence

Feed malformed, oversized and unknown-version fixtures. Assert no database, network or dynamic code loading is required.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/098.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 099 · Mermaid renderer

Milestone v1.3.0 · Plan inspection tools · 3/8 · Effort high · Requires 098

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/13-v1.3.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 099.

## Deliverable

Generate flowcharts for transaction order, nested recovery paths and retry boundaries. Use opaque node IDs and escape all user-controlled labels. Provide plain text fallback.

Likely locations for this phase include cmd/txknit, inspect, docs/inspection.md, testdata/plans. Follow the existing layout where it differs. Phase goal — Generate readable execution plans, compare revisions and diagnose unsafe changes offline.

## Required evidence

Golden-test punctuation, quotes and Unicode. Verify labels cannot append nodes, links or renderer directives.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/099.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 100 · Graphviz renderer

Milestone v1.3.0 · Plan inspection tools · 4/8 · Effort high · Requires 099

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/13-v1.3.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 100.

## Deliverable

Add DOT output with deterministic subgraphs per scope and a visible distinction between business steps and lifecycle boundaries. Keep rendering external and optional.

Likely locations for this phase include cmd/txknit, inspect, docs/inspection.md, testdata/plans. Follow the existing layout where it differs. Phase goal — Generate readable execution plans, compare revisions and diagnose unsafe changes offline.

## Required evidence

Snapshot DOT and parse with Graphviz in the tool test lane. Verify a CLI with no Graphviz installed can still emit source.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/100.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 101 · Semantic diff

Milestone v1.3.0 · Plan inspection tools · 5/8 · Effort medium · Requires 100

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/13-v1.3.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 101.

## Deliverable

Compare two plan descriptions for ordering, added/removed dependencies, changed replay declarations and recovery policy. Define diagnostics and strict mode exit codes.

Likely locations for this phase include cmd/txknit, inspect, docs/inspection.md, testdata/plans. Follow the existing layout where it differs. Phase goal — Generate readable execution plans, compare revisions and diagnose unsafe changes offline.

## Required evidence

A cosmetic label change and a retry policy change produce different severity. Swapping dependent steps is surfaced in CI.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/101.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 102 · Documentation workflow

Milestone v1.3.0 · Plan inspection tools · 6/8 · Effort medium · Requires 101

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/13-v1.3.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 102.

## Deliverable

Supply a sample CI recipe that regenerates checked-in plan diagrams using a small trusted example. Avoid executing untrusted pull-request code with elevated permissions.

Likely locations for this phase include cmd/txknit, inspect, docs/inspection.md, testdata/plans. Follow the existing layout where it differs. Phase goal — Generate readable execution plans, compare revisions and diagnose unsafe changes offline.

## Required evidence

Change a dependency in the example. Drift check fails and deterministic regeneration fixes it with no unrelated churn.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/102.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 103 · Tool distribution

Milestone v1.3.0 · Plan inspection tools · 7/8 · Effort medium · Requires 102

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/13-v1.3.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 103.

## Deliverable

Rehearse local CLI builds for Linux, macOS and Windows on supported architectures. Provide version metadata and installation examples independent of the core module.

Likely locations for this phase include cmd/txknit, inspect, docs/inspection.md, testdata/plans. Follow the existing layout where it differs. Phase goal — Generate readable execution plans, compare revisions and diagnose unsafe changes offline.

## Required evidence

Smoke-test native CLI on a clean fixture, inspect cross-build metadata and document exactly which targets ran natively.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/103.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 104 · Qualify v1.3.0

Milestone v1.3.0 · Plan inspection tools · 8/8 · Effort high · Requires 103

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/13-v1.3.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 104.

## Deliverable

Audit the seven preceding deliverables against the milestone contract. Fix in-scope regressions and repeat checks. Write docs/releases/v1.3.0.md with the tested revision or tree description, supported scope, exact commands, results, unresolved risks, upgrade and rollback guidance. Keep as a local candidate.

Likely locations for this phase include cmd/txknit, inspect, docs/inspection.md, testdata/plans. Follow the existing layout where it differs. Phase goal — Generate readable execution plans, compare revisions and diagnose unsafe changes offline.

## Required evidence

The tool needs no DSN and never invokes user callbacks. Output is stable and safe to check into Git. Reproduce one failure path from this phase and run the existing regression suite. Record a hold if a required test cannot run.

Review the seven evidence records and the release checklist. Include the milestone report path in the evidence. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/104.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 105 · Breaking-change record

Milestone v2.0.0-alpha.1 · Scoped v2 API · 1/8 · Effort high · Requires 104

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/14-v2.0.0-alpha.1.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 105.

## Deliverable

Write a decision record with concrete v1 failure examples for escaping views, borrowed ownership and runtime capability checks. Specify how distinct owned and borrowed result types improve diagnostics.

Likely locations for this phase include v2 development line, docs/v2, migration, testdata/v1. Follow the existing layout where it differs. Phase goal — Make step lifetime and transaction ownership visible in the type system.

## Required evidence

Show at least two compile-negative misuse cases. Record cost, alternatives, migration strategy and why a major path is justified.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/105.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 106 · Module transition

Milestone v2.0.0-alpha.1 · Scoped v2 API · 2/8 · Effort medium · Requires 105

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/14-v2.0.0-alpha.1.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 106.

## Deliverable

On an isolated v2 development line update the root module path to /v2 and define versioned paths for independently versioned adapters. Preserve the v1 reference and its maintenance instructions.

Likely locations for this phase include v2 development line, docs/v2, migration, testdata/v1. Follow the existing layout where it differs. Phase goal — Make step lifetime and transaction ownership visible in the type system.

## Required evidence

Compile two temporary consumers side by side with version-correct imports. Check no accidental v1 types cross a v2 boundary and list tag prefixes for each module.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/106.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 107 · Scoped operation API

Milestone v2.0.0-alpha.1 · Scoped v2 API · 3/8 · Effort high · Requires 106

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/14-v2.0.0-alpha.1.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 107.

## Deliverable

Replace unscoped callback state with Scope[Q] exposing Queries, Context and prior-result access while active. Keep standalone generic functions for typed binding and lookup.

Likely locations for this phase include v2 development line, docs/v2, migration, testdata/v1. Follow the existing layout where it differs. Phase goal — Make step lifetime and transaction ownership visible in the type system.

## Required evidence

A retained scope fails closed after its callback. Document the limits of preventing a captured raw driver handle in Go. Compile a minimal typed example.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/107.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 108 · Ownership types

Milestone v2.0.0-alpha.1 · Scoped v2 API · 4/8 · Effort high · Requires 107

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/14-v2.0.0-alpha.1.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 108.

## Deliverable

Split committed results from borrowed pending values. Make APIs accepting committed results impossible to call with pending results without explicit caller-owned reconciliation.

Likely locations for this phase include v2 development line, docs/v2, migration, testdata/v1. Follow the existing layout where it differs. Phase goal — Make step lifetime and transaction ownership visible in the type system.

## Required evidence

Compile-negative fixtures reject pending-as-committed. Caller rollback leaves no committed output. Owned success stays ergonomic.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/108.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 109 · Capability negotiation

Milestone v2.0.0-alpha.1 · Scoped v2 API · 5/8 · Effort high · Requires 108

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/14-v2.0.0-alpha.1.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 109.

## Deliverable

Add explicit requirements for savepoints, isolation, borrowed execution and outbox dialect. Resolve static requirements against adapter capabilities before Begin.

Likely locations for this phase include v2 development line, docs/v2, migration, testdata/v1. Follow the existing layout where it differs. Phase goal — Make step lifetime and transaction ownership visible in the type system.

## Required evidence

A PostgreSQL-only plan on SQLite reports all missing capabilities in deterministic order with zero operations executed.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/109.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 110 · Typed fragments

Milestone v2.0.0-alpha.1 · Scoped v2 API · 6/8 · Effort medium · Requires 109

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/14-v2.0.0-alpha.1.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 110.

## Deliverable

Add explicit exported key sets and local-only child results to fragments. Validate imports and exports before execution. Preserve serial operation order and prevent ambiguous aliasing.

Likely locations for this phase include v2 development line, docs/v2, migration, testdata/v1. Follow the existing layout where it differs. Phase goal — Make step lifetime and transaction ownership visible in the type system.

## Required evidence

Private keys cannot be read by siblings, declared exports survive a successful scope and rollback invalidates all tentative exports.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/110.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 111 · v2 alpha parity

Milestone v2.0.0-alpha.1 · Scoped v2 API · 7/8 · Effort medium · Requires 110

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/14-v2.0.0-alpha.1.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 111.

## Deliverable

Port the fake suite and PostgreSQL adapters first. Document remaining dialects and extension status in an alpha matrix. Re-run unknown outcome and replay safety tests.

Likely locations for this phase include v2 development line, docs/v2, migration, testdata/v1. Follow the existing layout where it differs. Phase goal — Make step lifetime and transaction ownership visible in the type system.

## Required evidence

Compare v1 and v2 persisted states across identical fixtures. Differences must trace to an approved decision. No automatic publishing of alpha tags.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/111.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 112 · Qualify v2.0.0-alpha.1

Milestone v2.0.0-alpha.1 · Scoped v2 API · 8/8 · Effort high · Requires 111

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/14-v2.0.0-alpha.1.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 112.

## Deliverable

Audit the seven preceding deliverables against the milestone contract. Fix in-scope regressions and repeat checks. Write docs/releases/v2.0.0-alpha.1.md with the tested revision or tree description, supported scope, exact commands, results, unresolved risks, upgrade and rollback guidance. Keep as a local candidate.

Likely locations for this phase include v2 development line, docs/v2, migration, testdata/v1. Follow the existing layout where it differs. Phase goal — Make step lifetime and transaction ownership visible in the type system.

## Required evidence

v1 users retain a supported path while an isolated /v2 consumer compiles and demonstrates narrower capabilities. Reproduce one failure path from this phase and run the existing regression suite. Record a hold if a required test cannot run.

Review the seven evidence records and the release checklist. Include the milestone report path in the evidence. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/112.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 113 · Migration inventory

Milestone v2.0.0-beta.1 · Migration and parity · 1/8 · Effort high · Requires 112

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/15-v2.0.0-beta.1.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 113.

## Deliverable

Build a read-only Go AST scanner for v1 imports, aliases, callback forms, borrowed execution and key access. Classify mechanical versus manual migrations.

Likely locations for this phase include cmd/txknit-migrate, docs/migration, examples, adapters, contrib. Follow the existing layout where it differs. Phase goal — Move all supported integrations to v2 and rehearse reversible consumer upgrades.

## Required evidence

Golden-test comments, alias imports, generics, shadowed identifiers and unsupported patterns. No files change during analysis.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/113.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 114 · Migration rewrite

Milestone v2.0.0-beta.1 · Migration and parity · 2/8 · Effort high · Requires 113

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/15-v2.0.0-beta.1.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 114.

## Deliverable

Implement explicit opt-in edits for safe import and signature rewrites only. Default to a diff, skip generated files and refuse ambiguous changes. Offer reviewable rollback instructions.

Likely locations for this phase include cmd/txknit-migrate, docs/migration, examples, adapters, contrib. Follow the existing layout where it differs. Phase goal — Move all supported integrations to v2 and rehearse reversible consumer upgrades.

## Required evidence

Apply twice to a scratch consumer with a clean Git index. Second run is empty, tests pass and a manual-review case remains untouched.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/114.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 115 · Dialect parity

Milestone v2.0.0-beta.1 · Migration and parity · 3/8 · Effort medium · Requires 114

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/15-v2.0.0-beta.1.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 115.

## Deliverable

Port SQLite, MySQL and standard SQL adapters to the versioned capability and ownership interfaces. Preserve separate module boundaries.

Likely locations for this phase include cmd/txknit-migrate, docs/migration, examples, adapters, contrib. Follow the existing layout where it differs. Phase goal — Move all supported integrations to v2 and rehearse reversible consumer upgrades.

## Required evidence

Run the full three-engine matrix against v2 and compare with v1. No unsupported option silently drops and every advertised adapter compiles standalone.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/115.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 116 · Integration parity

Milestone v2.0.0-beta.1 · Migration and parity · 4/8 · Effort medium · Requires 115

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/15-v2.0.0-beta.1.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 116.

## Deliverable

Port sqlc, GORM, telemetry and logging examples. Keep optional dependencies isolated and define an event-schema compatibility story.

Likely locations for this phase include cmd/txknit-migrate, docs/migration, examples, adapters, contrib. Follow the existing layout where it differs. Phase goal — Move all supported integrations to v2 and rehearse reversible consumer upgrades.

## Required evidence

Compile independent consumer modules, run rollback fixtures and compare safe telemetry fields across major versions.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/116.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 117 · Outbox compatibility

Milestone v2.0.0-beta.1 · Migration and parity · 5/8 · Effort high · Requires 116

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/15-v2.0.0-beta.1.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 117.

## Deliverable

Demonstrate v1 and v2 workers sharing one PostgreSQL outbox during a rolling upgrade. Use expand/contract schema changes and forbid destructive changes during coexistence.

Likely locations for this phase include cmd/txknit-migrate, docs/migration, examples, adapters, contrib. Follow the existing layout where it differs. Phase goal — Move all supported integrations to v2 and rehearse reversible consumer upgrades.

## Required evidence

Race two worker versions, force lease expiry, verify stale acknowledgements fail, roll back the v2 worker and drain with v1.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/117.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 118 · Upgrade rehearsal

Milestone v2.0.0-beta.1 · Migration and parity · 6/8 · Effort medium · Requires 117

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/15-v2.0.0-beta.1.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 118.

## Deliverable

Migrate the order and transfer examples with the new tool and manual fixes. Record all edits, rollout checks, downtime assumptions and a reversible rollback plan.

Likely locations for this phase include cmd/txknit-migrate, docs/migration, examples, adapters, contrib. Follow the existing layout where it differs. Phase goal — Move all supported integrations to v2 and rehearse reversible consumer upgrades.

## Required evidence

Run equivalent workloads in isolated datasets and compare receipts, balances and counts. Roll back the consumer without losing pending events.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/118.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 119 · Beta qualification

Milestone v2.0.0-beta.1 · Migration and parity · 7/8 · Effort medium · Requires 118

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/15-v2.0.0-beta.1.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 119.

## Deliverable

Collect downstream feedback as a template if external users are unavailable. Compare benchmark distributions, the API snapshot and open blockers against v1 and alpha.

Likely locations for this phase include cmd/txknit-migrate, docs/migration, examples, adapters, contrib. Follow the existing layout where it differs. Phase goal — Move all supported integrations to v2 and rehearse reversible consumer upgrades.

## Required evidence

Run all required beta checks, explicitly label untested platforms and create a final compatibility exception list with owners. Never invent external feedback.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/119.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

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


---

# 121 · API freeze

Milestone v2.0.0 · Release qualification · 1/8 · Effort high · Requires 120

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/16-v2.0.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 121.

## Deliverable

Review all exported v2 declarations, package comments, zero values and extension contracts. Resolve deprecated alpha names. Save per-module baselines and verify the examples against the final names.

Likely locations for this phase include docs/releases, CHANGELOG.md, .github, release, testdata/api. Follow the existing layout where it differs. Phase goal — Prepare a reproducible v2 release candidate with verifiable upgrade and rollback evidence.

## Required evidence

Run API diff from beta, justify every change and ensure known invalid ownership examples fail to compile for the intended reason.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/121.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 122 · Failure campaign

Milestone v2.0.0 · Release qualification · 2/8 · Effort high · Requires 121

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/16-v2.0.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 122.

## Deliverable

Execute the complete failure matrix with randomized cancellation, conflict replay, nested recovery and delayed outbox delivery. Capture minimal reproductions for any divergence.

Likely locations for this phase include docs/releases, CHANGELOG.md, .github, release, testdata/api. Follow the existing layout where it differs. Phase goal — Prepare a reproducible v2 release candidate with verifiable upgrade and rollback evidence.

## Required evidence

Repeat seeded suites under race detection and real databases. Verify no leaked key, duplicate commit or replay after uncertainty across all supported lanes.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/122.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 123 · Scale and latency

Milestone v2.0.0 · Release qualification · 3/8 · Effort medium · Requires 122

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/16-v2.0.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 123.

## Deliverable

Repeat fixed-host v1 and v2 benchmarks with direct-SQL controls, varied pool sizes and plan lengths. Compare allocations, throughput, tail latency and cancellation recovery.

Likely locations for this phase include docs/releases, CHANGELOG.md, .github, release, testdata/api. Follow the existing layout where it differs. Phase goal — Prepare a reproducible v2 release candidate with verifiable upgrade and rollback evidence.

## Required evidence

Report raw samples, environment and confidence limits. Investigate regressions against the recorded v1 thresholds without inferring production capacity from synthetic runs.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/123.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 124 · Supply chain review

Milestone v2.0.0 · Release qualification · 4/8 · Effort medium · Requires 123

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/16-v2.0.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 124.

## Deliverable

Verify clean module graphs, dependency licenses, action pins and reproducible artifact manifests. Inspect release archives for test credentials, local state and unneeded files.

Likely locations for this phase include docs/releases, CHANGELOG.md, .github, release, testdata/api. Follow the existing layout where it differs. Phase goal — Prepare a reproducible v2 release candidate with verifiable upgrade and rollback evidence.

## Required evidence

Build twice in clean directories with equivalent inputs and compare outputs. Explain any differences and record reviewed tool versions and dependency reports.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/124.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 125 · Final documentation

Milestone v2.0.0 · Release qualification · 5/8 · Effort high · Requires 124

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/16-v2.0.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 125.

## Deliverable

Finish the v2 quickstart, per-driver matrix, error decision tree, upgrade guide, verified diagram, operator runbook and GitHub release card. Update claims only after evidence.

Likely locations for this phase include docs/releases, CHANGELOG.md, .github, release, testdata/api. Follow the existing layout where it differs. Phase goal — Prepare a reproducible v2 release candidate with verifiable upgrade and rollback evidence.

## Required evidence

Compile every supported example, check links and render the README in light and dark. A fresh user can distinguish stable v1 from the v2 candidate.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/125.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 126 · Release rehearsal

Milestone v2.0.0 · Release qualification · 6/8 · Effort high · Requires 125

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/16-v2.0.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 126.

## Deliverable

Draft a dependency-ordered publishing checklist for root module, submodules, docs and CLI. Include correct semantic import paths, immutable tags, downstream fetch checks and a forward-fix plan.

Likely locations for this phase include docs/releases, CHANGELOG.md, .github, release, testdata/api. Follow the existing layout where it differs. Phase goal — Prepare a reproducible v2 release candidate with verifiable upgrade and rollback evidence.

## Required evidence

Resolve a candidate in an isolated local module proxy. Simulate a failed adapter release, pause dependents and rehearse recovery without moving a tag.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/126.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 127 · Maintenance handoff

Milestone v2.0.0 · Release qualification · 7/8 · Effort medium · Requires 126

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/16-v2.0.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 127.

## Deliverable

Write support and deprecation policy proposals, triage labels, compatibility rules and a post-release checklist for v1 and v2. Explicitly separate prepared artifacts from owner-approved publication.

Likely locations for this phase include docs/releases, CHANGELOG.md, .github, release, testdata/api. Follow the existing layout where it differs. Phase goal — Prepare a reproducible v2 release candidate with verifiable upgrade and rollback evidence.

## Required evidence

Review every outstanding risk, include a rollback decision table and verify no release, push or external announcement occurred during the rehearsal.

Add or update a focused regression test, executable example or repeatable documentation check that would catch a broken implementation. Run it and the affected module checks in docs/VERIFY.md. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/127.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.


---

# 128 · Qualify v2.0.0

Milestone v2.0.0 · Release qualification · 8/8 · Effort high · Requires 127

Read AGENTS.md, docs/CONTRACT.md, docs/FAILURES.md and codex/phases/16-v2.0.0.md. Check actual code, applicable local instructions, open issues in the previous evidence and git status. Preserve unrelated edits. Work only on 128.

## Deliverable

Audit the seven preceding deliverables against the milestone contract. Fix in-scope regressions and repeat checks. Write docs/releases/v2.0.0.md with the tested revision or tree description, supported scope, exact commands, results, unresolved risks, upgrade and rollback guidance. Keep as a local candidate.

Likely locations for this phase include docs/releases, CHANGELOG.md, .github, release, testdata/api. Follow the existing layout where it differs. Phase goal — Prepare a reproducible v2 release candidate with verifiable upgrade and rollback evidence.

## Required evidence

Every supported lane has evidence, migration is rehearsed and release materials are ready for owner review. Reproduce one failure path from this phase and run the existing regression suite. Record a hold if a required test cannot run.

Review the seven evidence records and the release checklist. Include the milestone report path in the evidence. Do not replace required live checks with fakes. If an external requirement is missing, record the exact blocker and what already passed.

## Finish

Write codex/evidence/128.json using the schema in AGENTS.md. Do not change another record, run the tracker recursively, commit, push, tag or publish. Summarize changes, checks and remaining risk in the final message. A successful process exit alone does not complete a task.
