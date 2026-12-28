# Risk analysis

## Find changes in reachability

Start at a public entry and compare the effective decision on the base and
target. Look for a relaxed guard, a changed default, a new registration,
an early exit or a different owner. Follow both sides through wrappers and
unchanged callees. If a formerly rejected request now succeeds, the base
establishes the old boundary. Derive the new success criteria from a contract
or a working equivalent path. Also check callers that lost a fallback.

Classify combinations using the project's support evidence. Distinguish a
promised behavior, an intentional rejection and an unclear contract. An
accepted flag alone cannot establish support. For a disallowed combination,
check any required rejection occurs before the first harmful side effect.

## Compare responsibilities across paths

Trace the ordinary and alternate routes from their last common point to the
final consumer. Include setup that only becomes useful later. For an early
return, override, bypass or alternate owner, examine both the skipped code
and work that may now run twice.

| Obligation | Ordinary route | Alternate route | Decisive observation |
|---|---|---|---|
| Publish only a complete export | Finalize the encoder, then publish | Streaming adapter owns finalization | A fresh reader can decode the last partial block after success |
| Clean up a cancelled export | Caller discards staging data | Adapter may take ownership | Cancel on either side of the handoff and inspect visible files and handles |

For each material difference, trace the responsible owner, timing, required
inputs and observable result. Equivalent work may live in an adapter or a
later phase. Confirm the consumer receives it in time before filing a defect.
Check ordering and multiplicity for shared effects. Identical helper names
can hide different values, units, identities or execution contexts.

## Select configurations by behavior

1. Extract the settings, runtime capabilities and data properties that change
   the affected decisions. Resolve defaults, inheritance, precedence and
   normalization. Check which values reach the actual consumer.
2. Group cases that execute the same obligations with equivalent inputs.
   Start with the motivating case and the nearest valid case that changes an
   owner, operation, ordering, representation or failure mode.
3. Cross choices when one selects a path and another needs work that path
   skips. For example, streaming plain text and buffered compressed output
   can both pass while streaming compressed output loses the final block.
   Test the intersection and keep a neighboring case as a control.
4. Add another dimension only when it changes the prediction, such as a
   partial last block or a retry after a publication failure. Respect known
   constraints. Avoid exhaustive products of unrelated flags.

## Check state over time

For each captured decision, cached result, deferred binding or shared object,
identify its source of truth, owner, dependencies and lifetime. Locate the
guard, refresh, invalidation or immutability guarantee. Distinguish object
identity from mutable contents and metadata.

Compare first use, unchanged reuse, reuse after one legal change, and fresh
construction under the new state. Where relevant, reverse the transition
to catch one-way invalidation. For prohibited changes check the specified
failure behavior. For retries, interrupt before and after the first committed
effect and examine what survives into the next attempt.

## Decide when coverage is sufficient

For substantial changes, map important requirements to paths, checks and gaps.
A short working table can expose missing evidence.

| Case and support evidence | Changed decision | Required final effect | Check or gap |
|---|---|---|---|
| Streaming compressed export, advertised formats | Adapter handles close | Complete readable bytes | Compare a partial last block against buffered output and decode independently |

Prioritize reachable silent errors, irreversible effects and frequent paths.
For resource changes compare equal workloads, then vary active work and total
capacity independently across setup, steady use and teardown. Stop expanding
when further cases exercise the same verified guarantees. Name consequential
untested paths and what would distinguish them.
