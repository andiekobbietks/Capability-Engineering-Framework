# Capability Engineering Framework (CEF)

**Status:** Initial architecture baseline  
**Repository:** [andiekobbietks/Capability-Engineering-Framework](https://github.com/andiekobbietks/Capability-Engineering-Framework)

CEF is a harness-independent framework for conducting lawful software research, extracting observable capabilities, producing implementation-neutral specifications, implementing independently, and assembling verifiable software-assurance evidence.

CEF supports three execution modes:
1. **Interactive assistant-driven:** a person uses ChatGPT or another assistant as the engineering operator, with connected tools such as GitHub MCP.
2. **Single-agent:** one agent performs governed specialist roles sequentially.
3. **Multi-agent:** an orchestrator delegates bounded work to isolated specialist agents.

A deployed agent swarm is not a prerequisite. The same governed methods, specifications, policies and acceptance contracts apply in every mode.

## Core lifecycle

1. Establish project scope, authority and source eligibility.
2. Research approved sources without modifying them.
3. Record provenance and distinguish observed facts, inferences and unknowns.
4. Extract implementation-neutral capability descriptions.
5. Specify behaviour, interfaces, constraints and acceptance criteria.
6. Independently implement approved specifications.
7. Verify functionality, security, provenance, licensing and quality.
8. Assemble an assurance record and obtain release approval.

## Security principle

**Instructions are not enforcement.** A skill may declare that research is read-only, but that declaration does not prevent a tool or agent from writing. Security-critical restrictions must be enforced by credentials, tool gateways, operating-system controls, sandboxing or equivalent mechanisms. If the requested profile cannot be enforced and verified, execution must fail closed or be explicitly downgraded with documented approval.

## Initial architecture baseline

The initial ADR register contains 36 candidate topics. Twelve foundational ADRs are established here as **Proposed** records for review. Additional topics remain candidates until context, alternatives, consequences and decision authority are documented. Candidate count is not a count of accepted decisions.

See:
- [ADR index](docs/adr/README.md)
- [Governance](GOVERNANCE.md)
- [Roadmap](ROADMAP.md)
- [Architecture overview](docs/architecture/overview.md)
- [Skill engineering standard](governance/SKILL-ENGINEERING-STANDARD.md)
- [ChatGPT and GitHub MCP operating model](adapters/chatgpt/github-mcp.md)

## What CEF does not claim

CEF does not itself confer legal permission to copy or implement third-party software. It does not guarantee that an implementation is non-infringing, secure or defect-free. It does not certify code merely because a workflow completed. Legal conclusions, security claims and release claims require evidence and appropriately qualified review.

## Repository status

This repository is an architecture and governance starting point. Runtime enforcement, adapters, schemas, evaluation suites and SDK tooling are planned work, not represented as already implemented.
