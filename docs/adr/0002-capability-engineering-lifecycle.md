# CEF-ADR-002: Multi-Repository Capability Engineering Lifecycle

- **Status:** Proposed
- **Date:** 2026-12-31
- **Decision owner:** Project owner

## Context

Research findings from multiple repositories need a controlled path into comparison, reuse decisions, project requirements, implementation and assurance. A lifecycle focused only on one source or on agent execution would not address CEF's central purpose.

## Decision

Adopt the following multi-repository lifecycle:

1. Discover and register candidate upstream repositories and forks.
2. Pin repository identity and revision, and assess source authority, licence, terms and permitted methods.
3. Conduct approved research and capture provenance-rich evidence.
4. Extract implementation-neutral capability records from each source.
5. Compare capabilities across sources, recording equivalence, overlap, complementarity, conflict, gaps and unobserved areas.
6. Record a reuse decision for each relevant capability: reuse, adapt, independent implementation, defer or reject.
7. Map approved decisions to project requirements and specifications.
8. Implement, verify and assemble assurance evidence.

Every transition has explicit entry and exit criteria. Agent execution modes, policy controls and clean-room methods support this lifecycle.

## Alternatives

- Unstructured discovery and informal notes.
- Direct copying or porting from a selected repository.
- Single-repository capability extraction without cross-source comparison.
- A staged, multi-repository evidence-led lifecycle.

The staged multi-repository lifecycle is selected because it makes alternatives, duplication, complementarity, constraints and reuse decisions visible.

## Consequences

Work may take longer where evidence or permission is incomplete. Uncertainty and legal questions become visible earlier. Projects must maintain traceability between source revisions, evidence, capabilities, comparisons, reuse decisions, requirements, code and tests. A source's lack of observed behaviour must not be misreported as proof that the capability is absent.

## Verification

A reference exercise must include multiple approved third-party repositories and demonstrate cross-source comparisons, explicit reuse decisions, evidence traceability and at least one project-level application. Owned pilot projects must be labelled separately from third-party sources.
