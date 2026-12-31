---
name: capability-extraction
description: Extract evidence-backed, implementation-neutral capabilities and behavioural contracts from an approved repository or owned system. Use after source scope and permitted methods have been established.
---

# Capability Extraction Skill

## Purpose

Turn an approved system or repository investigation into a traceable capability inventory and implementation-neutral behavioural description. This skill is a repeatable procedure, not a security boundary or permission grant.

## Preconditions

- Identify whether the target is an owned repository, third-party upstream or fork.
- Pin the repository identity and revision.
- For third-party sources, confirm that the source assessment permits the intended inspection method.
- Confirm the scope, prohibited actions and evidence-retention rules.
- If permissions or boundaries are unclear, stop and request clarification.

## Procedure

1. **Establish context**
   - Record repository URL, owner, revision, upstream/fork lineage and investigation date.
   - State the engineering question and scope.
2. **Map the system**
   - Identify entry points, components, data models, interfaces, persistence and external dependencies within the approved scope.
   - Record unknowns rather than filling gaps with assumptions.
3. **Identify capabilities**
   - Describe each capability as an observable outcome, not as a file, class or framework name.
   - Give it a stable identifier.
   - Separate user-visible behaviour, internal capability and operational capability.
4. **Capture behaviour**
   - Record triggers, preconditions, inputs, outputs, state transitions, invariants, errors and failure/recovery behaviour.
   - Include concurrency, idempotency, consistency and compatibility where relevant.
5. **Attach evidence**
   - Link each claim to a permitted source location, test, documentation section or observed result.
   - Record revision and evidence type.
   - Distinguish direct evidence, inference and unknowns.
6. **Assess quality**
   - Record limitations, missing tests, security implications, dependencies and operational assumptions.
   - Do not infer quality or reliability from feature presence alone.
7. **Normalise**
   - Rewrite the capability in implementation-neutral language.
   - Keep implementation notes separately so different approaches can be compared fairly.
8. **Review**
   - Check for duplicates, vague outcomes, unsupported claims and conflation of desired and existing behaviour.
   - Request independent review for high-impact capabilities.
9. **Publish outputs**
   - Update `CAPABILITIES.md` and `BEHAVIOURS.md`.
   - Preserve source/evidence links and status labels.
   - Record unresolved questions and coverage limits.

## Required capability record

Each record should contain:
- stable capability ID and concise name;
- intended outcome and observable behaviour;
- source system and pinned revision;
- evidence references;
- preconditions, inputs, outputs and state effects;
- failure and recovery semantics, where applicable;
- dependencies and constraints;
- status: verified, inferred, proposed or unknown;
- confidence and coverage limitations;
- reviewer and review status.

## Rules

- Do not copy implementation code as a shortcut for capability description.
- Do not treat a fork as an independent source from its upstream.
- Do not present a proposed design as existing behaviour.
- Do not claim that a source is legally cleared merely because a licence file exists.
- Do not execute code unless the source assessment explicitly permits execution.
- Do not claim clean-room independence merely because the output is implementation-neutral.
- Stop if the task exceeds the approved source scope.

## Completion criteria

The inventory is complete for the declared scope when every claimed capability has traceable evidence or is explicitly marked inferred/unknown, duplicates have been reviewed, coverage limitations are recorded, and a reviewer can follow the evidence-to-capability chain.
