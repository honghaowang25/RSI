# Distributed systems

Map which participants make each decision. For each collective, list the
participants, order, shape, dtype and agreement condition. Compare paths for
empty work, uneven partitions, a single participant with invalid input and
a participant that exits early. Look for waits after peers stop participating.

Trace contributions to a result by logical item and by physical copy. Check
exactly-once or at-least-once semantics as specified, scaling denominators,
replication, padding and duplicate delivery. Compare a small hand-computed
result with the same logical work distributed differently where supported.

For retries or membership changes, identify who owns committed state, what
survives and which messages may be delayed, repeated or stale. Simulate
ordering locally before any approved distributed experiment. Use bounded
timeouts and isolate the experiment from shared jobs. Distinguish a local
simulation from real transport verification.
