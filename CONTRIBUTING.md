# Contributing to agent-toolbelt

Thanks for helping! The easiest contribution is **one new skill**. It takes about 15 minutes.
Browse [good first issues](https://github.com/metraflaxtech-png/agent-toolbelt/labels/good%20first%20issue) for ideas, or propose your own.

## Quick start

1. Fork and clone the repo.
2. Create `skills/<your-skill-name>/SKILL.md` (kebab-case, e.g. `api-design-review`).
3. Validate the skill and regenerate its rule:
   ```bash
   python3 scripts/validate_skills.py --refresh
   ```
4. Add a row to the table in `README.md`.
5. Open a pull request. CI runs the same validation.

No dependencies are needed: the scripts use only the Python 3 standard library. For script changes, run `python3 -m unittest discover -s tests`. To check rules without changing files, omit `--refresh`.

## Skill template

```markdown
---
name: your-skill-name
description: "One or two sentences: what the skill does AND when an agent should use it."
---

# Your skill name

## Steps

1. Gather context first (which files/commands to read or run).
2. The core procedure, as concrete, ordered steps.
3. How to verify the result.

## Output

The exact format the agent should report in.
```

## What makes a good skill

- **Triggerable description.** Agents pick skills from the `description`. Say what it does and when to use it.
- **Concrete steps, not platitudes.** "Run `git diff --staged`" beats "look at the changes".
- **Verifiable.** The skill ends with a check the agent can run, or a defined output.
- **Tool-agnostic where possible.** Prefer plain shell commands and ecosystem-neutral advice.
- **Focused.** One job per skill. Aim for under ~80 lines.
- **Original.** Write it yourself; don't paste content you don't have rights to.
- **Tested.** Try it with a real agent on a real task before opening the PR.

## Rules for `SKILL.md`

- Starts with `---` frontmatter containing `name` and `description`.
- `name` is kebab-case and equals the folder name.
- `description` is 20-1024 characters.
- `rule.mdc` is generated; never edit it by hand. Re-run `python3 scripts/validate_skills.py --refresh`.

## Improving existing skills

Found a step that misfires? Open a PR with the change and say what happened when you used it. Small, specific edits are very welcome.

## Pull request process

- Keep PRs focused: one skill or one fix.
- Be kind: see the [Code of Conduct](CODE_OF_CONDUCT.md).
- A maintainer will review, usually within a few days.
