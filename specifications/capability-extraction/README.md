# Capability Extraction Specification

**Specification ID:** CEF-SPEC-CAP-001  
**Version:** 0.1.0  
**Status:** Draft for review  
**Schema:** capability.schema.json  
**Example:** example-capability.json

## 1. Purpose
Define a repeatable, implementation-neutral representation of capabilities observed in an approved software source. A capability record describes externally observable outcomes and behaviour, not copied source code or an assumed internal design.

## 2. Normative language
The terms **MUST**, **MUST NOT**, **SHOULD**, **SHOULD NOT** and **MAY** express requirement levels. MUST requirements are mandatory for a conforming CEF workflow.

## 3. Core concepts
- **System:** source product, service or repository under assessment.
- **Capability:** user- or system-observable ability that produces a meaningful outcome.
- **Behaviour:** observable response or state transition within a capability.
- **Actor:** human, external system or automated process interacting with the system.
- **Precondition / postcondition:** conditions before / after successful completion.
- **Constraint:** boundary or limitation supported by evidence.
- **Assumption:** unverified proposition explicitly marked as such.
- **Evidence link:** reference to evidence records supporting a claim.

A capability is not a feature label alone. It should express an outcome, actor/context and observable result.

## 4. Extraction rules
1. Research MUST be authorised under a source assessment and execution profile before inspection begins.
2. Record observable behaviour separately from inferred architecture.
3. Every material factual claim MUST link to evidence or be marked as an assumption, hypothesis or unknown.
4. Do not copy source code, comments, documentation passages or distinctive expressive text into a capability record unless the source assessment explicitly permits that use and the record has been reviewed.
5. Prefer concise paraphrase of functional behaviour. Preserve exact terminology only when necessary and permitted.
6. Record negative findings and coverage gaps. Absence of observed behaviour is not proof that a capability does not exist.
7. A capability MUST have a stable identifier within its project and a lifecycle status.
8. Requirements intended for independent implementation MUST be stated without prescribing a source's internal structure unless independently justified.

## 5. Required record structure
| Field | Requirement | Meaning |
|---|---|---|
| id | MUST | Stable capability identifier |
| title | MUST | Short outcome-oriented title |
| summary | MUST | Concise functional description |
| status | MUST | draft, observed, validated, disputed, deprecated |
| actors | MUST | One or more actors |
| behaviours | MUST | Observable behaviours and outcomes |
| evidence_refs | MUST | Evidence IDs; may be empty only while draft |
| assumptions | SHOULD | Explicitly unverified propositions |
| constraints | SHOULD | Observed limits and operating conditions |
| dependencies | SHOULD | Related capabilities or external dependencies |
| non_goals | SHOULD | Similar-looking behaviour outside scope |
| confidence | MUST | Evidence-based rating and rationale |
| source_assessment_id | MUST | Approved source assessment reference |
| specification_version | MUST | Version of this specification |

## 6. Confidence model
Use low, moderate or high, with a written rationale. Confidence is about support for the specific claim, not general confidence in the source. High confidence requires direct, repeatable observation or multiple independent corroborating records. Confidence MUST NOT be inferred from mention count alone.

## 7. Lifecycle
- **draft:** incomplete extraction; not an implementation contract.
- **observed:** behaviour recorded with supporting evidence.
- **validated:** evidence and wording reviewed against acceptance criteria.
- **disputed:** material evidence conflicts or interpretation is contested.
- **deprecated:** superseded or intentionally removed from scope.

Only validated capabilities may be promoted into an implementation baseline. Promotion requires reviewer identity, date and rationale in the project traceability record.

## 8. Validation and acceptance
A capability set is acceptable when all records validate; identifiers are unique; material claims resolve to evidence; assumptions and unknowns are explicit; the source assessment is approved and current; coverage boundaries are recorded; restricted source expression has not been copied; and a reviewer has approved the baseline.

## 9. Limitations
This is a technical governance artefact, not legal advice or a determination that any particular reverse engineering, interoperability, observation or implementation activity is lawful. Apply the source assessment procedure and obtain competent legal review where needed.
