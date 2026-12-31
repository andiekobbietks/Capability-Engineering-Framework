# Strata Restore-Point Reference Project

**Status:** Planned CEF reference project. No implementation assessment has been performed in this repository yet.

## Purpose
Use Strata's restore-point system as the first CEF reference project for validating the lifecycle from repository research through capability extraction, specification, independent implementation and assurance.

## Required stages
1. Identify the authoritative Strata repository and baseline commit.
2. Inspect current restore-point implementation, tests, formats and documented behaviour.
3. Assess candidate external repositories for source eligibility and licence obligations before implementation use.
4. Produce capability records and implementation-neutral behavioural specifications.
5. Specify integrity, atomicity, consistency, retention, rollback, corruption handling, compatibility and failure semantics.
6. Implement approved requirements within Strata's existing architecture.
7. Test interrupted writes, crash recovery, corrupted state, incompatible versions and rollback.
8. Evaluate SDK boundaries only after stable contracts and evidence exist.

## Exit criteria
Approved specifications; traceable implementation; automated tests; security review; source/licence disposition; migration and compatibility documentation; reproducible assurance record.

This project folder is a planning artefact, not a claim that Strata's current restore-point implementation is complete or verified.
