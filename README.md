# Capability Engineering Framework (CEF)

**Status:** Initial architecture and specification baseline  
**Repository:** [andiekobbietks/Capability-Engineering-Framework](https://github.com/andiekobbietks/Capability-Engineering-Framework)

## Purpose

CEF is a harness-independent framework for **multi-repository capability discovery, comparison and responsible engineering reuse**.

Its primary job is to help an engineering team explore multiple existing repositories and forks, discover what capabilities have already been built, understand and compare how those capabilities behave, identify gaps and overlap, and decide what can appropriately be reused or adapted. This reduces unnecessary reinvention while preserving evidence, provenance, licensing boundaries and engineering quality.

CEF is general-purpose. Its first active case study is the **Strata Studios Restore Point system**, which provides a concrete engineering problem against which CEF's discovery, comparison, specification, reuse-decision and assurance workflow can be developed and evaluated. The initial research portfolio should therefore be selected for relevance to restore-point, snapshot, backup, state-persistence, integrity, recovery, packaging and migration capabilities. This first case study does not restrict CEF to storage or recovery engineering.

The intended product sequence is to improve and validate Strata's Restore Point system first, then extract a reusable Restore Point SDK from stable, evidence-backed contracts. Strata Studios is the first integration and acceptance environment for that SDK. The SDK is an outcome of the case study, not a substitute for improving the system itself.

## The central CEF workflow

1. **Discover and register reference repositories.** Record canonical identity, upstream/fork relationships, revisions, intended research role and source status.
2. **Assess source eligibility.** Establish authority, licence and terms, permitted research methods, restrictions and any need for legal review before inspection.
3. **Research and capture evidence.** Inspect approved sources within a defined scope and record reproducible observations, revisions and limitations.
4. **Extract capabilities.** Describe observable outcomes and behaviours in implementation-neutral records, separating evidence from inference and unknowns.
5. **Compare across repositories.** Identify equivalent, overlapping, complementary, conflicting and missing capabilities, with evidence-backed confidence and coverage limits.
6. **Make reuse decisions.** Decide to reuse, adapt, independently implement, defer or reject a capability, recording rationale, constraints, approvals and provenance.
7. **Apply validated findings to owned projects.** Turn approved capability findings into requirements, specifications, implementation work and acceptance tests.
8. **Verify and assure.** Check behaviour, security, provenance, licensing obligations and quality, then assemble evidence for release decisions.

The key traceability chain is:

`reference repository → source assessment → evidence → capability → comparison → reuse decision → requirement/specification → implementation → tests → assurance`

## First case study: Strata Restore Point

The first CEF case study is the Restore Point system being expanded and improved in Strata Studios. The engineering scope includes:

- restore-point lifecycle and metadata;
- full and incremental snapshots;
- comparison and change detection;
- creation, validation and versioning of the `.strata` package format;
- persistence, indexing and retrieval;
- integrity verification and corruption detection;
- restoration, rollback and consistency guarantees;
- interrupted-operation handling and recovery;
- compatibility, schema evolution and migration;
- retention, deletion and failure semantics.

These are capability areas to investigate and specify, not claims that the current Strata implementation already provides them.

The CEF project record is maintained under [projects/strata-restore](projects/strata-restore/README.md). The initial third-party portfolio must contain independently identified and assessed upstream sources relevant to these requirements. The original shortlist is not yet fully recovered; unresolved identities must remain unresolved rather than be guessed.

## Restore Point SDK direction

After the Strata implementation and behavioural contracts have been stabilised, evaluate extraction into a reusable SDK. The historical design proposal included these API operations:

- `createRestorePoint()`
- `listRestorePoints()`
- `getRestorePoint()`
- `restore()`
- `deleteRestorePoint()`
- `compareRestorePoints()`
- `verifyRestorePoint()`

Proposed package boundaries were `@strata/core`, `@strata/format`, `@strata/storage-indexeddb`, `@strata/adapter-strata-studio` and `@strata/testing`. These names and boundaries are provisional. They must be validated against the actual Strata architecture, platform requirements, dependency choices and stable contracts before implementation or publication.

The intended maturity path is **Alpha → Beta → Release Candidate → Stable 1.0**, with each transition supported by compatibility, test, security and assurance evidence.

## Owned projects and third-party references

CEF distinguishes **owned projects** from **third-party reference repositories**.

- **Strata Studios** is the first active implementation case study and, later, the first SDK integration and acceptance environment.
- **Nostalgia IPO Lineage** is a separate owned-project evaluation. It is not a third-party source.
- Third-party upstream repositories and external projects must be separately identified and assessed before research or reuse.
- A user-owned fork is not an independent third-party source and must not be double-counted against its upstream.

## Supporting architecture

Governance, clean-room procedures, provenance, Agent Skills, MCP integration, policy enforcement and multi-agent orchestration support the central discovery-and-reuse workflow. They make the work controlled, repeatable and auditable; they are not the primary product purpose.

CEF supports interactive assistant-driven operation, including ChatGPT with connected tools such as GitHub MCP, single-agent execution and multi-agent orchestration. A deployed agent swarm is not a prerequisite. The same specifications, policies and acceptance contracts should apply across execution modes.

## Security principle

**Instructions are not enforcement.** A skill may declare that research is read-only, but that declaration does not prevent a tool or agent from writing. Security-critical restrictions must be enforced by credentials, tool gateways, operating-system controls, sandboxing or equivalent mechanisms. If a requested profile cannot be enforced and verified, execution must fail closed or be explicitly downgraded with documented approval.

## Initial architecture baseline

See:
- [Capability discovery lifecycle](docs/architecture/overview.md)
- [ADR index](docs/adr/README.md)
- [Governance](GOVERNANCE.md)
- [Roadmap](ROADMAP.md)
- [Specifications](specifications/README.md)
- [Strata Restore Point case study](projects/strata-restore/README.md)
- [Reusable case-study template](templates/capability-engineering-case-study/README.md)
- [Capability extraction skill](skills/capability-extraction/SKILL.md)
- [Article: Design documents, skills and reusable SDKs](docs/articles/design-documents-skills-to-reusable-sdks.md)
- [Skill engineering standard](governance/SKILL-ENGINEERING-STANDARD.md)
- [ChatGPT and GitHub MCP operating model](adapters/chatgpt/github-mcp.md)

## What CEF does not claim

CEF does not itself confer legal permission to copy or implement third-party software. It does not guarantee that an implementation is non-infringing, secure or defect-free. A schema validates structure, not truth or legal entitlement. CEF does not certify code merely because a workflow completed. Legal conclusions, security claims and release claims require evidence and appropriately qualified review.

## Repository status

This repository is an architecture and specification starting point. The discovery, comparison and reuse contracts are drafts until reviewed and validated. Runtime enforcement, adapters, automated schema validation and evaluation suites remain planned work, not represented as already implemented.
