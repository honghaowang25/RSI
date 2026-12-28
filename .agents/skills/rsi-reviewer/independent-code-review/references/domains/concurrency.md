# Concurrency

List shared objects, ownership, readers, writers and synchronization. Identify
the point each operation becomes observable and which ordering relationships
are guaranteed. Compare those guarantees with the assumptions of every reader.

Construct a short legal interleaving around check-then-act sequences, callback
reentry, lock acquisition, cancellation, timeouts or shutdown. Prefer controlled
barriers and deterministic schedules to arbitrary sleeps. Check for lost
updates, duplicate completion, stale reads, lock cycles and unbounded waits.

Verify cancellation before and after acquiring a resource, during handoff and
after completion. Check who observes errors and who cleans up. For async tasks,
verify context propagation, isolation between requests and cleanup after a
failure. A stress run alone cannot establish absence of a race.
