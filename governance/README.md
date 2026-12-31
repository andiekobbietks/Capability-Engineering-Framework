# CEF GitHub and runner governance

## What is enforced by this repository

The `.github/workflows/cef-governance.yml` workflow validates JSON syntax and checks the CEF governance policy documents. Its validation job is read-only and has a 15-minute timeout. Workflow concurrency is scoped to workflow and Git ref, with cancellation enabled for superseded validation runs.

## What is not enforced merely by committing a file

- `governance/github/branch-protection-ruleset.json` is a version-controlled configuration template. It does not create or activate a GitHub ruleset.
- Repository branch protection/rulesets must be configured in GitHub and verified through repository settings/API.
- Required status checks only protect merges once a server-side ruleset or branch protection rule requires the exact check name.
- GitHub Actions usage quotas and hosted-runner availability cannot be increased or guaranteed by workflow YAML.

## Activation procedure

1. Check repository plan/visibility eligibility for rulesets and branch protection.
2. Create or import the ruleset using GitHub repository/org settings or the GitHub REST API with an authorised administrator.
3. Confirm the target branch, required pull request review, required check name (`CEF governance validation`), stale-review dismissal, last-push approval, deletion protection and non-fast-forward protection.
4. Keep bypass actors empty unless a documented emergency exception is approved.
5. Verify the active ruleset from GitHub settings/API and record the returned ruleset ID, enforcement state and verification date in the governance evidence register.
6. Test a deliberately failing PR and confirm it cannot merge. Do not test by weakening production protection.

## Runner policy

See [runner-policy.json](runner-policy.json). Validation workflows should use a concurrency group scoped to workflow and ref. Cancel superseded CI runs where safe. Do not cancel deployments, migrations or other non-interruptible operations. Use matrix `max-parallel` to limit fan-out and set explicit job timeouts.

Concurrency controls reduce redundant work; they do not expand quota. If quota exhaustion persists, inspect billing/usage, runner minutes, queue times, workflow duplication, cache effectiveness and job duration.

## Permissions and trust boundary

The workflow uses `contents: read` and does not receive repository write permissions. This limits the workflow token; it does not make the ChatGPT GitHub MCP connection read-only. The MCP connection currently has write-capable repository permissions. A separate read-only GitHub App/user credential and isolated research execution environment are still required for a technically enforced upstream research boundary.

## Evidence

Record:
- ruleset ID and active state;
- exact branch target and required status-check context;
- workflow run URL and commit SHA;
- failed-check merge-block test;
- runner usage before/after and cancellation outcomes;
- exceptions, approvals and review date.

Do not claim enforcement until the GitHub-side configuration and negative test have been verified.
