# CEF-ADR-010: Machine-Readable Specifications

- **Status:** Proposed
- **Date:** 2026-12-31
- **Decision owner:** Project owner

## Context
Capabilities and requirements need to be consumed by humans, validators, test generators and implementation tools.

## Decision
Define versioned, schema-validated records for capabilities, requirements, interfaces, constraints, evidence links and acceptance criteria. Provide human-readable Markdown renderings and stable identifiers. Select schema technologies through a separate implementation evaluation.

## Alternatives
Markdown-only records; code-first specifications; or structured contracts with human-readable views. Select structured contracts with readable documentation.

## Consequences
Schema evolution and compatibility need governance. A valid schema record does not prove that its content is correct.

## Verification
Validate examples, reject malformed records, test backwards compatibility and trace each requirement to evidence and tests.
