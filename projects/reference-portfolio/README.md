# CEF Third-Party Reference Portfolio

**Status:** Candidate inventory. No Restore Point source portfolio has yet been approved.

## Portfolio purpose

The first portfolio is intended to support the Strata Studios Restore Point case study. Candidate repositories should be selected for concrete relevance to snapshot and backup lifecycle, state capture, content-addressed storage, persistence/indexing, integrity, restore/rollback, package formats, crash recovery, compatibility or migration.

CEF remains general-purpose. This is the first domain-specific research portfolio, not a permanent restriction on the framework.

## Restore Point shortlist recovery status

Prior project context refers to **“the five Strata restore-point projects”** and to an already identified set of upstream repositories. However, the exact repository names, owners, URLs and capability assignments were not preserved in the retrievable record.

Consequently:
- the original shortlist is **unresolved**, not empty;
- no substitute repositories are being represented as the original targets;
- no target count beyond the recovered reference to five is being assumed as a selection requirement;
- repository identities must be confirmed before registering or assessing them.

## Separate candidate: OpenCode

| CEF ID | Repository | Relationship | Intended research question | Current disposition |
|---|---|---|---|---|
| CEF-REPO-OPENCODE-UPSTREAM | [anomalyco/opencode](https://github.com/anomalyco/opencode) | Third-party upstream of the user's own fork | Coding-agent tool integration, extensibility and repository automation | Candidate registered; assessment on hold; not part of the Restore Point shortlist |

The user's repository [opencode-deep-research-browser](https://github.com/andiekobbietks/opencode-deep-research-browser) is a user-owned fork of `anomalyco/opencode`. It is not a second third-party reference repository. The upstream's MIT licence was identified, but that is not a complete legal/terms assessment. No capability extraction or source-code research has been approved under the existing assessment.

OpenCode may remain a separate future CEF example for developer tooling. It must not displace the Restore Point research portfolio or be presented as one of its five targets.

## Other unresolved lead

Earlier project context also refers to a separate reusable engineering-skills repository whose `SKILL.md` was used in a SemVer compliance audit for AgentSON/Kestrel. Its exact GitHub identity and licence were not recovered. It remains a separate unresolved lead, not a Restore Point source and not a registered repository. Do not guess its name.

## Portfolio integrity rules

- A candidate is not an approved source.
- A user's own fork is not an independent third-party source.
- Multiple branches or forks of the same upstream are not automatically independent implementations.
- Record upstream ancestry so comparisons do not double-count inherited capabilities.
- Do not inspect source files, run code, scrape, benchmark or retain source-derived artefacts until the source assessment approves the specific method and scope.
- Do not fork every candidate by default. Use a read-only upstream reference unless a defined test requires a fork and the terms permit it.
- A useful portfolio contains genuinely distinct sources relevant to stated capability questions, not an arbitrary collection of popular projects.
