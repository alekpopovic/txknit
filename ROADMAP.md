# TxKnit roadmap

Each milestone is a candidate. Its final prompt records evidence and prepares a decision. Publishing always remains a separate action.

| Version | Focus | Prompts | Exit condition |
|---|---|---|---|
| [v0.1.0](codex/phases/01-v0.1.0.md) | Core model | 001–008 | Plan creation, validation and inspection are deterministic and core imports only the standard library. |
| [v0.2.0](codex/phases/02-v0.2.0.md) | Execution engine | 009–016 | Scripted drivers prove at most one commit attempt, bounded cleanup and zero usable results after failure. |
| [v0.3.0](codex/phases/03-v0.3.0.md) | PostgreSQL first | 017–024 | The same contract suite runs against two real PostgreSQL adapters and shows externally visible atomicity. |
| [v0.4.0](codex/phases/04-v0.4.0.md) | Typed results | 025–032 | The examples compile without caller casts and invalid bindings fail before any SQL runs. |
| [v0.5.0](codex/phases/05-v0.5.0.md) | Retry policy | 033–040 | PostgreSQL serialization and deadlock cases are covered. Ambiguous commits and canceled requests never replay. |
| [v0.6.0](codex/phases/06-v0.6.0.md) | Savepoints | 041–048 | Nested rollback correctly restores the key store, preserves parent ownership and cannot mask cleanup failures. |
| [v0.7.0](codex/phases/07-v0.7.0.md) | Transactional outbox | 049–056 | A real crash-window test demonstrates redelivery and consumer deduplication. No external publish happens in a transaction step. |
| [v0.8.0](codex/phases/08-v0.8.0.md) | Observability | 057–064 | Instrumentation is optional, bounded and cannot reverse a committed outcome or disclose test secrets. |
| [v0.9.0](codex/phases/09-v0.9.0.md) | Go integrations | 065–072 | Consumers compile independently and demonstrate rollback without escaping the original transaction. |
| [v1.0.0](codex/phases/10-v1.0.0.md) | Stable PostgreSQL API | 073–080 | Public API, examples, integration evidence, licensing decision and recovery instructions are reviewed before a v1 candidate. |
| [v1.1.0](codex/phases/11-v1.1.0.md) | SQLite adapter | 081–088 | Real file-backed tests prove transaction, lock and savepoint behavior. PostgreSQL-only features fail explicitly. |
| [v1.2.0](codex/phases/12-v1.2.0.md) | MySQL adapter | 089–096 | InnoDB rollback, savepoints, timeout semantics and error codes are validated on an actual server. |
| [v1.3.0](codex/phases/13-v1.3.0.md) | Plan inspection tools | 097–104 | The tool needs no DSN and never invokes user callbacks. Output is stable and safe to check into Git. |
| [v2.0.0-alpha.1](codex/phases/14-v2.0.0-alpha.1.md) | Scoped v2 API | 105–112 | v1 users retain a supported path while an isolated /v2 consumer compiles and demonstrates narrower capabilities. |
| [v2.0.0-beta.1](codex/phases/15-v2.0.0-beta.1.md) | Migration and parity | 113–120 | Dual consumers, migration tooling and dialect suites agree on all promised invariants. |
| [v2.0.0](codex/phases/16-v2.0.0.md) | Release qualification | 121–128 | Every supported lane has evidence, migration is rehearsed and release materials are ready for owner review. |
