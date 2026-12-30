# Repository copy

**Repository name** · txknit

**About during development** · A Go library in development for composing named steps in a single database transaction. PostgreSQL first.

**After the v1 contract is verified** · Compose typed Go operations in one transaction. Inspect the plan, identify failed steps and handle uncertain commits.

**Topics** · golang, go, postgresql, pgx, transactions, database-sql, transaction-management, sqlc, transactional-outbox, savepoints, opentelemetry

Use feature-specific topics only when applicable. Suggested labels for the included release configuration are breaking, correctness, adapter and documentation.

**Social alt text** · TxKnit wordmark beside interwoven mint and violet ribbons. Named steps. One transaction.

## Release notes template

### What changed

Summarize an observable improvement in one sentence with a real issue or pull request link.

### Compatibility

List tested Go versions, database drivers, dialect limitations, versioned module paths and any breaking changes.

### Upgrade and rollback

Link a compiled example, migration instructions and a tested fallback. Identify outbox schema compatibility and old-worker behavior.

### Verification

Link the actual CI runs and benchmark methodology. State known limitations and pending follow-up work.

## Launch post draft for a verified release

TxKnit brings named transaction steps to Go. In our order example, reserving inventory, creating the order and recording an event share one commit. If a step fails, its name travels with the error. Start with the order example and review the failure matrix before enabling retries.

Append the verified tag, repository URL and example link when publishing.
