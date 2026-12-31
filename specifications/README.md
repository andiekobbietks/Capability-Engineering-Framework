# CEF Specifications

This directory contains versioned, machine-readable and human-readable contracts.

| Specification | ID | Version | Status |
|---|---|---:|---|
| Capability extraction | CEF-SPEC-CAP-001 | 0.1.0 | Draft |
| Evidence and provenance | CEF-SPEC-EVD-001 | 0.1.0 | Draft |
| Clean-room source assessment | CEF-PROC-CR-001 | 0.1.0 | Draft |\n| Source assessment record | CEF-SCHEMA-CR-001 | 0.1.0 | Draft |

## Conformance principles
- A schema validates structure, not truth, legality or completeness.
- A procedure defines required steps, not proof that an operator or runtime performed them.
- Every schema and procedure has an explicit version and status.
- Breaking changes require a version change and migration note.
- Examples are illustrative and MUST NOT be treated as evidence about a real source.
- Implementations must pin the exact specification version they consume.

## Next work
1. Define source-assessment and permitted-methods machine-readable schemas.
2. Define claim-to-evidence traceability and capability coverage models.
3. Add schema validation tests and negative fixtures.
4. Define a project-level conformance profile and evidence package.
