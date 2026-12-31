# CEF-ADR-006: Third-Party Intellectual Property and Licensing

- **Status:** Proposed
- **Date:** 2026-12-31
- **Decision owner:** Project owner

## Context
Research sources may contain different licences, notices, patents, trademarks, datasets, documentation and dependencies. A repository's top-level licence may not cover every file or asset.

## Decision
Require a source eligibility record before using a source for implementation. Inspect applicable licences, file-level notices, dependencies, attribution obligations, patent terms, trademarks and relevant contractual restrictions. Preserve required notices where reuse is permitted. Escalate ambiguity to qualified legal review.

## Alternatives
Assume repository-wide permission; avoid all third-party research; or perform evidence-based source assessment. Select evidence-based assessment.

## Consequences
Source review becomes a mandatory gate. CEF cannot declare an implementation legally compliant solely from automated scanning or clean-room procedure.

## Verification
Maintain a source register, licence/notice inventory, dependency inventory, disposition and reviewer record. Reassess when source revisions or intended uses change.
