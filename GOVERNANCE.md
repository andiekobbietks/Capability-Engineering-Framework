# Governance

## Purpose
This document defines decision authority and minimum governance expectations for CEF.

## Roles
- **Project owner:** sets objectives, approves scope, accepts material risks and authorises releases.
- **Architecture decision owner:** prepares ADRs, records alternatives and consequences, and tracks implementation.
- **Research operator:** inspects approved sources and records reproducible evidence.
- **Specification author:** converts validated observations into implementation-neutral contracts.
- **Implementer:** creates an independent implementation against an approved specification.
- **Verifier:** evaluates implementation and evidence against acceptance criteria. Where practicable, verification should be independent of implementation.
- **Legal reviewer:** assesses source eligibility, licences, notices and legal questions within their competence.

One person or assistant may perform multiple roles in the initial interactive mode. Role separation is a governance and assurance objective, not a claim that separate agent processes exist.

## Decision lifecycle
ADRs use: Proposed → Accepted, Rejected, Superseded or Deprecated. Proposed records are not binding architectural decisions. Accepted records require an identified decision authority and rationale. Material changes require a new ADR or a superseding record.

## Approval gates
Human approval is required before:
- changing source eligibility or legal-risk disposition;
- granting additional permissions or expanding network access;
- beginning implementation where the clean-room boundary is uncertain;
- merging protected-branch changes;
- publishing packages, releases or public claims of conformity.

## Evidence
Material decisions and releases must link to supporting evidence. Evidence must identify its origin, revision, collection time and integrity metadata where feasible.

## Claims and assurance
CEF may report that specified checks passed, with evidence. It must not imply legal certification, regulatory conformity or absence of infringement without a defined assessment basis and competent review.
