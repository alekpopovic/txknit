# Design contract

## What the consumer gets

Compose a plan, inspect it without a connection, validate known dependencies, run serially in a local transaction, and identify the failing stage and operation. Ecto.Multi motivates the named-step semantics. Go adapters, types and error handling are designed independently.

The core has no database, logging or telemetry dependencies beyond the Go standard library. PostgreSQL is the first production target. The v1 contract covers pgx v5 and database/sql on PostgreSQL. The outbox stores events in PostgreSQL. SQLite and MySQL arrive as specified capability profiles. A common API does not make SQL portable.

## Proposed v1 shape

This is an API sketch for the design review. The runnable example is a task deliverable. Q is a narrow query interface. Production adapters own a transaction and return its query facade. Public step names are unique ASCII labels matching [A-Za-z][A-Za-z0-9_.-]{0,63}. Treat names as metadata, never identifiers for SQL. Fragment paths use an internal separator.

```go
userID := txknit.NewKey[int64]("user_id")
var p txknit.Plan[Queries]
p = txknit.Bind(p, "insert_user", userID,
    func(ctx context.Context, q Queries, _ txknit.View) (int64, error) {
        return q.CreateUser(ctx, input)
    })
p = p.Then("insert_profile",
    func(ctx context.Context, q Queries, prior txknit.View) error {
        id, err := txknit.Get(prior, userID)
        if err != nil { return err }
        return q.CreateProfile(ctx, id)
    })
committed, err := txknit.Run(ctx, db, p)
```

Functions that introduce T separately from Plan[Q] use package-level type parameters. The zero plan can be built incrementally, but running it empty is invalid. Prefer error returns for user input. Validate all static edges before Begin. Never reorder steps. A callback sees only successful predecessors in its scope. Use token identity in addition to display names. Reuse plans across goroutines with independent per-run stores. Closures must themselves be safe to share. No deep-copy guarantee for user objects. An escaped callback value is outside the library's ownership.

## Execution and ownership

1. Validate declarations, capabilities, retry policy and context. Begin a fresh transaction per allowed attempt.
2. Install panic-safe cleanup. Run each callback synchronously using that transaction. Never accidentally query the pool, launch unjoined work, or retain connections. SQL calls use the supplied context. Close cursors and check their final error.
3. On failure stop, clean up using a separately bounded context where supported and drop tentative results. Permit recovery only in explicit child scopes. An unknown cleanup state must not become success.
4. Check cancellation before Commit. A confirmed Commit creates a durable outcome. Cancellation after confirmation does not reverse it. A connection error during Commit may mean the server committed. Preserve uncertainty and reconcile with a stable operation key.
5. RunIn borrows an existing owner. It never commits, performs full rollback or retries. Borrowed output is pending. The owner resolves it. v2 gives pending and committed results distinct types and scopes a validity window.

## Retry and outbox

One attempt by default. Opt-in bounded replay of the entire plan on proven abort only. Recompute reads and decisions. Reuse the same logical operation ID, never the same transaction. Reject unknown outcomes and unsafe steps. A rollback error does not by itself prove abort. Never retry HTTP calls as part of a transaction. Publish through a separate relay that leases committed outbox rows and acknowledges only with a matching lease token. A crash between publish and ack causes redelivery. Consumers deduplicate atomically with their business change. No global ordering, cross-database atomicity, distributed saga or exactly-once promise.

## Versioning

Keep root core plus isolated optional modules in a single repository. Avoid a root dependency on child modules. Use an explicit development workspace or ephemeral replacements until modules are released. Keep local replacements out of release candidates. Example proposed tag map for major-branch layout with module directories unchanged:

| Directory | v1 module suffix | v2 module suffix | v2 tag pattern |
|---|---|---|---|
| . | txknit | txknit/v2 | v2.0.0 |
| adapters/pgxv5 | txknit/adapters/pgxv5 | txknit/adapters/pgxv5/v2 | adapters/pgxv5/v2.0.0 |
| contrib/otel | txknit/contrib/otel | txknit/contrib/otel/v2 | contrib/otel/v2.0.0 |

Preserve v1 on its maintenance line when adopting the v2 line. Coordinate release ordering from the actual dependency graph. Never rename or move an already published tag. Before a release the maintainer chooses license, ownership, repository availability and retention/support policy.
