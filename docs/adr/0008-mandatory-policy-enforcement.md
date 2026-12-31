# CEF-ADR-008: Mandatory Policy Enforcement

- **Status:** Proposed
- **Date:** 2026-12-31
- **Decision owner:** Project owner

## Context
Agent instructions and skill metadata cannot independently prevent unauthorised operations. CEF requires a machine-enforced read-only research boundary and controlled implementation permissions.

## Decision
Adopt deny-by-default policy enforcement outside the agent's own instruction context. Use least-privilege identities, read-scoped credentials, a policy decision/enforcement path, tool mediation and OS-level isolation where execution is local. Fail closed when a required enforcement profile is unavailable. Record policy decisions and test bypass resistance.

## Alternatives
Prompt-only restrictions; client-specific permissions alone; or layered enforcement with independent controls. Select layered enforcement.

## Consequences
Adapters must declare their actual enforcement capabilities. A conversational connector that exposes write tools cannot be labelled machine-enforced read-only merely because the assistant promises not to call them.

## Verification
Attempt prohibited writes using the same identity and execution path. Test credential scope, direct API access, alternate tools, network paths and failure behaviour. Publish only evidence-backed conformance claims.
