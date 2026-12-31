# Reference Repository Register Specification

**ID:** CEF-SPEC-REPO-001  
**Version:** 0.1.0  
**Status:** Draft

## Purpose

Define a consistent register for candidate repositories used as CEF reference sources. The register supports multiple upstreams and forks, preserves exact revision identity and separates third-party reference sources from owned-project pilots.

## Requirements

- Each entry MUST have a stable CEF repository record ID and canonical repository URL.
- The inspected revision MUST be pinned by commit SHA before capability claims are treated as revision-specific findings.
- Fork relationships MUST identify the upstream where known. A fork MUST NOT be assumed to grant rights beyond upstream terms.
- The record MUST identify owner/source type, intended research role, discovery status and linked source assessment.
- Licence and terms status MUST distinguish known, unclear, absent and not assessed. A public repository or visible source code is not, by itself, permission for every research or reuse method.
- A repository may be registered before it is approved for inspection. Registration does not authorise research.
- Owned project pilots MUST be labelled separately and MUST NOT be represented as third-party reference repositories.
- Repository status and revision changes MUST be recorded as new observations or superseding records, not silently overwritten.

## Record fields

See `repository.schema.json`. The schema is a structural contract and does not determine legal entitlement or source authenticity.
