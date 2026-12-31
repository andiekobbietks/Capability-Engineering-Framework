# CEF-ADR-007: Provenance and Evidence Architecture

- **Status:** Proposed
- **Date:** 2026-12-31
- **Decision owner:** Project owner

## Context
Claims about source behaviour, implementation origin and verification need reproducible supporting evidence.

## Decision
Represent evidence as versioned records linked to source identity, revision, collection time, method, file or location, claim, confidence and reviewer. Distinguish observation, inference, hypothesis and unknown. Use content hashes and append-only or tamper-evident storage where appropriate.

## Alternatives
Narrative-only notes; screenshots without provenance; or structured evidence records. Select structured records with human-readable explanations.

## Consequences
Traceability improves but evidence capture adds work. Hashes support integrity checking but do not prove truth, authorship or legal status.

## Verification
Test evidence-schema validation, reference resolution, reproducibility and integrity checks. Define retention and privacy rules before collecting sensitive data.
