# Persistence and recovery

Map the durable commit point, acknowledgement, side effects outside the
transaction and the source of truth after restart. Identify the scope of
atomicity and any promised idempotency.

Sketch failures before writing, between dependent writes, after commit but
before acknowledgement and during retry. Check whether replay duplicates
work, exposes partial state, loses progress or consumes stale versions.
Use isolated disposable fixtures for authorized experiments.

Inspect migration and compatibility in each supported direction. Cover old,
new and partially migrated records, omitted fields, unknown versions and
truncated input. Check state restored from durable bytes in a fresh instance.
A successful round trip within one live context can be masked by caches.
