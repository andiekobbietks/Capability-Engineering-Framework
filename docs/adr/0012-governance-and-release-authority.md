# CEF-ADR-012: Governance and Release Authority

- **Status:** Proposed
- **Date:** 2026-12-31
- **Decision owner:** Project owner

## Context
Automated workflows need clear authority for policy exceptions, acceptance of risk, merges and releases.

## Decision
Reserve material governance decisions and release approval to designated humans. Define role authority, approval evidence, exception expiry and escalation. Protect release branches and require verified checks appropriate to project risk.

## Alternatives
Fully autonomous release; informal owner review; or explicit human authority with automated evidence gates. Select explicit authority and evidence gates.

## Consequences
Human approval can limit throughput but preserves accountability. Emergency exceptions require documentation, scope limitation and post-event review.

## Verification
Test that unauthorised identities cannot perform protected release actions and that approval records are linked to release evidence.
