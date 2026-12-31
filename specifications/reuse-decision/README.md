# Capability Reuse Decision Specification

**ID:** CEF-SPEC-REUSE-001  
**Version:** 0.1.0  
**Status:** Draft

## Purpose

Record what CEF recommends doing with a capability identified through repository discovery and comparison, and why. The record makes permission, technical fit, obligations and uncertainty visible before implementation work begins.

## Decision values

- `reuse`: use an existing capability/component within an established permission basis and defined scope.
- `adapt`: modify or integrate an existing capability within permitted scope and obligations.
- `independent_implementation`: implement from a validated, implementation-neutral specification without relying on restricted source expression.
- `defer`: postpone because evidence, permission clarity, priority or dependencies are insufficient.
- `reject`: do not proceed because the capability is unsuitable, prohibited or unjustified.

## Requirements

- Every decision MUST link to at least one capability and its repository/source assessment.
- A decision MUST state the permission basis and licence review status. Unknown or unclear permission MUST NOT be treated as approval.
- A decision MUST consider technical fit, integration cost, maintenance, security, dependencies and relevant licence obligations.
- `independent_implementation` MUST identify the neutral specification and clean-room boundary where applicable.
- Decisions MUST record rationale, risks, conditions, approver and date.
- A decision is not legal advice and does not replace competent legal review.

## Record structure

See `reuse-decision.schema.json`.
