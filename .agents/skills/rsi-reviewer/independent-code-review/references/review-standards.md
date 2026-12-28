# Evidence and reporting

Use the project's review conventions. For a short patch, a short answer can be
sufficient. For a complex review use these elements to make findings actionable.

## Findings

Lead with the concrete consequence. Give the smallest relevant source location,
the affected caller, how to reach the path, why the contract applies, and the
first place where the implementation breaks it. Explain the downstream impact.
Give minimal reproduction instructions or a complete source-level argument.
Recommend a focused correction and a test that fails before the correction.

Avoid reporting multiple symptoms of one root cause as independent defects.
A possible issue without a reachable path belongs under open questions. Explain
what evidence would settle it. When identifying a regression, separate the old
behavior, new behavior and intended change.

## Verification summary

| Scenario or requirement | Evidence and revision | Final effect checked | Remaining gap |
|---|---|---|---|

Distinguish a check run in this review, a prior artifact inspected here, a check
reported by another party, and a check that could not run. Record important
environment differences. Note skipped tests, inconclusive outcomes, retries,
flaky failures and workarounds that materially affect confidence.

Avoid including secrets, private datasets, tokens or irrelevant local paths.
Use stable revision links where available. Include only what the reader needs
to reproduce or act on the finding.

When paths diverge, identify which configuration, phase and final effect
each result covers. State if a probe exercises only a component or simulates
a dependency. A passing default configuration cannot establish
that an alternate route performs its own required setup. Explain whether
a gap affects the requested scenario, broader compatibility, or both.

## Reconcile prior reviews

After forming an independent assessment, read relevant PR discussion,
submitted reviews, inline threads and replies when available. Include resolved
or outdated threads if their underlying behavior is still relevant. Respect
a request to work blind or from a limited source set. If history is partial
or unavailable, state the limitation when it matters.

Group claims by triggering condition and consequence. Preserve links to the
original evidence and its revision. Check each material claim against the
current source, including rebuttals and alternate implementations. A thread's
status, a passing check or a changed line number cannot establish whether
the behavior is fixed. Distinguish corroboration, disagreement and additional
findings when the user asks for a comparison.

## Re-review

Pin the previous and current targets and inspect the intervening changes.
After a rebase, rewrite or replacement PR, map the old behavior to its current
entry point and consumer. Compare the relevant sources and configuration
before carrying evidence across revisions.

Repeat the original counterexample where feasible and confirm it reaches
the intended path. Check a neighboring case and any new failure mode the fix
introduces. A test that skips the path cannot demonstrate a fix. If the path
was intentionally removed, verify the new contract and any required rejection.

Account for each previous finding as resolved, open or unverified. Give the
original trigger, current evidence and any changed assumptions. Keep new
findings distinct and reassess the recommendation.
