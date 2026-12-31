# Capability Engineering Framework (CEF)

**Status:** Initial architecture and specification baseline  
**Repository:** [andiekobbietks/Capability-Engineering-Framework](https://github.com/andiekobbietks/Capability-Engineering-Framework)

## Purpose

CEF is a harness-independent framework for **multi-repository capability discovery, comparison and responsible engineering reuse**.

Its primary job is to help an engineering team explore multiple existing repositories and forks, discover what capabilities have already been built, understand and compare how those capabilities behave, identify gaps and overlap, and decide what can appropriately be reused or adapted. This is intended to reduce unnecessary reinvention while preserving evidence, provenance, licensing boundaries and engineering quality.

CEF does not assume that every reference repository must be forked. A read-only upstream reference may be sufficient. A fork is created only where it serves a defined engineering purpose and is permitted by the applicable terms. Forking does not grant rights beyond those provided by the upstream licence and other applicable terms.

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

## Owned projects and third-party references

CEF distinguishes **owned pilot projects** from **third-party reference repositories**. Strata Studios and Nostalgia IPO Lineage are owned projects that can be used to validate CEF workflows. They are not to be misclassified as third-party reference forks. Third-party sources must be separately identified and assessed before research or reuse.

## Supporting architecture

Governance, clean-room procedures, provenance, Agent Skills, MCP integration, policy enforcement and multi-agent orchestration support the central discovery-and-reuse workflow. They make the work controlled, repeatable and auditable; they are not the primary product purpose.

CEF supports:
- interactive assistant-driven operation, including ChatGPT with connected tools such as GitHub MCP;
- single-agent execution;
- multi-agent orchestration.

A deployed agent swarm is not a prerequisite. The same specifications, policies and acceptance contracts should apply across execution modes.

## Security principle

**Instructions are not enforcement.** A skill may declare that research is read-only, but that declaration does not prevent a tool or agent from writing. Security-critical restrictions must be enforced by credentials, tool gateways, operating-system controls, sandboxing or equivalent mechanisms. If a requested profile cannot be enforced and verified, execution must fail closed or be explicitly downgraded with documented approval.

## Initial architecture baseline

See:
- [Capability discovery lifecycle](docs/architecture/overview.md)
- [ADR index](docs/adr/README.md)
- [Governance](GOVERNANCE.md)
- [Roadmap](ROADMAP.md)
- [Specifications](specifications/README.md)
- [Skill engineering standard](governance/SKILL-ENGINEERING-STANDARD.md)
- [ChatGPT and GitHub MCP operating model](adapters/chatgpt/github-mcp.md)

## What CEF does not claim

CEF does not itself confer legal permission to copy or implement third-party software. It does not guarantee that an implementation is non-infringing, secure or defect-free. A schema validates structure, not truth or legal entitlement. CEF does not certify code merely because a workflow completed. Legal conclusions, security claims and release claims require evidence and appropriately qualified review.

## Repository status

This repository is an architecture and specification starting point. The new discovery, comparison and reuse contracts are drafts until reviewed and validated. Runtime enforcement, adapters, automated schema validation and evaluation suites remain planned work, not represented as already implemented.
