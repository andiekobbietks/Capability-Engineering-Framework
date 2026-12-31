# CEF-ADR-004: Agent Roles and Execution Modes

- **Status:** Proposed
- **Date:** 2026-12-31
- **Decision owner:** Project owner

## Context
CEF should support specialist separation without requiring multiple running agents.

## Decision
Define logical roles and support interactive assistant-driven, single-agent sequential and multi-agent delegated execution. Role definitions describe responsibilities, inputs, outputs, authority and handoff criteria; they do not imply that separate processes exist.

## Alternatives
Require a swarm; use one undifferentiated agent; or define logical roles independent of process topology. Select logical roles and multiple execution modes.

## Consequences
Interactive operation is immediately viable. Multi-agent execution can be introduced later without changing lifecycle contracts. Independent verification remains desirable even when roles are performed by one operator.

## Verification
Run the same workflow acceptance suite in interactive and at least one automated harness before claiming cross-mode conformance.
