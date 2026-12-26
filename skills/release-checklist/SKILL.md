---
name: release-checklist
description: Walk through cutting a software release safely by verifying version, changelog, CI, breaking changes, and producing release notes and commands. Use when preparing to tag and publish a release.
---

# Release checklist

## Steps

1. **Identify the release target.** Confirm the version to release (from `package.json`, `pyproject.toml`, `Cargo.toml`, `VERSION`, or the tag the user requested) and the commit to tag (default: `HEAD` on the release branch). Run `git status` and `git log -1 --oneline` to confirm a clean working tree and the exact commit.
2. **Confirm version and changelog.** Check that the version is bumped consistently where the project records it. Verify `CHANGELOG.md` (or release notes file) has an entry for this version with the correct date and no leftover `Unreleased` content that belongs in it. If missing or inconsistent, stop and report what needs updating before tagging.
3. **Check CI is green.** Find the CI status for the target commit (e.g. `gh run list --commit <sha>` / `gh api repos/{owner}/{repo}/commits/<sha>/status`, or the project's CI page). Do not proceed if required checks are failing or pending; report the failing checks.
4. **Scan for breaking changes and migration notes.** Review commits since the last tag (`git describe --tags --abbrev=0` then `git log --oneline <tag>..HEAD`) and the diff for API removals, schema changes, config/flag changes, or behavior changes. Confirm breaking changes are called out in the changelog with a one-line migration instruction. If any are undocumented, stop and list them.
5. **Draft release notes.** Produce user-facing notes from merged PRs and issue references (e.g. `gh pr list --state merged --search "merged:>=<last-tag-date>"` or from the commit log). Group into Added/Changed/Fixed/Security as applicable, credit contributors, and link PRs/issues. Drop internal-only noise (CI, refactors) unless user-visible.
6. **List the exact release commands.** Based on the project's release mechanism (tags, GitHub Release, package registry publish workflow), print the commands to run in order. Example:
   - `git tag -a vX.Y.Z -m "vX.Y.Z"` (or the project's tag format)
   - `git push origin vX.Y.Z`
   - `gh release create vX.Y.Z --title "vX.Y.Z" --notes-file <notes>` (or publish command)
   State clearly what NOT to do if anything is missing (e.g. "Do not tag or publish until CI is green / changelog is updated / breaking changes are documented"). Never run tag/push/publish commands unless the user explicitly asks.

## Output

Report:
- Target: version, tag name, commit SHA
- Checks: version/changelog (pass/fail), CI (pass/fail with links or run IDs), breaking changes/migration notes (pass/fail)
- Release notes (markdown)
- Exact commands to tag/push/publish, and any blocking "do not" items
