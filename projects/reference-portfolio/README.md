# CEF Third-Party Reference Portfolio

**Status:** Initial candidate inventory; not an approved research portfolio.

This register is deliberately conservative. It records sources that can be traced to prior project work and keeps unresolved leads visible without inventing repository identities or implying approval.

## Confirmed candidate

| CEF ID | Repository | Relationship | Intended research question | Current disposition |
|---|---|---|---|---|
| CEF-REPO-OPENCODE-UPSTREAM | [anomalyco/opencode](https://github.com/anomalyco/opencode) | Third-party upstream of the user's own fork | What reusable capabilities and architectural patterns exist in an open-source coding agent, particularly around tool integration, extensibility and repository automation? | Candidate registered; source assessment on hold |

The user's repository [opencode-deep-research-browser](https://github.com/andiekobbietks/opencode-deep-research-browser) is a user-owned fork of `anomalyco/opencode`. It is not a second third-party reference repository and must not be counted as one. The earlier `andiekobbietks/opencode` repository identity resolves to this renamed fork.

The upstream repository currently reports an MIT licence. The licence file was checked, but this is not a complete legal/terms assessment. The upstream's `dev` branch was pinned at commit `cd109ac1164d2e32a6eafd5cc4da975f5106cef6` for candidate identification. No capability extraction or source-code research has been approved under this record.

## Unresolved reference lead

Earlier project context also refers to a separate reusable engineering-skills repository whose `SKILL.md` was used in a SemVer compliance audit for AgentSON/Kestrel. Its exact GitHub identity and licence were not recovered. It remains an unresolved lead, not a registered repository. Do not guess its name or substitute a similarly named project.

## Portfolio integrity rules

- A candidate is not an approved source.
- A user's own fork is not an independent third-party source.
- Multiple branches or forks of the same upstream are not automatically independent implementations.
- Record upstream ancestry so comparisons do not double-count inherited capabilities.
- Do not inspect source files, run code, scrape, benchmark or retain source-derived artefacts until the source assessment approves the specific method and scope.
- Do not fork every candidate by default. Use a read-only upstream reference unless a defined test requires a fork and the terms permit it.
- A useful portfolio should contain multiple genuinely distinct sources relevant to a stated capability domain, not an arbitrary target count.

## Next portfolio decision

The next intake should identify the exact reusable-skills repository from the earlier AgentSON/Kestrel SemVer work, then select additional independent repositories based on a clearly stated capability domain. Only after that should CEF set a target portfolio size and begin comparative research.
