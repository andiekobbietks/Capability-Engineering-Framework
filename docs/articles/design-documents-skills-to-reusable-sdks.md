# From Design Documents and Skills to Reusable SDKs: A Repeatable Capability-Engineering Method

## The problem: solving the same engineering problem repeatedly

When a product grows a substantial capability, the implementation often contains knowledge that could be reused elsewhere. The challenge is not simply extracting files into a package. The challenge is discovering what the capability actually does, identifying its invariants and failure behaviour, separating product-specific assumptions from reusable logic, and proving that the extracted interface remains reliable.

The Strata Studios Restore Point work illustrates this problem. The immediate goal is to improve a working restore-point system inside Strata. A reusable SDK may follow, but only after the behaviour and architecture have been understood and validated.

This suggests a repeatable method: use design documents to describe the system and its contracts, and procedural skills to carry out the investigation and engineering work consistently.

## Design documents and skills have different jobs

A design document and a skill should not be treated as interchangeable.

A **design document** describes the system or the intended result. It records context, goals, boundaries, components, data, interfaces, invariants, trade-offs, failure semantics and open questions. It answers: *what is being designed, why, and under which constraints?*

A **skill** encodes a repeatable procedure. It defines when to use the procedure, prerequisites, inputs, ordered steps, decision points, outputs, stop conditions and completion criteria. It answers: *how should this class of work be carried out?*

The design document is not automatically executable. The skill is not automatically authoritative about the product's architecture. The two work together: the skill guides the process, while the design documents capture the resulting knowledge and decisions.

## What is being extracted?

A design-system extraction workflow identifies visual tokens, components, patterns and usage guidance. A capability-engineering workflow extracts a different object:

- **Capabilities:** outcomes a system can provide.
- **Behaviours:** observable responses, state transitions and failure semantics.
- **Contracts:** preconditions, postconditions, invariants and interface expectations.
- **Architecture patterns:** responsibilities, boundaries and relationships between components.
- **Data models:** entities, schemas, identifiers, persistence and versioning.
- **Operational properties:** recovery, observability, retention, migration and compatibility.
- **Evidence:** the implementation, tests and documentation that support each claim.

This is the material from which implementation-neutral specifications and, eventually, reusable SDK boundaries can be derived.

## A repeatable workflow

1. **Define the engineering problem.** Record the owned product, current behaviour, desired outcomes, constraints and acceptance measures.
2. **Register reference repositories.** Identify upstream ownership, fork lineage, pinned revisions and the questions each source may help answer.
3. **Assess source eligibility.** Review licences, notices, terms and permitted methods before inspecting or executing third-party code. A skill cannot grant permission or enforce read-only access.
4. **Extract capabilities.** Describe outcomes and behaviour, attach evidence and distinguish verified facts from inference and unknowns.
5. **Compare approaches.** Identify equivalence, overlap, complementarity, conflict and gaps across genuinely distinct sources.
6. **Make explicit reuse decisions.** Choose reuse, adaptation, independent implementation, deferral or rejection, with rationale and provenance.
7. **Write design and behavioural contracts.** Produce implementation-neutral requirements, data models, API contracts, architecture decisions and test requirements.
8. **Improve the owned system.** Apply the approved findings within the product's existing architecture and validate them with tests.
9. **Evaluate SDK boundaries.** Extract only stable, cohesive behaviour. Keep domain logic separate from product adapters, storage adapters and platform-specific integrations.
10. **Verify and release.** Test compatibility, failure handling, security, migration and integration. Publish only with an explicit versioning and support policy.

The traceability chain is:

`reference source → assessment → evidence → capability → comparison → reuse decision → requirement → design → implementation → test → assurance`

## Why this is not simply a collection of skills

A repository full of `SKILL.md` files can become difficult to maintain if every project copies every procedure. It also risks treating instructions as if they were technical controls.

A better separation is:

- **CEF framework repository:** owns the general methodology, schemas, governance and canonical skills.
- **Case-study template repository:** provides a clean starting structure for a new capability-engineering project.
- **Project repository:** contains that project's design documents, capability inventory, source assessments, decisions, implementation and assurance evidence.
- **Product or SDK repository:** contains the actual implementation and release artefacts.

Project-specific skills should be added only when they encode a genuinely reusable procedure. They should reference the canonical CEF procedures rather than silently forking them.

For higher-risk work, procedural instructions must be backed by technical controls such as credential separation, restricted tool access, isolated workspaces and auditable enforcement. A `SKILL.md` is guidance, not a sandbox or permission system.

## Applying the method to Strata Restore Point

The first case study begins with the existing Restore Point system, not with a speculative SDK. The investigation should establish its current lifecycle, snapshot model, package format, persistence, integrity checks, comparison behaviour, restore and rollback semantics, interruption handling, compatibility and migration requirements.

The resulting design and behavioural contracts can then guide improvements to Strata. Once the implementation has stable boundaries and tests, candidate SDK operations and package boundaries can be evaluated. Strata remains the first integration and acceptance environment.

This sequence reduces the risk of extracting an attractive but unstable abstraction that does not reflect real product needs.

## Making the process repeatable across a stack

The method can be applied to each owned product or engineering problem. A standard project template supplies the document structure; canonical skills encode the procedures; schemas make records consistent; and evidence links preserve traceability.

Over time, this creates a library of repeatable engineering procedures rather than a pile of copied instructions. Each new case study can call on the same source-assessment, capability-extraction, comparison, reuse-decision, clean-room planning, verification and SDK-assessment procedures, while keeping its own domain design and evidence.

The result is a practical bridge between research and implementation: learn from existing systems without blindly copying them, improve the product that needs the capability, and extract reusable software only when the evidence supports doing so.
