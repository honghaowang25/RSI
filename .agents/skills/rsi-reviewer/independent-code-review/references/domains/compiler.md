# Compiler and runtime

Compare reference execution, capture, transformed program and subsequent
execution. Identify assumptions specialized into code, metadata, shapes,
dispatch decisions and cached plans. Verify each assumption has an appropriate
guard, invalidation path or documented immutability guarantee.

Inspect side effects separately from returned values. Test an unused result,
repeated equivalent calls and partial execution when relevant. Check whether
elimination, duplication, fusion or reordering changes required validation,
communication, randomness, mutation or observable errors. Examine transformed
IR and verify runtime effects where feasible.

Trace mappings from logical inputs and outputs to physical slots through
each transformation. Consider aliases, optional results and unused operands.
Compare cold and warm executions after changing one permitted dependency.
Verify direct and wrapped entry points enforce applicable restrictions and
that a failed compilation never exposes a partially usable program.
