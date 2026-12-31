# CEF Clean-Room Source Assessment Procedure

**Procedure ID:** CEF-PROC-CR-001  
**Version:** 0.1.0  
**Status:** Draft for review  
**Applies to:** Third-party repositories, packages, APIs, documentation, binaries, services and other materials proposed for capability research.

## 1. Purpose
Provide a controlled decision process before a CEF project inspects or uses third-party material. The procedure identifies source eligibility, legal and contractual constraints, permitted research methods, evidence handling, separation requirements and stop conditions.

This is a governance procedure, not legal advice. It does not establish that reverse engineering, interoperability analysis, scraping, decompilation, testing or independent implementation is lawful in a particular jurisdiction or under particular terms.

## 2. Mandatory rule
**No source inspection begins until a source assessment is recorded and approved.** If ownership, authority, licence, contractual terms or permitted methods are materially unclear, place the source on hold pending clarification or competent legal review.

A public URL is not, by itself, permission to copy, modify, scrape, reverse engineer or reuse material.

## 3. Roles
- **Project owner:** approves project scope and accepts residual operational risk.
- **Source assessor:** gathers source identity and terms using permitted means.
- **Legal reviewer:** reviews legal questions outside the assessor's competence.
- **Research operator:** performs only approved research activities.
- **Specification reviewer:** checks that capability records contain permitted, implementation-neutral descriptions.
- **Implementation lead:** receives only approved specifications and materials authorised for implementation use.

Roles may be combined in a small project only where risk is documented. For higher-risk work, independent review and access separation are expected.

## 4. Assessment stages

### Stage A: Identify the source
Record source ID and canonical URL/location; owner or maintainer if known; product/repository name and version/revision; source type and delivery method; discovery date and method; access requirements; intended project and capability scope. Do not bypass access controls or use credentials without authority.

### Stage B: Establish authority and terms
Collect and assess, as applicable: copyright and ownership notices; repository licence file and exact licence version; package metadata and transitive dependency licences; terms of service, acceptable-use policy and API terms; contribution, evaluation, research or enterprise agreements; patents, trademarks, database rights and attribution requirements where relevant; third-party assets; jurisdiction and privacy/data-protection constraints.

Record missing, conflicting or ambiguous terms. Do not assume a repository-level licence covers every file, dependency, dataset, brand asset or hosted service.

### Stage C: Determine permitted research methods
For each proposed method, record one of: **permitted on available evidence**, **permitted subject to conditions**, **prohibited**, or **unclear / legal review required**.

Assess separately: reading source files, running software, interacting with a public service, API use, automated testing, benchmarking, scraping, reverse engineering, decompilation, disassembly, copying snippets, retaining screenshots, retaining logs and redistributing derived artefacts.

Do not treat general permission to access a service as permission for every testing or extraction method.

### Stage D: Define the clean-room boundary
The assessment MUST state:
1. people or agent identities permitted to inspect the source;
2. workspaces, repositories and credentials that may be used;
3. evidence that may be retained and for how long;
4. content prohibited from entering capability specifications;
5. artefacts that may be passed to implementers;
6. whether implementers may access the source independently;
7. how questions and clarifications cross the boundary;
8. how exceptions are approved and recorded.

For a strict clean-room model, implementers should not access restricted source materials and should work from independently reviewed specifications. A different model requires documented rationale and legal review where appropriate.

### Stage E: Approve the execution profile
Define source read permissions and credential scope; allowed network destinations and methods; permitted tools and commands; workspace mount and write boundaries; evidence output location; logging and retention controls; prohibited actions; and escalation/shutdown conditions.

A policy profile is effective only when enforced by the execution environment or trusted authorisation layer. A SKILL.md instruction, prompt, metadata field or operator promise is not enforcement.

If a mandatory control cannot be enforced, the workflow MUST NOT claim the corresponding security profile. Stop or use a lower-risk, explicitly approved alternative.

### Stage F: Conduct and record research
Stay within approved scope and methods. Record source revision and collection context. Capture evidence using the evidence/provenance schema. Separate direct observation from interpretation and hypothesis. Avoid copying source code or distinctive expressive text into notes. Record unexpected access, sensitive data, conflicting terms or prohibited content as an incident and stop the affected activity. Do not expand scope by implication.

### Stage G: Review and disposition
The source assessment must receive one disposition:
- **approved:** defined scope and methods may proceed;
- **approved_with_conditions:** proceed only within listed conditions;
- **on_hold:** clarification or review required;
- **rejected:** source or proposed method is not approved;
- **expired:** approval period ended or material conditions changed.

Approval identifies approver, date, scope, conditions, expiry/review trigger and linked evidence. Reassess when source revision, licence, terms, project purpose, jurisdiction or method materially changes.

## 5. Stop conditions
Stop the affected activity immediately if authority to access or test is withdrawn or uncertain; a licence or term conflicts with the approved plan; credentials, secrets or personal data are unexpectedly exposed; access controls would need to be bypassed; activity exceeds approved scope or rate limits; additional contractual acceptance is demanded; source material crosses a prohibited implementation boundary; the runtime cannot enforce a mandatory permission boundary; or a material legal question emerges.

Preserve only minimum incident metadata permitted by policy. Do not redistribute exposed secrets or restricted content. Escalate to the project owner and legal/security reviewer as appropriate.

## 6. Output artefacts
Each assessment produces a source assessment record; source inventory and revision pin; terms/licence evidence references; permitted-methods matrix; clean-room boundary and role/access plan; execution profile and enforcement evidence; risk register and unresolved questions; approval decision and review/expiry date; and evidence retention/disposal instructions.

## 7. Acceptance checklist
A source assessment is complete only when source identity and revision are unambiguous; access authority is documented; applicable licence and terms have been located or their absence recorded; proposed methods are individually classified; third-party and dependency rights are considered; clean-room boundaries are documented; execution controls map to actual enforcement mechanisms; unresolved questions have an owner and disposition; and approval is recorded before research begins.

## 8. Legal and assurance limitations
A source assessment is a structured risk-control record, not a legal opinion. Copyright exceptions, interoperability provisions, database rights, contract enforceability, trade secrets, patents and other issues vary by jurisdiction and facts. Obtain qualified legal advice where the assessment cannot confidently resolve a material issue.

Passing this procedure does not certify that an implementation is non-infringing. A later implementation review must independently examine provenance, similarity risks, licence obligations and the actual development process.
