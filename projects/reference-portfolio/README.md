# CEF Third-Party Reference Portfolio

**Status:** Five Restore Point candidates registered; source assessments remain on hold. No source-code research or reuse is approved.

## Portfolio purpose

The first portfolio supports the Strata Studios Restore Point case study. Candidates were selected for distinct research questions across change history, snapshots, persistence, versioning, branching and recovery. They are reference candidates, not products to combine or runtime dependencies to install.

CEF remains general-purpose. This is the first domain-specific research portfolio, not a permanent restriction on the framework.

## Recovered Restore Point shortlist

The following five repositories are the original shortlist recovered from the prior project discussion. The capability mapping is a research hypothesis, not a verified finding or an adoption decision.

| CEF record | Upstream repository | Research focus | Intake disposition |
|---|---|---|---|
| CEF-REPO-TRAVELS | [mutativejs/travels](https://github.com/mutativejs/travels) | Patch-based history, undo/redo, archive and persistence semantics | Registered; assessment on hold |
| CEF-REPO-YJS | [yjs/yjs](https://github.com/yjs/yjs) | Document snapshots, version history and undo/redo; collaboration deferred | Registered; assessment on hold |
| CEF-REPO-IDB-VFS | [cttricks/idb-vfs](https://github.com/cttricks/idb-vfs) | IndexedDB persistence, virtual file models, content versioning and restoration | Registered; assessment on hold |
| CEF-REPO-STATEKEEPER | [ersinkoc/StateKeeper](https://github.com/ersinkoc/StateKeeper) | Snapshot, command and patch strategies; pluggable history architecture | Registered; assessment on hold |
| CEF-REPO-SPOR | [emprcl/spor](https://github.com/emprcl/spor) | Project-wide snapshots, history graph, alternate timelines and recovery | Registered; assessment on hold |

### Scope boundaries

- These are five research references for one Strata-native Restore Point capability, not five separate products.
- Yjs collaboration/CRDT behaviour is deferred from the initial Restore Point scope.
- Spor is explicitly a work in progress; its command surface and on-disk format are not declared stable until 1.0.
- No repository is an assumed architectural authority. Findings must be compared against Strata's actual requirements and constraints.
- No repository is currently approved for source-code inspection, execution, benchmarking, copying or reuse.
- No runtime dependency is proposed by this register.
- The research focus column records why each candidate was selected; it does not assert that the candidate's capabilities have been independently verified.

## Clean-room and source-assessment boundary

The current records are preliminary intake assessments. They identify repository ownership, public access, top-level licence metadata and candidate research scope. They do not approve source inspection or execution.

The intended workflow is:

1. Review the applicable licence, repository terms, notices, dependencies, assets and relevant rights.
2. Pin an exact upstream commit and record its provenance.
3. Define and approve permitted research methods and evidence handling.
4. Establish a verified read-only research boundary where feasible. The connected GitHub integration exposes write operations and is not itself a technically enforced read-only boundary.
5. Extract observable behaviours and requirements into implementation-neutral specifications, recording evidence and provenance.
6. Make explicit reuse decisions. Independent implementation requires a neutral specification and a documented clean-room boundary.
7. Verify the resulting Strata implementation against requirements and tests.

A same-person read-and-reimplement workflow should be described as clean-room-oriented, not as a formally segregated clean-room process. Do not claim formal clean-room assurance unless the separation and controls are actually established and evidenced.

## Separate candidate: OpenCode

| CEF ID | Repository | Relationship | Intended research question | Current disposition |
|---|---|---|---|---|
| CEF-REPO-OPENCODE-UPSTREAM | [anomalyco/opencode](https://github.com/anomalyco/opencode) | Third-party upstream of the user's own fork | Coding-agent tool integration, extensibility and repository automation | Candidate registered; assessment on hold; not part of Restore Point shortlist |

The user's repository [opencode-deep-research-browser](https://github.com/andiekobbietks/opencode-deep-research-browser) is a user-owned fork of `anomalyco/opencode`. It is not a second third-party reference repository. OpenCode must not displace any of the five Restore Point references.

## Portfolio integrity rules

- A candidate is not an approved source.
- A user's own fork is not an independent third-party source.
- Multiple branches or forks of the same upstream are not automatically independent implementations.
- Record upstream ancestry so comparisons do not double-count inherited capabilities.
- Do not fork every candidate by default. Use a read-only upstream reference unless a defined test requires a fork and the terms permit it.
- A public repository or permissive top-level licence is not blanket permission for every research method or every file.
- A useful portfolio contains distinct sources relevant to stated capability questions, not an arbitrary collection of popular projects.
