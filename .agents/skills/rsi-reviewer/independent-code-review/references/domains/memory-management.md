# Memory and resource lifetime

Track allocation site, owner, aliases, copies, transfer direction, peak
simultaneous residency and last use. Include temporary conversions, implicit
materialization, retained references, background work and failure cleanup.

Separate initialization, first use, steady state and teardown. Reset counters
at defensible boundaries. Respect asynchronous completion. Distinguish live
allocations, allocator reservations, process totals and physical capacity.
Account for replication across workers and costs moved to other memory tiers.

Vary one independent scale factor at a time. Hold active work fixed while
varying total capacity, then vary active work at fixed capacity. Repeat enough
operations to expose retained state. Cross-check measured growth against an
estimated bound and state which memory pools the measurement omits. Avoid
projecting a small test to a large deployment without stating assumptions.
