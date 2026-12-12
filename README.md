# agent-toolbelt

**Ready-to-use skills, rules and prompts that make AI coding agents (Claude Code, Cursor, Codex) better at everyday engineering work.**

[![Validate skills](https://github.com/metraflaxtech-png/agent-toolbelt/actions/workflows/validate-skills.yml/badge.svg)](https://github.com/metraflaxtech-png/agent-toolbelt/actions/workflows/validate-skills.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

## Why this exists

Coding agents are only as good as the instructions they follow. Out of the box they review code superficially, write tests that assert nothing, and produce vague commit messages. A good `SKILL.md` turns a vague request ("review this") into a repeatable procedure: gather context, check specific things, report in a fixed format, verify.

This repo is a small, curated, community-maintained set of those procedures. Every skill is:

- **Concrete**: ordered steps with real commands, not platitudes.
- **Verifiable**: ends with a check or a defined output format.
- **Agent-neutral**: the same content ships as a Claude Code skill (`SKILL.md`) and a Cursor rule (`rule.mdc`).
- **Validated**: CI checks every skill's frontmatter and that the Cursor rule is in sync.

## Install

Clone once:

```bash
git clone https://github.com/metraflaxtech-png/agent-toolbelt.git
cd agent-toolbelt
```

### Claude Code

```bash
# all skills, for every project (~/.claude/skills)
./scripts/install.sh claude

# only some skills
./scripts/install.sh claude code-review write-tests

# just for the current project (./.claude/skills)
./scripts/install.sh claude --project
```

Or copy a folder by hand: `cp -r skills/code-review ~/.claude/skills/`. Claude picks a skill by its `description`, or you can ask for it by name ("use the code-review skill on my staged changes").

### Cursor

Run this inside your project:

```bash
/path/to/agent-toolbelt/scripts/install.sh cursor            # all rules
/path/to/agent-toolbelt/scripts/install.sh cursor commit-message
```

This copies `rule.mdc` files into `.cursor/rules/`. They are "agent requested" rules: Cursor attaches one when its description matches your request, or you can `@`-mention it.

### Any other agent (Codex, Copilot, Aider, ...)

Paste the body of a `SKILL.md` into your `AGENTS.md`, or start from [`snippets/AGENTS.md`](snippets/AGENTS.md) for ready-made project-instructions blocks.

## Skills

| Skill | What it does |
|---|---|
| [`accessibility-audit`](skills/accessibility-audit/SKILL.md) | Audit a web UI change for common WCAG 2.2 issues and report findings by criterion with fixes. |
| [`add-logging-and-observability`](skills/add-logging-and-observability/SKILL.md) | Add useful structured logs, metrics and traces without noise or sensitive-data leaks. |
| [`api-design-review`](skills/api-design-review/SKILL.md) | Review REST or GraphQL API changes for compatibility, security boundaries and client usability. |
| [`changelog-entry`](skills/changelog-entry/SKILL.md) | Write user-facing changelog entries in Keep a Changelog format from commits or a diff. |
| [`code-review`](skills/code-review/SKILL.md) | Review a diff or set of changed files for correctness, risk and maintainability, and report findings ranked by severity. |
| [`commit-message`](skills/commit-message/SKILL.md) | Write a clear Conventional Commits message from the staged changes. |
| [`dependency-upgrade`](skills/dependency-upgrade/SKILL.md) | Upgrade a project's dependency (or all outdated ones) safely by reading changelogs, bumping in small batches, and verifying with tests. |
| [`dockerfile-review`](skills/dockerfile-review/SKILL.md) | Review container builds for security, reproducibility, image size and runtime reliability. |
| [`error-handling-review`](skills/error-handling-review/SKILL.md) | Review failure paths, swallowed errors, retries, timeouts and cleanup behavior. |
| [`explain-codebase`](skills/explain-codebase/SKILL.md) | Build a quick, accurate mental map of an unfamiliar repository (purpose, structure, entry points, data flow, how to run and test). |
| [`flaky-test-investigation`](skills/flaky-test-investigation/SKILL.md) | Investigate and fix intermittent or flaky tests using repeatable reproduction, root-cause isolation, and multi-run verification. |
| [`performance-profiling`](skills/performance-profiling/SKILL.md) | Find and fix a real performance bottleneck by measuring a baseline, profiling the hot path, changing one thing, and re-measuring. |
| [`pr-description`](skills/pr-description/SKILL.md) | Generate a pull request title and description from the branch's commits and diff. |
| [`safe-refactor`](skills/safe-refactor/SKILL.md) | Restructure code without changing behavior, in small verified steps. |
| [`security-check`](skills/security-check/SKILL.md) | Audit code or a diff for common security vulnerabilities (injection, authz gaps, secrets, unsafe deserialization, SSRF, path traversal) and report exploitable issues with fixes. |
| [`sql-migration-review`](skills/sql-migration-review/SKILL.md) | Review a database schema migration for data loss, locking, rollback and compatibility problems before it runs in production. |
| [`systematic-debugging`](skills/systematic-debugging/SKILL.md) | Find the root cause of a bug using a reproduce-isolate-hypothesize-verify loop instead of guessing. |
| [`write-docs`](skills/write-docs/SKILL.md) | Write or improve developer documentation (README, how-to, API reference, docstrings) that is accurate and verified against the code. |
| [`write-tests`](skills/write-tests/SKILL.md) | Write focused, maintainable unit tests for existing code using the project's own test framework and conventions. |

Each skill folder contains:

```
skills/<name>/
  SKILL.md    # Claude Code skill (source of truth)
  rule.mdc    # Cursor rule, generated from SKILL.md
```

## Contributing

Contributions are what make this useful, and the easiest first PR is one new skill (about 15 minutes).

1. Pick an idea from the [good first issues](https://github.com/metraflaxtech-png/agent-toolbelt/labels/good%20first%20issue) or propose your own.
2. Follow the template in [CONTRIBUTING.md](CONTRIBUTING.md).
3. Run `python3 scripts/build_cursor_rules.py && python3 scripts/validate_skills.py`.
4. Open a PR. CI runs the same checks.

Questions or ideas? Start a [discussion](https://github.com/metraflaxtech-png/agent-toolbelt/discussions). Please follow the [Code of Conduct](CODE_OF_CONDUCT.md).

## Contributors

Thanks to everyone who has contributed:

- [@DAONLYGREATMAN](https://github.com/DAONLYGREATMAN) — `api-design-review`, `error-handling-review`, `add-logging-and-observability`, and `dockerfile-review` skills
- [@s1reyash](https://github.com/s1reyash) — `flaky-test-investigation` skill

## License

[MIT](LICENSE) © 2026 Sangram More

## More from metraflaxtech-png

- [llm-output-extract](https://github.com/metraflaxtech-png/llm-output-extract): extract and validate structured output from LLM replies (Markdown fences, broken JSON, XML/tool-call tags, JSON Schema checks)
- [claude-code-subagents](https://github.com/metraflaxtech-png/claude-code-subagents): ready-to-use Claude Code subagents (code-reviewer, test-writer, doc-updater, debugger, security-auditor) plus a subagent front matter linter
- [claude-code-hooks-starter](https://github.com/metraflaxtech-png/claude-code-hooks-starter): tested Claude Code hooks that block secret-file edits, auto-format after edits, and run tests on Stop
- [mcp-server-test-runner](https://github.com/metraflaxtech-png/mcp-server-test-runner): MCP server that lets AI coding agents run your tests (pytest, go test, cargo, Jest, Vitest) and get structured failures
- [prompttest](https://github.com/metraflaxtech-png/prompttest): regression-test LLM prompts with YAML suites in CI
- [mcp-server-repo-context](https://github.com/metraflaxtech-png/mcp-server-repo-context): MCP server giving Claude Code and Cursor token-budgeted repo context
- [agents-md-sync](https://github.com/metraflaxtech-png/agents-md-sync): one source for AGENTS.md, CLAUDE.md, Cursor rules, and Copilot instructions
- [mcp-server-docs-search](https://github.com/metraflaxtech-png/mcp-server-docs-search): MCP server that lets AI agents search your local Markdown docs
- [llm-tool-schema-lint](https://github.com/metraflaxtech-png/llm-tool-schema-lint): lint LLM function-calling and MCP tool schemas before your model sees them
- [mcp-server-git-history](https://github.com/metraflaxtech-png/mcp-server-git-history): MCP server giving AI coding agents read-only git history (blame, line history, churn)
