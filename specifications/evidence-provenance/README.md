# Evidence and Provenance Specification

**Specification ID:** CEF-SPEC-EVD-001  
**Version:** 0.1.0  
**Status:** Draft for review  
**Schema:** evidence.schema.json  
**Example:** example-evidence.json

## 1. Purpose
Define a structured record for evidence used to support capability claims, source assessments, design decisions, implementation traceability and assurance results.

Evidence records describe what was collected and how. They do not automatically establish that a claim is true, lawful to use, complete or independently verified.

## 2. Evidence classes
- **direct_observation:** behaviour directly observed through an approved interaction.
- **source_artifact:** approved source file, document, API description or repository metadata.
- **test_result:** output from a reproducible test or evaluation.
- **runtime_record:** logs, traces or telemetry collected with appropriate authority.
- **human_attestation:** a named reviewer's documented assessment.
- **external_reference:** third-party standard, public document or authoritative source.
- **derived_analysis:** analysis derived from other evidence; input records must be linked.

## 3. Required controls
1. Every evidence record MUST have a stable ID, class, origin, collection method, collection time and collector identity or accountable role.
2. Repository evidence MUST identify repository URL, revision/commit and path or stable location where available.
3. A record MUST distinguish original evidence from summaries, interpretations and derived analysis.
4. A cryptographic digest SHOULD be recorded for files or immutable payloads where feasible. The algorithm and canonicalisation method MUST be stated.
5. A digest supports integrity comparison; it does not prove source authenticity, authorship, correctness or legal entitlement.
6. Sensitive data MUST be minimised, classified and handled under approved retention and access policy.
7. Evidence MUST NOT be altered in place after acceptance. Corrections create a superseding record linked to the prior record.
8. Contradictory evidence MUST be retained and linked, not silently discarded.
9. Access restrictions and licence/usage conditions MUST travel with the record.
10. Each record MUST identify limitations and transformations applied.

## 4. Claim relationship
Claims are separate from evidence. A claim or capability record references evidence IDs and states whether the relationship is direct support, partial support, contradiction or contextual relevance. A reviewer decides whether evidence is sufficient for the intended claim.

## 5. Confidence
Use low, moderate or high with rationale. Confidence is claim-specific. Do not calculate it from source count alone. High confidence requires direct or independently corroborated evidence, repeatability where applicable, and no unresolved material contradiction.

## 6. Integrity and retention
Implementations SHOULD use append-only event records or tamper-evident storage for accepted evidence. Record digest algorithm, digest value, timestamp source and storage reference. Retention, deletion and legal hold must be set by project policy and applicable law. Do not promise immutability unless storage design and permissions enforce it.

## 7. Acceptance
A provenance package is acceptable when evidence IDs resolve, required metadata validates, source revisions are pinned, digests verify where present, transformations are declared, contradictions and gaps are visible, and access/retention conditions are recorded.

## 8. Limitations
This is not a chain-of-custody certification, legal opinion or proof that evidence is admissible in any proceeding. Projects involving litigation, regulated records or sensitive data require specialist controls and advice.
