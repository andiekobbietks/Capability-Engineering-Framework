# Roadmap

This roadmap is provisional and changes require project-owner approval. The priority order reflects CEF's primary purpose: discover existing capabilities across multiple repositories, compare them, and make defensible reuse decisions before building.

## Phase 0 — Correct the product centre
- [x] Establish repository and initial architecture/governance documentation.
- [x] Reframe CEF around multi-repository capability discovery, comparison and reuse.
- [ ] Review, consolidate and accept foundational ADRs.
- [ ] Confirm the initial third-party reference-repository set and distinguish it from owned pilot projects.

## Phase 1 — Multi-repository discovery contracts
- [ ] Review source repository register schema and example.
- [ ] Review capability extraction and evidence/provenance contracts.
- [ ] Review cross-repository capability comparison schema and example.
- [ ] Review capability reuse decision schema and example.
- [ ] Define repository identity, upstream/fork relationships, revision pinning and coverage boundaries.
- [ ] Define duplicate/overlap, equivalence, complementarity, conflict and gap classifications.
- [ ] Define capability confidence, evidence sufficiency and reviewer acceptance criteria.

## Phase 2 — Working discovery and comparison workflow
- [ ] Build a repository intake and source-assessment workflow.
- [ ] Run a controlled discovery exercise across multiple approved third-party repositories.
- [ ] Produce capability inventories with evidence references and revision pins.
- [ ] Produce a cross-repository comparison matrix and gap analysis.
- [ ] Record reuse/adapt/independent-build/defer/reject decisions.
- [ ] Demonstrate traceability from source repositories through decisions to project requirements.

## Phase 3 — Owned-project validation
- [ ] Use Strata Studios as an owned-project prospective CEF application.
- [ ] Use Nostalgia IPO Lineage as an owned-project retrospective CEF evaluation.
- [ ] Keep owned-project evidence and third-party source evidence clearly distinguished.
- [ ] Evaluate whether the workflow reduces duplicated engineering effort and improves decision quality.

## Phase 4 — Assurance and enforced execution
- [ ] Add automated JSON Schema validation with positive and negative fixtures.
- [ ] Threat model interactive ChatGPT/GitHub MCP operation.
- [ ] Define and implement a research read-only profile with technical enforcement.
- [ ] Implement policy decision/enforcement points, credential separation and workspace isolation.
- [ ] Add audit integrity, policy conformance and source-boundary tests.
- [ ] Verify implementation independently against approved specifications.

## Phase 5 — Adapters and distribution
- [ ] Define generic MCP and agent-harness adapter contracts.
- [ ] Evaluate ChatGPT, Codex, Gemini CLI and OpenCode execution adapters.
- [ ] Publish reusable skills, schemas and conformance tests.
- [ ] Define SDK packaging, compatibility and release policy.

No phase is complete merely because its checklist exists. Completion requires linked implementation and verification evidence. Do not begin broad implementation before the reference-repository set and discovery contracts are reviewed.
