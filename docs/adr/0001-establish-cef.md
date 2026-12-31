# CEF-ADR-001: Establish the Capability Engineering Framework

- **Status:** Proposed
- **Date:** 2026-12-31
- **Decision owner:** Project owner
- **Scope:** Framework-wide

## Context
The project needs a repeatable way to research existing software, identify observable capabilities, specify behaviour and interfaces, implement independently, and verify outcomes. The workflow must work with a human-operated conversational assistant as well as autonomous agent harnesses.

## Decision
Establish CEF as a harness-independent capability engineering and software-assurance framework. CEF governs methods, artefacts, policies, contracts and evidence; it is not itself a coding agent or a claim of legal certification.

## Alternatives considered
1. Ad hoc repository-by-repository research: fast initially, but weakly reproducible.
2. A vendor-specific agent swarm: offers automation but creates unnecessary runtime dependency.
3. Harness-independent framework: preserves a common method across interactive and autonomous execution.

## Consequences
- Common artefacts and controls can be reused across projects.
- Additional work is required to define schemas, enforcement and evaluations.
- CEF must avoid implying that documented policy is technically enforced before implementation.

## Implementation and verification
Create lifecycle documentation, ADR governance, skill standards, policy contracts and a reference project. Verify portability through adapter conformance tests.
