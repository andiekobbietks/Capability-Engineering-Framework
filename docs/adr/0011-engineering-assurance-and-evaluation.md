# CEF-ADR-011: Engineering Assurance and Evaluation

- **Status:** Proposed
- **Date:** 2026-12-31
- **Decision owner:** Project owner

## Context
Agent completion messages and passing unit tests alone are insufficient evidence of software quality, legal compliance or security.

## Decision
Use layered assurance: skill conformance, execution-policy conformance, specification conformance, functional testing, security testing, supply-chain checks, provenance review and release review. Produce an assurance record that identifies checks, versions, results, evidence, limitations and unresolved risks.

## Alternatives
Self-attestation; tests-only; or evidence-backed multi-layer assurance. Select evidence-backed assurance.

## Consequences
Verification effort and evidence maintenance increase. Assurance claims must be scoped to the checks actually performed. Avoid describing output as certified unless a recognised independent scheme has certified it.

## Verification
Use independent evaluation cases, negative tests, reproducible CI and review of assurance records. Record skipped or non-applicable checks explicitly.
