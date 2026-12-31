# CEF-ADR-005: Clean-Room Engineering

- **Status:** Proposed
- **Date:** 2026-12-31
- **Decision owner:** Project owner

## Context
Projects may study third-party repositories and implement similar high-level capabilities. The workflow must reduce the risk of copying protected expression or contaminating implementation with restricted source material.

## Decision
Separate source research, capability/specification artefacts and implementation workspaces. Research records observable behaviour and evidence; specifications describe requirements independently; implementers work from approved specifications and permitted materials. Maintain personnel, access and provenance controls proportionate to legal risk.

## Alternatives
Direct porting; informal separation; or documented clean-room controls. Select documented separation, subject to legal review for each project.

## Consequences
Clean-room process is not a guarantee against infringement and does not replace legal analysis. Some projects may be unsuitable for clean-room treatment or require specialist counsel.

## Verification
Review source access logs, workspace boundaries, provenance, implementation history and legal disposition. Record exceptions and unresolved risks.
