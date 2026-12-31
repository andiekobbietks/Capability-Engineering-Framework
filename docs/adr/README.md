# Architecture Decision Records

## Status conventions
- **Proposed:** under consideration; not binding.
- **Accepted:** approved by the authorised decision-maker.
- **Rejected:** considered and not selected.
- **Superseded:** replaced by a later ADR.
- **Deprecated:** no longer recommended or applicable.

All initial records are Proposed unless explicitly stated otherwise. This index is a planning baseline, not evidence that 36 decisions have been made.

## Foundational ADRs

| ID | Title | Status |
|---|---|---|
| [CEF-ADR-001](0001-establish-cef.md) | Establish the Capability Engineering Framework | Proposed |
| [CEF-ADR-002](0002-capability-engineering-lifecycle.md) | Capability Engineering Lifecycle | Proposed |
| [CEF-ADR-003](0003-agent-skills-compatibility.md) | Agent Skills Compatibility | Proposed |
| [CEF-ADR-004](0004-agent-roles-and-execution-modes.md) | Agent Roles and Execution Modes | Proposed |
| [CEF-ADR-005](0005-clean-room-engineering.md) | Clean-Room Engineering | Proposed |
| [CEF-ADR-006](0006-third-party-ip-and-licensing.md) | Third-Party IP and Licensing | Proposed |
| [CEF-ADR-007](0007-provenance-and-evidence.md) | Provenance and Evidence Architecture | Proposed |
| [CEF-ADR-008](0008-mandatory-policy-enforcement.md) | Mandatory Policy Enforcement | Proposed |
| [CEF-ADR-009](0009-harness-independent-mcp.md) | Harness-Independent and MCP Architecture | Proposed |
| [CEF-ADR-010](0010-machine-readable-specifications.md) | Machine-Readable Specifications | Proposed |
| [CEF-ADR-011](0011-engineering-assurance-and-evaluation.md) | Engineering Assurance and Evaluation | Proposed |
| [CEF-ADR-012](0012-governance-and-release-authority.md) | Governance and Release Authority | Proposed |

## Additional candidate topics (not yet ADRs)

The following topics are retained as candidates. They should be promoted to individual ADRs only when a concrete decision, alternatives and consequences are ready for review.

13. Agent identity and credential isolation.
14. Execution broker and reference monitor.
15. Network egress and external resource controls.
16. Filesystem isolation and workspace boundaries.
17. Audit logging, evidence integrity and retention.
18. Cross-harness policy conformance.
19. Skill versioning and compatibility.
20. Capability and specification traceability.
21. SDK packaging, distribution and compatibility.
22. Software supply-chain security and release attestation.
23. Human approval and exceptional access.
24. Multi-agent coordination and conflict resolution.
25. Research reproducibility and evidence capture.
26. Untrusted input and prompt-injection isolation.
27. Data classification and information handling.
28. Backup, recovery and rollback.
29. Failure containment and incident response.
30. Internationalisation and jurisdictional compliance.
31. ChatGPT as CEF engineering operator.
32. GitHub MCP integration contract.
33. MCP tool authorisation and permission profiles.
34. Conversational context and decision continuity.
35. Human-in-the-loop engineering approval for interactive operation.
36. MCP operation auditing and verification.

These are not automatically required as 24 separate ADRs. Consolidate overlapping topics where one decision can be stated coherently. In particular, ADR-012 already covers general release authority; candidate 35 should only proceed if interactive approval introduces a distinct architectural decision.
