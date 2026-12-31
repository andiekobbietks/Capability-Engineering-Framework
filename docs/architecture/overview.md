# CEF Architecture Overview

## Architectural purpose

CEF exists to support **multi-repository capability discovery, comparison and responsible reuse**. The architecture is organised around the path from a set of reference repositories to evidence-backed engineering decisions. Agent governance and execution controls support that path.

## Primary workflow and artefacts

1. **Repository intake:** identify and register each candidate upstream or fork, canonical URL, owner, revision, relationship, intended role and status.
2. **Source assessment:** establish authority, applicable licence/terms, permitted methods, restrictions, clean-room boundary and approval.
3. **Evidence capture:** record source revision, path or observation target, collection method, timestamp, tool/environment, integrity metadata and limitations.
4. **Capability extraction:** record externally observable outcomes, actors, behaviours, constraints, dependencies, non-goals, confidence and evidence links.
5. **Cross-repository comparison:** compare capability records using explicit relationships such as equivalent, overlapping, complementary, conflicting or absent/not observed. Do not treat an unobserved capability as proof of absence.
6. **Reuse decision:** choose reuse, adaptation, independent implementation, defer or reject, with rationale, permission basis, obligations, risks and approval.
7. **Project application:** map validated decisions into project requirements, implementation-neutral specifications, work items and acceptance tests.
8. **Verification and assurance:** evaluate implementation and retain evidence for release review.

The core traceability chain is:

`repository → source assessment → evidence → capability → comparison → reuse decision → requirement → specification → implementation → test → assurance`

## Reference repositories versus owned projects

A reference repository is an external source being evaluated for existing capabilities. It may be an upstream repository or a fork. The register must record the relationship and pin the exact revision examined.

A fork is not automatically required for discovery. A read-only upstream reference may be sufficient. Fork only where there is a defined need and the applicable terms permit it. A fork does not create additional licence rights.

Owned projects are destinations or pilots for applying and evaluating CEF. Strata Studios and Nostalgia IPO Lineage are owned-project pilots, not third-party reference sources. Their records must not be mixed with third-party source assessments.

## Capability comparison model

Comparisons must distinguish:
- functional equivalence: materially similar user/system outcome;
- overlap: shared behaviour with meaningful differences;
- complementarity: capabilities that work together but are not substitutes;
- conflict: incompatible behaviour, assumptions or constraints;
- gap: a required capability not found in the assessed set;
- not observed: insufficient coverage to conclude whether a capability exists.

Comparison results are analytical claims, not facts merely because a similarity score or agent generated them. Each material conclusion must link to source capability records and evidence, identify the comparison basis and state confidence and limitations.

## Reuse decision model

Each candidate capability receives an explicit decision:
- **reuse:** use the capability or component under an established permission basis;
- **adapt:** modify or integrate it within permitted scope and obligations;
- **independent_implementation:** implement from a neutral, validated specification without relying on restricted source expression;
- **defer:** insufficient evidence, permission clarity or project priority;
- **reject:** unsuitable, prohibited or not worth adopting.

A technical similarity finding does not establish permission to reuse. Source eligibility, licence compatibility, notices, attribution, reciprocal obligations, patent terms and other relevant conditions require separate assessment. Escalate uncertainty to competent legal review.

## Supporting logical layers

1. **Operator interface:** ChatGPT, another assistant, CLI or application.
2. **Orchestration:** interactive operator, single agent or multi-agent coordinator.
3. **Procedural layer:** Agent Skills-compatible workflows and role definitions.
4. **Policy layer:** identity, authorisation, policy decision and enforcement.
5. **Execution layer:** GitHub/MCP tools, local workspace, sandbox and CI.
6. **Discovery artefacts:** repository register, source assessments, evidence, capability records, comparisons and reuse decisions.
7. **Project artefacts:** requirements, specifications, implementation, tests and assurance evidence.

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

This repository contains documentation and draft specifications. No policy engine, execution broker, sandbox adapter, automated comparison engine or audit service is implemented merely by defining this architecture.
