# Cross-Repository Capability Comparison Specification

**ID:** CEF-SPEC-CMP-001  
**Version:** 0.1.0  
**Status:** Draft

## Purpose

Define evidence-backed comparisons between capability records extracted from multiple registered repositories. A comparison is an analytical artefact, not a claim that two implementations are legally interchangeable or technically identical.

## Comparison classifications

- `equivalent`: materially the same observable outcome and relevant behaviour within the stated scope.
- `overlapping`: shares meaningful behaviour but differs in scope, constraints or outcomes.
- `complementary`: capabilities address connected parts of a workflow and may work together.
- `conflicting`: materially incompatible behaviours, assumptions, interfaces or constraints.
- `distinct`: no meaningful relationship established.
- `not_observed`: available evidence or research coverage is insufficient to determine whether a capability exists.

Do not use `not_observed` as proof of absence. A gap may only be asserted relative to explicit project requirements and documented research coverage.

## Requirements

- Each comparison MUST identify at least two capability records from distinct registered repositories.
- Each input MUST identify its repository record and pinned revision through the capability/evidence trace.
- Each material conclusion MUST cite the compared capability IDs and evidence references.
- The comparison MUST state its dimensions, rationale, confidence and limitations.
- Similarity scores MAY assist triage but MUST NOT independently determine equivalence or reuse.
- Licence compatibility and permission MUST be assessed separately; functional similarity is not a permission basis.
- A reviewer MUST validate comparisons before they inform an implementation baseline.

## Record structure

See `comparison.schema.json`.
