# Strata Restore Point: First CEF Case Study

**Status:** Planned case study. The current Strata implementation has not yet been assessed in this repository.

## Purpose and relationship to CEF

The Strata Studios Restore Point system is the **first active capability-engineering case study** for the general-purpose Capability Engineering Framework (CEF).

The immediate objective is to expand, improve and validate the Restore Point system within Strata. CEF supplies the disciplined research and engineering method: identify relevant external repositories, assess source eligibility, extract evidence-backed capabilities, compare approaches, make explicit reuse decisions, and turn approved findings into implementation-neutral requirements and tests.

The later objective is to extract a reusable Restore Point SDK from the validated system. The SDK is not the starting point. Strata's working implementation and stable behavioural contracts come first. Strata Studios will be the SDK's first integration and acceptance environment.

## Capability scope to investigate

The following are capability areas and requirements to verify, not assertions that they are already implemented:

- restore-point lifecycle and metadata;
- full and incremental snapshots;
- comparison and change detection;
- `.strata` package creation, validation and versioning;
- persistence, indexing and retrieval;
- integrity verification and corruption detection;
- restoration, rollback and consistency guarantees;
- interrupted-operation handling and recovery;
- compatibility, schema evolution and migration;
- retention, deletion, concurrency and failure semantics.

## Required stages

1. Identify the authoritative Strata repository, relevant application architecture and baseline commit.
2. Inspect the current Restore Point implementation, tests, formats, data models and documented behaviour.
3. Recover and verify the original shortlist of third-party research repositories. Do not substitute unrelated candidates or guess missing repository identities.
4. Assess each candidate's authority, upstream/fork lineage, licence, notices, terms, dependencies and permitted research methods before source inspection or execution.
5. Produce evidence-backed capability records and implementation-neutral behavioural specifications.
6. Compare candidate approaches and document reuse, adaptation, independent implementation, defer or reject decisions.
7. Specify integrity, atomicity, consistency, retention, rollback, corruption handling, compatibility and failure semantics.
8. Implement approved requirements within Strata's existing architecture and verify them with automated tests.
9. Evaluate SDK boundaries only after stable contracts and evidence exist.
10. Extract, version and integrate the SDK back into Strata; progress through Alpha, Beta, Release Candidate and Stable 1.0.

## Proposed SDK direction (not yet approved)

Candidate API operations:
- `createRestorePoint()`
- `listRestorePoints()`
- `getRestorePoint()`
- `restore()`
- `deleteRestorePoint()`
- `compareRestorePoints()`
- `verifyRestorePoint()`

Candidate package boundaries:
- `@strata/core`
- `@strata/format`
- `@strata/storage-indexeddb`
- `@strata/adapter-strata-studio`
- `@strata/testing`

These are recovered design proposals, not existing packages or committed API contracts. Confirm them against the actual Strata architecture, platform support, dependency strategy and validated implementation before adopting them.

## Expected project artefacts

- `CAPABILITIES.md`: capability inventory and status.
- `BEHAVIOURS.md`: observable behaviour and failure semantics.
- `ARCHITECTURE.md`: current and target architecture.
- `DATA-MODELS.md`: restore-point metadata, manifests and package structures.
- `API-CONTRACTS.md`: interfaces and compatibility expectations.
- `TEST-REQUIREMENTS.md`: unit, integration, resilience and security test requirements.
- `ACCEPTANCE.md`: measurable acceptance and release criteria.
- Evidence and source assessments linked to the CEF repository register and reuse decisions.

## Exit criteria

Approved specifications; traceable implementation; automated tests; security review; source/licence disposition; migration and compatibility documentation; reproducible assurance record. SDK extraction additionally requires stable contracts, a documented compatibility policy, independent package tests and successful integration into Strata.

This folder is a planning artefact, not a claim that Strata's current Restore Point implementation is complete or verified.
