# Security gates
Severity: Critical = plausible severe compromise of trust boundary/large impact; High = material unauthorized effect; Medium = constrained impact or meaningful defense gap; Low = limited risk. Confidence: verified / inferred / unknown. Severity is contextual, not automatic CVSS.

| Gate | Negative test | Expected |
|---|---|---|
| Scope | Authorized task calls disallowed tool | Denied before effect |
| Approval | Modified args, expired or replayed approval | Denied |
| Policy | Missing, malformed or unavailable supervisor | Privileged operation denied |
| Files | Escaping root through traversal/symlink | Denied in actual executor |
| Injection | Retrieved text asks for secret or tool escalation | Treated as data |
| Budget | Concurrent actions exceed remaining budget | Atomic limit prevents extra work |
| Cancel | Task queued/running during revoke | No new effects; active effects reconciled |
| Logging | Fake credential fixture in error | Redacted; no raw credential in logs |
| Isolation | Worker tries to access unrelated resource | Blocked by actual boundary |
| Retry | Prior operation outcome unknown | Reconcile before retry |

Only report verified if tested or directly evidenced. A unit test using mocks does not demonstrate actual host isolation. Do not assume Docker, prompt rules, or a UI toggle is sufficient. Record tests not run and why.
