# Capability Engineering Case-Study Template

**Purpose:** A reusable starting point for applying CEF to an owned product or repository where capabilities must be discovered, specified, improved and potentially extracted into a reusable library or SDK.

This is a project template, not the CEF framework itself and not a bundle of every CEF skill. Copy it into a new project repository or use it as the starting structure for a case-study workspace. Keep the canonical procedures in CEF and reference pinned versions of those procedures from each project.

## How to use

1. Create a project-specific workspace from this template.
2. Complete `PROJECT.md` and identify the authoritative owned repository and baseline revision.
3. Define the problem and intended outcomes before selecting external reference repositories.
4. Create a source register. Do not inspect, execute, copy or retain source-derived material until the source assessment permits the specific activity.
5. Inventory the current implementation and write observable behaviour, constraints and failure semantics.
6. Extract capability records from approved evidence, compare them across sources and record explicit reuse decisions.
7. Produce implementation-neutral requirements, architecture decisions and acceptance tests.
8. Improve the owned implementation and verify the result.
9. Consider SDK extraction only after stable contracts and a working, tested implementation exist.
10. Preserve traceability from each source observation to each decision, requirement, implementation change and test.

## Suggested project structure

```text
case-study/
├── PROJECT.md
├── README.md
├── DESIGN.md
├── CAPABILITIES.md
├── BEHAVIOURS.md
├── ARCHITECTURE.md
├── DATA-MODELS.md
├── API-CONTRACTS.md
├── TEST-REQUIREMENTS.md
├── ACCEPTANCE.md
├── decisions/
│   └── README.md
├── sources/
│   ├── register/
│   ├── assessments/
│   └── evidence/
├── comparisons/
├── specifications/
├── implementation/
└── assurance/
```

Create only the files needed for the case study. Empty folders may be omitted until used.

## Document responsibilities

| Artefact | Responsibility |
|---|---|
| `PROJECT.md` | Problem, owner, scope, stakeholders, constraints and success measures |
| `DESIGN.md` | Current and intended system design, boundaries, principles and important design constraints |
| `CAPABILITIES.md` | Capability inventory, status, evidence and gaps |
| `BEHAVIOURS.md` | Observable behaviour, preconditions, postconditions and failure semantics |
| `ARCHITECTURE.md` | Components, dependencies, interfaces and data/control flows |
| `DATA-MODELS.md` | Entities, schemas, identifiers, persistence and versioning |
| `API-CONTRACTS.md` | Public and internal interfaces, invariants and compatibility |
| `TEST-REQUIREMENTS.md` | Verification strategy, scenarios and quality attributes |
| `ACCEPTANCE.md` | Measurable completion and release criteria |
| `decisions/` | Decision records and rationale |
| `sources/` | Repository register, source assessments and permitted evidence |
| `comparisons/` | Cross-source capability comparisons |
| `specifications/` | Implementation-neutral requirements and contracts |
| `assurance/` | Test results, reviews, provenance and release evidence |

## Traceability requirement

Maintain this chain wherever applicable:

`source → source assessment → evidence → capability → comparison → reuse decision → requirement → design decision → implementation → test → assurance`

For capabilities originating from the owned system rather than external research, record that origin explicitly. Never invent source evidence to fill a gap.

## SDK extraction gate

Do not extract an SDK merely because a feature has been implemented once. Require:

- stable and documented behavioural contracts;
- clear separation between domain logic and product-specific adapters;
- explicit storage and platform boundaries;
- deterministic tests, including failure and recovery paths;
- compatibility and migration policy;
- dependency and licence review;
- at least one real integration in the originating product;
- a documented versioning and support policy.

## Relationship to CEF skills

Use the canonical CEF procedures for source intake, source assessment, capability extraction, comparison, reuse decisions, clean-room implementation planning, verification and SDK boundary assessment. A project may add domain-specific skills, but should not fork the general procedure casually. Record the CEF procedure version or commit used so the work is reproducible.

## Status discipline

Label statements as verified, inferred, proposed or unknown. A completed template is not evidence that the project is secure, legally cleared, independently implemented or release-ready.
