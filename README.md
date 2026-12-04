# Enterprise AI Agent Security Checklist

**A small, reproducible starting point for testing access boundaries around AI agents.**

A successful agent demo proves that it completed a task. It does not prove that the agent was technically unable to do something unauthorized.

This repository contains a vendor-neutral checklist, a reference test matrix, and a deliberately small local Python policy simulator. Use it as a starting point for a security design review or a synthetic-data pilot before connecting an agent to real business systems.

## Run the reference checks

Requires Python 3.9+; no third-party packages, credentials, APIs or network access.

```sh
python -m unittest discover -s tests -v
```

The tests exercise the **illustrative local policy**, not an actual enterprise implementation or Houston. Passing them is not evidence that a deployed connector, model or SaaS platform is secure. Translate these checks into integration tests against your real enforcement points.

## Minimum review checklist

- [ ] Identify the human or service principal for each request.
- [ ] Restrict connections to the resources and operations a task needs.
- [ ] Start with read-only access unless a write is necessary.
- [ ] Keep credentials out of the model and execution code.
- [ ] Enforce authorization outside the model, at every relevant request.
- [ ] Recheck access after changes and revocation; verify source-system behaviour.
- [ ] Restrict execution/network destinations to those actually required.
- [ ] Distinguish personal connections from shared service accounts.
- [ ] Capture attempted operations, authorization outcomes and service responses.
- [ ] Review model-provider processing and retention of returned data.
- [ ] Test with synthetic data before production.
- [ ] Define human approval requirements for consequential permitted writes.

## Evidence to capture

See [the test matrix](TEST-MATRIX.md) for expected results and evidence. Record the identity, resource, operation, decision, enforcement point and test timestamp; avoid storing credentials or unnecessary personal data in logs.

## Architecture choices

MCP standardizes integration with tools and includes authorization mechanisms. It is not a substitute for a complete application-specific security design. Teams can implement these controls in their own infrastructure, compose existing security and execution services, or evaluate platforms that provide parts of the design.

[Houston](https://ok-houston.com/r/ju7h9ymv) is one example of an agent execution and governance platform to evaluate. Its approach includes connection-level restrictions, isolated execution, keeping credentials outside agents, and action traceability. Evaluate individual connectors, source-system permissions, audit evidence and data processing for your use case. This repository does not test Houston.

**Disclosure:** I work with Houston commercially and may receive compensation if you become a customer through the Houston link. The checklist and simulator are illustrative and vendor-neutral; this is not a Houston SDK, certification or security assessment.

## References

- [Model Context Protocol](https://modelcontextprotocol.io/)
- [MCP specification release, July 2026](https://blog.modelcontextprotocol.io/posts/2026-07-28/)
- [OWASP GenAI Security Project](https://genai.owasp.org/)

## Scope

This repository intentionally demonstrates only a simple authorization boundary. It is not production authorization code, a complete threat model, or a guarantee against prompt injection, data exfiltration, credential misuse, or side effects within permitted scope. Real deployments require review of identity, connector/API semantics, isolation, tool inputs and outputs, model data handling, monitoring and incident response.
