# CEF-ADR-001: Establish the Capability Engineering Framework

- **Status:** Proposed
- **Date:** 2026-12-31
- **Decision owner:** Project owner
- **Scope:** Framework-wide

## Context

Engineering teams repeatedly encounter existing repositories and forks that may already contain capabilities relevant to a new project. Without a repeatable way to inspect multiple sources, compare capabilities and assess reuse options, teams risk rebuilding functionality that already exists or making poorly evidenced reuse decisions. The framework must also handle source permissions, provenance, implementation independence and assurance.

## Decision

Establish CEF primarily as a **multi-repository capability discovery, comparison and responsible reuse framework**. CEF shall help operators register and assess multiple reference repositories, extract evidence-backed implementation-neutral capabilities, compare those capabilities, identify overlap and gaps, and record defensible reuse or independent-implementation decisions.

Governance, clean-room procedures, provenance, policy enforcement, Agent Skills, MCP integration and agent orchestration are supporting mechanisms that make the primary workflow controlled, reproducible and portable. CEF is harness-independent and is not itself a coding agent or a claim of legal certification.

## Alternatives considered

1. **Ad hoc repository research:** low initial overhead but weak comparability, provenance and repeatability.
2. **Single-source reverse engineering:** may provide depth but does not reveal alternatives, overlap or complementary capabilities across the ecosystem.
3. **Agent-governance-first framework:** improves execution discipline but does not directly solve the discovery and reinvention problem.
4. **Multi-repository capability engineering:** provides a structured path from source discovery to evidence-backed reuse decisions, while retaining governance as a supporting control plane.

## Consequences

- Repository intake, capability comparison and reuse decisions become first-class artefacts and roadmap priorities.
- CEF must distinguish third-party reference sources from owned projects used as pilots.
- A fork is optional, not a prerequisite for discovery; source terms and permission remain controlling.
- Governance and enforcement work is prioritised according to the risks of the discovery/reuse workflow.
- The workflow requires cross-repository traceability and explicit treatment of uncertainty and coverage gaps.

## Verification

Demonstrate the workflow across multiple approved third-party reference repositories. Produce a revision-pinned repository register, source assessments, evidence-backed capability inventories, comparison results, reuse decisions and traceability into a pilot project's requirements. Evaluate whether the workflow identifies viable existing capabilities and avoids unnecessary reinvention.
