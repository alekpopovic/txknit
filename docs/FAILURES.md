# Failure matrix

Use scripted drivers for exact protocol calls and independent reader connections for actual durability. Record observed events in order. Treat outcome as a separate axis from stage. The primary error must remain reachable via errors.Is or errors.As, even when cleanup also fails.

| Injection | Expected actions | Result and policy |
|---|---|---|
| Duplicate name, missing dependency | Zero Begin calls | Invalid, do not retry |
| Canceled before Begin | No callbacks | Not started |
| Begin rejects options | No rollback without an acquired transaction | Begin failed |
| Second step fails | Stop, attempt one rollback | No keys exported, preserve stage and cause |
| Context canceled before commit | Stop and clean up with a bound | Never start a new attempt |
| Panic in step | Roll back, propagate original panic | No success or replay |
| Rollback fails | Capture primary and secondary errors | Cleanup uncertain, stop |
| Commit returns success, context later canceled | No rollback | Committed, expose results |
| Commit acknowledgement lost | No second Commit or automatic retry | Unknown, reconcile by receipt |
| Commit definitively aborted with 40001 | Discard attempt, release resources | Retry entire plan only if opted in |
| PostgreSQL 40P01 | Confirm abort and recreate transaction | Bounded replay only |
| PostgreSQL 23505 | Roll back | Conflict, terminal by default |
| MySQL 1205 | Full rollback required | No blind statement retry |
| SQLite writer contention | Respect timeout and ownership | Terminal unless explicitly verified safe |
| Savepoint recovery allowed | Rollback-to then release, invalidate child keys | Continue parent only on both successes |
| Savepoint release fails | Poison parent and abort | No tentative results |
| Borrowed owner rolls back | Caller handles finalization | Pending output never becomes committed |
| Observer panics after Commit | Isolate telemetry failure | Committed outcome stands |
| Relay dies after publish | Lease expires and event is reclaimed | Consumer deduplication required |
| Late relay acknowledgement | Check lease token in update | Reject stale owner |

## Investigation procedure for an uncertain commit

Keep the same tenant and operation ID. Return an explicit unknown outcome. Look up the receipt with an independent connection to the authoritative primary. A matching durable receipt is evidence of success. A missing row while the first transaction is unresolved proves nothing. Reconcile under the application's unique-key and payload policy. Escalate unresolved cases. Never infer a second debit is safe from a timeout.
