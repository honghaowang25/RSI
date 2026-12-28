# Public APIs and configuration

Identify callers using old defaults, explicit overrides, alternative entry
points, adapters and shared utilities. Compare signatures, overload selection,
type coercion, omitted versus null values, units, output shapes, error types
and ordering guarantees. Include externally serialized names and defaults.

Follow configuration from input to the effective runtime decision. Test
matching and conflicting declarations from different sources. Distinguish
invalid combinations from supported aliases and compatibility fallbacks.

When a shared rule is relaxed or tightened, inspect a representative caller
outside the motivating use case. Verify old valid requests still behave as
promised and old invalid requests still fail when required. State when a
breaking change is intentional and whether migration guidance is adequate.
