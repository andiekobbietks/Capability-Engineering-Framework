# ChatGPT and GitHub MCP Operating Model

**Status:** Proposed adapter contract; current integration is not CEF-enforced.

## Purpose
Describe how a human can use ChatGPT as the interactive CEF engineering operator with connected GitHub MCP tools, without deploying an agent swarm.

## Supported workflow
1. Human states objective and approves scope.
2. Assistant inspects repositories using available read operations.
3. Assistant records source identity, revisions, licence/notice findings and evidence.
4. Assistant produces capability records and specifications.
5. Human reviews legal/source eligibility and approves implementation.
6. Assistant uses authorised write operations against a designated implementation repository/branch.
7. CI and independent review provide verification evidence.
8. Human authorises merge and release.

## Tool capability groups
The connected GitHub integration may expose repository discovery, repository metadata, file and commit reads, branch operations, file writes, issue management, pull-request management and GitHub Actions inspection. Exact availability depends on the connected tool catalogue and account permissions. CEF must discover and record the actual tools and schemas at runtime rather than rely on a stale hard-coded inventory.

## Permission warning
The connected integration in the initial CEF planning session exposed both read and write operations. Assistant instructions to use only read operations do not make the connector technically read-only. For a strict read-only guarantee:
- use a GitHub identity/app installation with contents and metadata read permissions only, and other read permissions only where necessary; or
- route calls through an independently enforced allowlisting broker that denies every write operation;
- do not provide write-capable credentials to the research identity;
- test that direct API, alternate MCP tools and other paths cannot write.

If the environment cannot provide these controls, label the mode **procedurally read-only, not machine-enforced**.

## Write-phase controls
Use a separate implementation identity with minimum repository-scoped permissions. Restrict target branches, require pull requests and checks, and retain human approval for merge and release. Do not assume that a connected MCP tool can run arbitrary local tests or create a sandbox.

## Audit record
For each material action, record operator, tool/action name, target repository and ref, request purpose, result, timestamp, resulting commit/issue/PR identifier and verification evidence where available. Do not store tokens or secrets.

## Limitations
ChatGPT conversation context is not a durable system of record by itself. Persist decisions, project state and evidence in version-controlled artefacts. Tool catalogues and connector permissions may change; rediscover them when configuring or auditing an adapter.
