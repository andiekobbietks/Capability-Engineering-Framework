# CEF-ADR-003: Agent Skills Compatibility

- **Status:** Proposed
- **Date:** 2026-12-31
- **Decision owner:** Project owner

## Context
CEF procedures should be portable across compatible agent clients and should not unnecessarily fork an emerging open format.

## Decision
Use the official Agent Skills format as the compatibility baseline. Keep required frontmatter and directory conventions compatible. Place CEF-specific declarations in supported extension points such as custom metadata, and put detailed policies, schemas, scripts and tests in supporting files. Treat client-specific behaviour as adapter-specific.

## Alternatives
A wholly proprietary skill format; unstructured prompt documents; or compatible skills with explicit CEF extensions. The third option is preferred.

## Consequences
The portable skill remains procedural guidance. Metadata such as a read-only profile is declarative until a trusted runtime enforces it. Experimental fields must not be assumed universally supported.

## Verification
Validate skills against the published specification and test activation, resource loading and policy interpretation in each supported client. Record the tested specification revision and client versions.
