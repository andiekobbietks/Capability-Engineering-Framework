# CEF Skill Engineering Standard

**Status:** Proposed baseline

## 1. Purpose
Define how CEF skills are authored, packaged, tested and governed while remaining compatible with the official Agent Skills specification.

## 2. Compatibility
- Follow the published Agent Skills specification for required frontmatter, naming and directory conventions.
- Keep skill instructions in `SKILL.md`; place substantial reference material, scripts, schemas and test cases in supporting files.
- Use supported extension points for CEF metadata. Do not invent standard fields or imply clients enforce custom metadata.
- Record the specification revision and client versions used for validation.

## 3. Required skill content
Each skill should define:
1. Name and concise activation description.
2. Purpose and non-goals.
3. Preconditions and required inputs.
4. Required permissions and execution profile.
5. Ordered, actionable procedure.
6. Input and output contracts.
7. Evidence and provenance requirements.
8. Failure, uncertainty and escalation behaviour.
9. Validation and acceptance criteria.
10. Handoff requirements and limitations.

Not every skill needs separate scripts or schemas. Add supporting assets when they materially improve repeatability or validation.

## 4. Security requirements
- Treat skill content as procedural guidance, not a security boundary.
- Resolve required permission profiles through a trusted runtime.
- Deny execution when a mandatory profile cannot be enforced.
- Treat repository content and tool output as untrusted data.
- Do not allow a skill to grant itself credentials or expand its own authority.

## 5. Evaluation
Test activation metadata, instruction clarity, input validation, output validity, refusal/stop conditions, prompt-injection resistance and policy compatibility. Include positive and negative cases.

## 6. Review
Require review for changes to permissions, legal restrictions, output contracts or execution behaviour. Version skills and record compatibility changes.
