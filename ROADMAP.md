# Roadmap

This roadmap is provisional and changes require project-owner approval. CEF remains general-purpose. Its first active case study is the Strata Studios Restore Point system, so the initial portfolio and first end-to-end workflow should be driven by Restore Point requirements.

## Phase 0 — Establish the first case study
- [x] Establish repository and initial architecture/governance documentation.
- [x] Reframe CEF around multi-repository capability discovery, comparison and reuse.
- [x] Identify Strata Restore Point as the first active CEF case study and SDK precursor.
- [ ] Review, consolidate and accept foundational ADRs.
- [ ] Recover and verify the original five-project third-party Restore Point research shortlist.
- [ ] Distinguish third-party upstreams, user-owned forks and owned pilot projects.

## Phase 1 — Define Strata Restore Point requirements
- [ ] Inspect the authoritative Strata repository and pin its baseline commit.
- [ ] Inventory current Restore Point implementation, tests, data models, package format and documented behaviour.
- [ ] Create and review project-level `CAPABILITIES.md`, `BEHAVIOURS.md`, `ARCHITECTURE.md`, `DATA-MODELS.md`, `API-CONTRACTS.md`, `TEST-REQUIREMENTS.md` and `ACCEPTANCE.md`.
- [ ] Specify lifecycle, full/incremental snapshots, comparison, `.strata` creation/validation, persistence, integrity, restore/rollback, interrupted/corrupt recovery, compatibility and migration.
- [ ] Define atomicity, consistency, retention, deletion, concurrency and failure semantics.
- [ ] Separate verified current behaviour, required behaviour, proposed design and unknowns.

## Phase 2 — Restore Point reference discovery and assessment
- [ ] Recover the exact original third-party repository shortlist; do not infer repository identities.
- [ ] Register each source with canonical URL, owner, upstream/fork lineage, pinned revision and intended research question.
- [ ] Assess authority, licence, notices, terms, dependencies, permitted research methods and restrictions before source inspection.
- [ ] Ensure forks of the same upstream are not counted as independent implementations.
- [ ] Produce evidence-backed capability inventories from approved sources.
- [ ] Compare equivalent, overlapping, complementary, conflicting and missing capabilities.
- [ ] Record reuse, adaptation, independent implementation, defer or reject decisions.
- [ ] Produce implementation-neutral specifications and source-to-requirement traceability.

## Phase 3 — Improve and validate Strata Restore Point
- [ ] Apply approved findings to Strata's existing architecture rather than blindly transplanting external implementations.
- [ ] Implement the agreed Restore Point lifecycle and `.strata` package behaviour.
- [ ] Verify persistence, indexing, retrieval and integrity.
- [ ] Test interrupted writes, crash recovery, corrupted state, incompatible versions, rollback and deletion.
- [ ] Add migration and compatibility tests.
- [ ] Complete security, provenance, licence and quality reviews.
- [ ] Establish acceptance evidence for the Strata Restore Point system.

## Phase 4 — Extract and stabilise the Restore Point SDK
- [ ] Identify reusable boundaries from the validated Strata implementation.
- [ ] Validate proposed API operations: create, list, get, restore, delete, compare and verify.
- [ ] Validate proposed package boundaries: `@strata/core`, `@strata/format`, `@strata/storage-indexeddb`, `@strata/adapter-strata-studio` and `@strata/testing`.
- [ ] Separate core contracts from storage adapters and Strata-specific integration.
- [ ] Define semantic versioning, compatibility policy, migration guarantees and supported environments.
- [ ] Integrate the SDK back into Strata Studios as its first consumer.
- [ ] Progress Alpha → Beta → Release Candidate → Stable 1.0 using evidence-based exit criteria.

## Phase 5 — Validate CEF beyond the first case study
- [ ] Evaluate Nostalgia IPO Lineage as a separate owned-project retrospective application.
- [ ] Demonstrate CEF on additional, genuinely independent third-party repository sets in other engineering domains.
- [ ] Evaluate whether the workflow reduces duplicated engineering effort and improves decision quality.
- [ ] Keep the core CEF methodology independent of the Restore Point domain.

## Phase 6 — Assurance and enforced execution
- [ ] Add automated JSON Schema validation with positive and negative fixtures.
- [ ] Threat model interactive ChatGPT/GitHub MCP operation.
- [ ] Define and implement a research read-only profile with technical enforcement.
- [ ] Implement policy decision/enforcement points, credential separation and workspace isolation.
- [ ] Add audit integrity, policy conformance and source-boundary tests.
- [ ] Verify implementation independently against approved specifications.

## Phase 7 — Adapters and distribution
- [ ] Define generic MCP and agent-harness adapter contracts.
- [ ] Evaluate ChatGPT, Codex, Gemini CLI and OpenCode execution adapters where relevant.
- [ ] Publish reusable skills, schemas and conformance tests.
- [ ] Define CEF distribution and maintenance policy.

No phase is complete merely because its checklist exists. Completion requires linked implementation and verification evidence. The Restore Point research shortlist and source assessments must be resolved before broad third-party source inspection or reuse.
