---
name: ci-workflow-review
description: Review GitHub Actions and other CI workflow files for security, correctness and maintainability. Use before merging workflow changes, or when asked to harden a pipeline that runs on pull requests.
---

# CI workflow review

## Steps

1. **Map the workflows.** List every workflow file (e.g. `.github/workflows/*.yml`), reusable workflows they call, and the events that trigger each one: `push`, `pull_request`, `pull_request_target`, `workflow_run`, `schedule`, `workflow_dispatch`. Note which ones run code from forks or other untrusted sources.
2. **Check trigger safety.** Flag `pull_request_target` (or `workflow_run`) jobs that check out and run the PR head code: that combination runs untrusted code with access to secrets and a write token. The safe pattern is to build/test untrusted code under `pull_request`, and keep privileged steps in a separate workflow that never executes PR code.
3. **Check permissions.** Prefer an explicit top-level `permissions: contents: read` (or `{}`) and grant write scopes per job only where needed. Flag `contents: write`, `pull-requests: write`, `id-token: write` or `packages: write` that no step actually uses.
4. **Check action pins.** Third-party actions should be pinned to a full commit SHA, not a mutable tag or branch, so a moved tag cannot change what runs. Note first-party actions pinned only by major version as a lower-severity consistency point, not a blocker.
5. **Check secrets handling.** Secrets must not be echoed, printed in logs, passed as command-line arguments, or interpolated directly into `run:` scripts where a crafted value could break out of quoting. Prefer `env:` variables. Check untrusted PRs cannot reach secrets at all.
6. **Check script injection.** Any `${{ }}` interpolation of event data (PR title, branch name, issue body, commit message) inside a `run:` block is injectable; pass it through an `env:` variable and quote it instead.
7. **Check install steps.** Flag `curl | bash` and other unverified remote scripts; prefer the ecosystem's package manager with locked versions, or download plus checksum/signature verification.
8. **Check run hygiene.** Look for a `concurrency` group with `cancel-in-progress` for PR workflows, job `timeout-minutes` so a hung job cannot burn hours, and caching keyed on lockfiles rather than broad globs. Confirm required status checks match the job names that actually run.
9. **Verify.** Parse the YAML (e.g. `python3 -c "import yaml,sys; yaml.safe_load(open(sys.argv[1]))" file.yml` if PyYAML is available), and run a workflow linter such as `actionlint` if the project already uses one. Never claim a workflow passes if it was not run.

## Output

Report findings by severity (critical / warning / suggestion), each with `file:line`, the risk in one sentence, and a minimal fix. Separate exploitable issues (untrusted code with secrets, script injection) from hygiene suggestions (timeouts, caching). End with what you checked, any commands you ran, and anything you could not verify without a live run.
