# Severity and recommendations

Apply repository conventions when specified. Assess impact independently of
confidence. Consider frequency, number of affected users, reachability, default
settings, observability, recovery cost and workarounds.

| Severity | Typical consequences |
|---|---|
| P0 Critical | Widespread irreversible loss, severe outage or comparable immediate release blocker |
| P1 High | Silent wrong results, significant regression, broken essential workflow or material violation of a required guarantee |
| P2 Medium | Narrow supported case fails, incorrect recovery, meaningful compatibility cost or a consequential coverage gap |
| P3 Low | Local diagnostic, clarity, documentation or maintainability improvement |

Tag the evidence accurately.

- Reproduced defect. Observed with a controlled case on the stated revision.
- Source-proven defect. A reachable path and its consequence follow from the
  code and established contract. State that it was not executed.
- Unverified risk. Plausible chain with at least one unconfirmed link.
- Evidence gap. A material requirement lacks adequate verification.
- Optional improvement. Useful even if existing behavior satisfies the contract.

Choose a recommendation from the evidence.

- APPROVE when no blocker remains and material guarantees have adequate evidence.
- APPROVE WITH COMMENTS when only non-blocking findings remain.
- REQUEST CHANGES for confirmed blockers or demonstrated unmet requirements.
  Identify what must change and how acceptance can be demonstrated.
- NEEDS VERIFICATION when the decision depends on unresolved material evidence.
  Describe the smallest check that can settle it.

When confirmed blockers and uncertainty coexist, report the blockers first.
Do not turn a speculative edge case into a blocking defect without evidence.
Avoid requiring proof of every imaginable case or a particular finding count.
A recommendation has no effect on the remote review status.
