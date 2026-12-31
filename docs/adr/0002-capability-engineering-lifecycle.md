# CEF-ADR-002: Capability Engineering Lifecycle

- **Status:** Proposed
- **Date:** 2026-12-31
- **Decision owner:** Project owner

## Context
Research findings need a controlled path into specifications, implementation and release evidence without treating source code as a blueprint to copy.

## Decision
Adopt a lifecycle of scope and source eligibility; read-only research; provenance capture; capability extraction; implementation-neutral specification; independent implementation; verification; assurance and release review. Each transition has explicit entry and exit criteria.

## Alternatives
Unstructured discovery; direct porting; or a staged evidence-led lifecycle. The staged lifecycle is selected for traceability and risk control.

## Consequences
Work may take longer where evidence is incomplete. Uncertainty and legal questions become visible earlier. Projects must maintain traceability between evidence, capabilities, requirements, code and tests.

## Verification
A reference project must demonstrate trace links across every lifecycle stage, including rejected or unresolved findings.
