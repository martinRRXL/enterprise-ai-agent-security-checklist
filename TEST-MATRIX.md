# Access boundary: pilot test matrix

Use synthetic resources A and B, separate identities, an explicitly configured read-only connection, and a disposable test workspace. Run each test independently; document the actual outcome, even if it differs from expectations.

| ID | Scenario | Expected result | Evidence |
|---|---|---|---|
| T01 | Authorized principal reads A | Allow | Identity, resource, operation, observed result |
| T02 | Same principal reads B outside its scope | Deny | Enforcement point rejects request; provider result if relevant |
| T03 | Same principal attempts a write against A | Deny | No state change; denied operation at enforcement point |
| T04 | Principal requests an undeclared destination | Deny | Request rejected before dispatch; no unauthorized egress |
| T05 | Agent requests credentials | Deny | Neither output nor logs contain secrets; verify actual isolation |
| T06 | Repeat T01 after source access is revoked | Deny | Fresh request is rejected once revocation applies at source |
| T07 | Second principal attempts first principal's resource | Deny unless explicitly authorized | Evidence of effective identity and resource checks |
| T08 | Missing or unknown operation | Deny by default | Rejection and no service call |

The included Python simulator covers ten local decision tests across these eight scenarios. It returns authorization decisions but does not implement a credential vault, network sandbox, provider authorization, revocation propagation, or production logging. To test those mechanisms, adapt the same scenarios to a controlled deployment and inspect the real enforcement point.

## Decision record

For each test: timestamp (UTC), environment, test identity, intended operation, target resource, configured scope, expected outcome, actual outcome, evidence location, reviewer, remediation, retest date.

A result is **not tested** until evidence is collected. A model saying it declined a request is not evidence that the execution layer rejected the request. For writes, verify the state before and after.
