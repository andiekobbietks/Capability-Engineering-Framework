# CEF-ADR-009: Harness-Independent and MCP Architecture

- **Status:** Proposed
- **Date:** 2026-12-31
- **Decision owner:** Project owner

## Context
CEF must work with conversational assistants, MCP-connected tools and autonomous agent harnesses without being coupled to one vendor.

## Decision
Define portable lifecycle contracts, skills, policies and schemas. Implement vendor and tool integrations as adapters with explicit capability declarations and conformance tests. Treat MCP as a tool integration protocol, not as a security boundary by itself.

## Alternatives
Vendor-specific orchestration; a single generic lowest-common-denominator adapter; or a stable core with capability-aware adapters. Select the stable core and capability-aware adapters.

## Consequences
Adapters may expose different functionality. CEF must not promise feature parity or equivalent security unless tests demonstrate it.

## Verification
Run adapter contract tests for tool discovery, identity, permissions, error handling, audit capture and operation results.
