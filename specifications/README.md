# CEF Specifications

This directory contains versioned, machine-readable and human-readable contracts. The first three contracts below establish the central multi-repository discovery workflow.

| Specification | ID | Version | Status |
|---|---|---:|---|
| Capability extraction | CEF-SPEC-CAP-001 | 0.1.0 | Draft |
| Evidence and provenance | CEF-SPEC-EVD-001 | 0.1.0 | Draft |
| Clean-room source assessment procedure | CEF-PROC-CR-001 | 0.1.0 | Draft |
| Source assessment record | CEF-SCHEMA-CR-001 | 0.1.0 | Draft |
| Reference repository register | CEF-SPEC-REPO-001 | 0.1.0 | Draft |
| Cross-repository capability comparison | CEF-SPEC-CMP-001 | 0.1.0 | Draft |
| Capability reuse decision | CEF-SPEC-REUSE-001 | 0.1.0 | Draft |

## Conformance principles

- A schema validates structure, not truth, legality or completeness.
- A procedure defines required steps, not proof that an operator or runtime performed them.
- Every schema and procedure has an explicit version and status.
- Breaking changes require a version change and migration note.
- Examples are illustrative and MUST NOT be treated as evidence about a real source.
- Implementations must pin the exact specification version they consume.
- Every comparison claim must resolve to source capability records and evidence, or be marked as an assumption/hypothesis.
- Every reuse decision must identify its source assessment and permission basis; unresolved legal questions cannot be silently treated as permission.

## Core traceability

`reference repository → source assessment → evidence → capability → comparison → reuse decision → project requirement/specification → implementation → test → assurance`

## Next work

1. Review and validate the repository register, comparison and reuse-decision contracts.
2. Confirm the initial third-party reference-repository set.
3. Add schema validation tests, negative fixtures and CI.
4. Run a controlled multi-repository pilot and measure discovery coverage and reuse outcomes.
