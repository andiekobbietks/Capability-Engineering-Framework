# Strata Restore Point: Implementation Baseline

**Assessment type:** Repository-level code and documentation inspection  
**Subject repository:** [andiekobbietks/Strata_Studios](https://github.com/andiekobbietks/Strata_Studios)  
**Default branch:** `main`  
**Inspected commit:** [`8ef45b46f3fa6c65a97cf10fc73a5c2fd920b4a4`](https://github.com/andiekobbietks/Strata_Studios/commit/8ef45b46f3fa6c65a97cf10fc73a5c2fd920b4a4)  
**Assessment status:** Initial baseline recorded; not a complete code audit, runtime validation or security review.

## 1. Executive finding

Restore Point is not a blank-slate feature. Strata already contains a substantial local-first implementation with:

- workspace snapshots spanning brand bundles, custom brands, preferences, TM3 metadata, client approvals and citations;
- browser persistence using IndexedDB with a localStorage fallback and legacy migration;
- manually created local restore points with a bounded retention count;
- portable ZIP-based `.strata` export and import;
- a manifest and documented archive layout;
- snapshot comparison for selected brand, layer, TM3, approval and citation changes;
- UI operations to create, restore, delete, compare, trim, export and import restore points.

The next engineering task is therefore **not to build Restore Point from scratch**. It is to establish behavioural and failure guarantees, identify gaps, and improve the existing Strata-native implementation. External references should be researched only where a real gap or design question remains.

## 2. Inspected implementation surfaces

| Area | Repository path | Observed responsibility |
|---|---|---|
| Workspace and archive model | `src/utils/strataPackageFormat.ts` | Snapshot types, `.strata` manifest, ZIP packing/unpacking, localStorage serialization |
| Browser persistence | `src/utils/strataIndexedDb.ts` | IndexedDB database/store, workspace and restore-point keys, quota estimate, fallback, legacy migration, retention cap |
| Change comparison | `src/utils/strataDiffEngine.ts` | Pure snapshot comparison for selected brand/layer/transform/TM3/approval/citation attributes |
| Restore UI | `src/components/RestorePointModal.tsx` | Create, compare, restore, delete, trim, export and import interactions |
| Application orchestration | `src/App.tsx` | Snapshot construction, hydration, debounced workspace auto-save, restore handlers and import/export integration |
| Existing tests | `src/utils/strataStorage.test.ts` | Storage-size formatting and accounting, plus workspace URL synchronisation tests |

This inventory is based on the inspected commit. It is not a guarantee that no other modules influence persistence, state hydration or restore behaviour.

## 3. Current capability inventory

Status terms: **Present** means a code path is visible in the inspected revision. It does not mean the capability has passed runtime or resilience testing. **Partial** means some support exists but important semantics remain unverified or incomplete. **Unknown** means the inspected material does not establish the behaviour.

| Capability | Baseline status | Evidence / qualification |
|---|---|---|
| Whole-workspace snapshot model | Present | `StrataWorkspaceSnapshot` contains preferences, custom brands, bundles, TM3, approvals and citations. |
| Manual restore-point creation | Present | Creates a timestamp-derived ID and stores a workspace snapshot. |
| IndexedDB persistence | Present | One object store with workspace and restore-point keys. |
| localStorage fallback | Present | Write and hydration paths fall back to localStorage on IndexedDB unavailability or errors. |
| Legacy localStorage migration | Present | Hydration migrates legacy workspace and restore points when corresponding IndexedDB records are absent. |
| Retention bound | Present | IndexedDB save path caps restore points at 24; localStorage helper caps at 12. |
| Keep-latest-three operation | Present | UI action retains the first three restore points. |
| Portable `.strata` ZIP export | Present | JSZip archive with manifest, preferences, citations and per-brand state/profile/artwork entries. |
| Portable `.strata` import | Partial | Checks for a manifest and expected format marker, then parses entries. Full schema, compatibility and resource validation are not established. |
| Snapshot diff | Partial | Compares selected brand, layer visibility/opacity/fill/transform, TM3 Nice Classes, approval status and citation count. It is not a complete semantic diff of all snapshot fields. |
| Integrity verification | Unknown | No manifest-level content hashes, signature or end-to-end archive integrity contract was identified in the inspected paths. ZIP CRC behaviour is not a substitute for an application-level provenance or integrity design. |
| Atomic restore | Unknown | State is applied through multiple React state updates. No explicit transaction, rollback-on-failure or pre-restore recovery point was identified in the inspected handler. |
| Interrupted-write recovery | Unknown | No explicit crash/interruption recovery protocol was identified. |
| Concurrent-tab coordination | Partial | IndexedDB version-change and blocked-open handlers exist. Cross-tab write ordering, locking and stale-writer behaviour remain unestablished. |
| Schema evolution and migrations | Partial | A format version is present, but explicit version-by-version validation/migration policy was not identified in the inspected archive import path. |
| Automated restore/archive tests | Unknown / insufficient evidence | The inspected `strataStorage.test.ts` covers byte formatting, size accounting and URL synchronisation. It does not demonstrate end-to-end restore, archive round-trip, corruption, migration or failure-injection coverage. |

## 4. Specific design and assurance questions

These are review findings and questions for verification, not yet confirmed defects.

### 4.1 Import validation and archive safety

The current unpacker parses the manifest and JSON entries and checks the format marker. It does not visibly enforce a complete runtime schema, supported version range, declared file inventory, size limits, safe brand identifiers or bounded decompression. Establish requirements for malformed, oversized, truncated, unexpected and incompatible archives before changing the implementation.

### 4.2 Integrity and provenance

The manifest records metadata and brand inventory, but the inspected structure does not define per-entry cryptographic hashes or a verified integrity chain. Decide what integrity means for this product: accidental corruption detection, authenticity, provenance, tamper evidence or some combination. These are different requirements and should not be conflated.

### 4.3 Restore atomicity and recovery

The restore handler applies custom brands, bundles, TM3 metadata, approvals, citations, preferences and history through application state updates. Establish whether users can observe partial state, what happens if hydration or persistence fails, and whether a known-good recovery point is created before destructive replacement.

### 4.4 Persistence and concurrency

The IndexedDB adapter stores workspace and restore-point arrays under two keys. The localStorage fallback has a different retention cap. Review concurrent tabs, quota exhaustion, private browsing, blocked upgrades, browser eviction, stale writes, migration interruption and consistency between in-memory state and persisted state.

### 4.5 Snapshot semantics and diff completeness

The current diff focuses on selected layer properties and selected metadata. It does not visibly compare every persisted field, including all artwork content, text items, render settings, preferences and all approval/citation details. Define whether the UI is intended to be a quick human-readable summary or a complete change report. If it is the latter, define canonical comparison semantics.

### 4.6 Test coverage

Add tests around observable guarantees rather than merely implementation functions. Priority scenarios include archive round-trip, malformed manifests, unsupported versions, missing entries, corrupted payloads, oversized input, failed writes, migration restart, quota errors, restore failure, concurrent operations and preservation of the prior workspace after a rejected import.

## 5. How the five reference candidates now relate to this baseline

The five candidates should answer specific questions rather than drive a wholesale redesign:

| Candidate | Research question after baseline |
|---|---|
| Travels | Would patch-based history add value beyond Strata's current full workspace restore snapshots and layer diff? What are its retention and replay trade-offs? |
| Yjs | Are document snapshot or undo/redo semantics relevant to a future collaborative mode? CRDT collaboration remains outside the initial scope unless a product requirement changes. |
| idb-vfs | Are there useful IndexedDB storage, indexing, content-addressing or version-retention patterns beyond Strata's current two-key persistence model? |
| StateKeeper | Would a pluggable snapshot/command/patch strategy improve the current history model, or add unnecessary abstraction? |
| Spor | Are project-wide timeline, branching and selective recovery semantics relevant to Strata's workspace/archive model? Treat its work-in-progress status as a material limitation. |

These are research questions, not findings that the candidate projects implement the desired behaviour correctly or that their approaches should be adopted.

## 6. Immediate next work

1. Establish an exact baseline and preserve the inspected source revision.
2. Trace all callers and state transitions for save, hydrate, restore, import, delete and trim.
3. Build a requirements and evidence matrix for integrity, validation, atomicity, recovery, migration, concurrency and retention.
4. Add tests against the current implementation to establish what actually works.
5. Resolve source-assessment and research-boundary requirements before inspecting third-party implementation source.
6. Compare neutral, evidence-backed capability records against the actual Strata gaps.
7. Implement and verify improvements in Strata before deciding whether any reusable component or SDK boundary is justified.

## 7. Limitations

This baseline was prepared from repository documentation, code-search results and direct reads of the listed files. No local installation, build, test run, browser exercise, fault injection, security testing or independent legal review was performed. Findings must be confirmed against a reproducible checkout and runtime tests before being treated as release assurance.
