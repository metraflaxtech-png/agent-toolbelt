# AGENTS.md starter snippets

Copy the blocks you want into your project's `AGENTS.md` (or `CLAUDE.md`). Edit the bracketed parts.

## Project basics

```markdown
## Project
- Language/runtime: [e.g. TypeScript, Node 22]
- Install: `[npm ci]`
- Test: `[npm test]` (run before declaring any task done)
- Lint/format: `[npm run lint]`
- Entry points: `[src/index.ts]`
```

## Environment setup

```markdown
## Environment setup
- Find variable names in `[e.g. .env.example]`.
- For local development, set [required development variable names].
- For tests, set [required test variable names]. Use dummy values in examples when supported.
- From the repository root, run `[environment setup or validation command]`.
- If variables are missing, report their names only. Never print their values or dump the environment.
```

## Monorepo checks

```markdown
## Monorepo checks
- Package path: [e.g. packages/web]
- Package test command (run from that package): [e.g. npm test]
- Integration command (run from the repository root): [e.g. npm run test:integration]
- Run package checks first. If you change the root lockfile or shared code (e.g. a helper in packages/shared used by the web app and CLI), run the root integration command too.
- Report which checks passed; list any skipped or failing checks and why.
```

## Generated files

```markdown
## Generated files
- Source: `[source path]`
- Regenerate (from the repository root): `[generator command]`
- Verify (from the repository root): `[check command]`
- Edit the source, not the generated output. Regenerate after changing the source.
- Review the generated diff for unexpected changes before committing, then run the check command.
```

## Downloaded build artifacts

```markdown
## Verify the build
- Find [expected filenames, e.g. report.pyz] in [CI workflow, job and artifact name] for the commit under review. Stop and report any missing files.
- Download the trusted build into a new empty directory outside the checkout. Use a clean runtime with no editable installs or search paths pointing to the source tree.
- From that directory, run [smoke command using the downloaded file, e.g. python3 -I ./report.pyz --version]. Check for exit code 0 and [expected output, e.g. the version built by CI].
- Report the CI run, filename and actual result. If the check fails, keep the downloaded files intact and skip any local rebuild.
```

## Working agreement

```markdown
## How to work here
- Read the relevant code before editing. Do not guess APIs; check the source.
- Make the smallest change that solves the problem. No unrelated refactors.
- Run the tests and linter after changes and report the actual result.
- If a request is ambiguous and the wrong guess is costly, ask one clear question first.
- Never commit secrets. Never run destructive commands (`rm -rf`, `git push --force`, DB drops) without asking.
```

## Commits and PRs

```markdown
## Git
- Conventional Commits (`feat:`, `fix:`, `docs:` ...), imperative, <= 72 chars.
- One logical change per commit. Do not commit unless asked.
- PR descriptions explain why, how it was tested, and risks.
```

## Code style

```markdown
## Style
- Follow existing patterns in the surrounding files.
- Prefer clear names over comments; comment only the "why".
- Handle errors explicitly; do not swallow exceptions.
- New behavior needs a test; bug fixes need a regression test.
```

## Deterministic tests

```markdown
## Deterministic tests
- Clock: `[clock fixture]` — freeze time or pass a clock into code under test.
- Random seed: `[test seed]` — set it explicitly and report it when a test fails.
- Network fixtures: `[fixture path]` — block live network calls in unit tests.
```

## Database-backed tests

```markdown
## Database-backed tests
- Test database URL: `[TEST_DATABASE_URL]` (placeholder; never point tests at a production or shared database)
- Setup: `[setup command, e.g. create and migrate the test database]`
- Reset between runs: `[reset command, e.g. truncate tables or restore a fixture snapshot]`
- Use an isolated test database that only this test run writes to. If isolation cannot be confirmed, stop and say so instead of running the tests.
- Run setup before the tests and reset after them, so each run starts from a known state.
- If the database tests could not run (database unavailable, setup failed, or URL not set), report that plainly with the reason. Do not report the suite as passing.
```

## Feature-flagged hot path

```markdown
## Feature flags
- Flag name & owner: `[FLAG_NAME]`; remove after `[release/rollout milestone]` (owner: `[team or @handle]`).
- Existing default: `[off / false]` in `[config/flags.ts]` — never change the default without updating callers and tests.
- Check every path: verify both flag-off and flag-on behavior on the hot path, including error/fallback cases when the flagged path raises or returns empty/invalid input. Keep the check self-contained using in-memory stubs or local fixtures (no external service or real credentials).
- Example check (from the repository root):
  `FLAG_NAME=0 npm test -- tests/hot_path.test.ts && FLAG_NAME=1 npm test -- tests/hot_path.test.ts`
- Report exact results for both states; never declare a flagged change verified after testing only the enabled branch.
```

## Manual browser checks

```markdown
## Manual browser checks
- Start: `[start command, e.g. npm run dev]`
- Route and fixture: `[route, e.g. /dashboard]`, using `[test fixture, e.g. mock-user]`
- Viewports: check the changed flow at desktop (`[e.g. 1280px]`) and phone (`[e.g. 375px]`) sizes.
- Observations: describe one concrete observation each for normal, empty, and error states where applicable.
```
