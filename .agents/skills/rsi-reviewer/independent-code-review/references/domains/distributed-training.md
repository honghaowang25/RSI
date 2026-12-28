# Distributed training

Use when a change affects training across workers, parameter ownership,
optimizer integration or interchangeable training engines. Apply the
[numerical checks](numerical-computing.md) for comparisons and the
[distributed checks](distributed-systems.md) for communication.

## Trace one logical parameter to the next use

Choose a representative from each materially different ownership or update
path. Follow its logical name and aliases through creation, wrapping, loading,
partitioning, casting, gradient storage and optimizer registration. Confirm
the final write reaches the value the next forward pass actually reads.
Check tied weights for duplicated updates and distinct parameters for omission.

Compare the ordinary path with any specialized wrapper. Locate the owner of
each required step, including setup deferred until shapes or partitions are
known. Check what each consumer receives at first use and after replacement
or restoration. Layout metadata used for gradient reduction or clipping may
also be needed separately by updates, state storage and checkpointing.

## Choose a case that distinguishes the algorithms

- Determine the unit of each operation, such as an element, row, group,
  matrix or full model. Ask whether applying it locally and combining results
  preserves the specified global operation. A pointwise update can succeed
  while an update using statistics across partitions fails.
- Where equivalence is required, compare the same logical inputs under one
  and multiple partitions. Use distinct values across the split so a local
  computation cannot accidentally match. Check logical axes, valid extents,
  padding, replicas, divisors and dtype at each relevant consumer.
- Cover a state transition if the path persists across steps. Examples include
  changing the set of trainable parameters, an absent gradient after a
  nonzero one, or reusing a plan after a new layout is installed. Distinguish
  absent and zero gradients under the actual momentum and decay rules.

## Observe the committed update

With aligned inputs and initial state, compare relevant gradients before and
after synchronization and clipping, optimizer state, and actual parameter
deltas on valid elements. Inspect an affected and an unaffected parameter.
Account for rounding at storage precision. If the first discrepancy can
surface later, check the next step or restore into a fresh instance.

A local partition simulation can isolate a mathematical mismatch. Separately
verify whether the real execution selects that path, binds the required views
and performs communication. State which observations were local and which
came from distributed execution.
