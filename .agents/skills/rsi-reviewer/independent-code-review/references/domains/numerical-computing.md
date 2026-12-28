# Numerical computing

Identify the required equivalence at each observable boundary. Distinguish
bitwise identity, exact value equality, bounded error and statistical agreement.
Record the reference, dtype, rounding points, accumulation order and units.
Check scale, normalization, overflow and underflow at intermediate steps.

Construct a small case where a change could become visible. Consider mixed
magnitudes, cancellation, repeated contributions, near-threshold inputs, zeros
and permitted non-finite values. Two inputs may hide grouping differences that
appear with three or more. Compare intermediate values and downstream state,
including repeated updates that can amplify small differences.

For training code trace forward values, gradient formation, synchronization,
normalization, clipping, optimizer state and effective updates. Separate
padding from valid elements. Check what happens to absent or zero gradients.
Distinguish expected rounding from missing computation using an independent
reference and the actual representation. Match initial state and inputs before
comparing runs. Do not loosen a tolerance solely to make a failing case pass.
