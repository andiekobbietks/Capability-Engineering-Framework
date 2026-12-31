# CEF Architecture Overview

## Logical layers

1. **Operator interface:** ChatGPT, another assistant, CLI or application.
2. **Orchestration:** interactive operator, single agent or multi-agent coordinator.
3. **Procedural layer:** Agent Skills-compatible workflows and role definitions.
4. **Policy layer:** identity, authorisation, policy decision and enforcement.
5. **Execution layer:** GitHub/MCP tools, local workspace, sandbox and CI.
6. **Engineering artefacts:** source register, capability records, specifications, implementation and tests.
7. **Assurance layer:** provenance, audit records, evaluation results and release evidence.

## Trust boundaries
- External repositories, issues, web pages and downloaded artefacts are untrusted inputs.
- The model/agent is not a trusted policy enforcement point.
- MCP is a transport/integration mechanism, not an authorisation guarantee.
- GitHub credentials and local execution credentials are separate trust domains.
- Human approval is required for defined high-impact actions.

## Interactive ChatGPT + GitHub MCP mode
ChatGPT can act as the reasoning operator and invoke connected GitHub operations. This is useful for repository inspection, file changes, issues, PRs and CI evidence where the connected tools expose those operations.

However, the current connected integration exposes both read and write operations. CEF must not claim that this connection is machine-enforced read-only. A strict research profile requires a separately scoped read-only GitHub identity or a broker that blocks writes, plus evidence that alternate paths are unavailable. If the current connector cannot be restricted, use it only for a documented procedural read-only phase and do not represent that as a technical guarantee.

## Initial implementation boundary
This repository currently contains documentation only. No policy engine, execution broker, sandbox adapter or audit service is implemented by this commit.
