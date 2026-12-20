---
name: cli-compatibility-review
description: Review changes to CLI flags, defaults, or exit codes for breaking scripts and documented workflows, checking --help output, scripted callers, and deprecation paths. Use when renaming, removing, or changing behavior of CLI options or exit statuses.
---

# CLI compatibility review

## Steps

1. **Compare `--help` and CLI parsing.** Inspect the argument parser definition and compare before/after `--help` output. Note any removed, renamed, or retyped flags, changed option defaults, new required arguments, or altered exit codes.
2. **Audit documented and scripted invocations.** Search READMEs, docs, shell scripts, CI workflows, Makefiles, and tests for existing flag names, positional usage, environment-variable fallbacks, and exit-code expectations (`0`, `1`, `2`, etc.). Flag every caller that breaks under the new behavior.
3. **Check deprecation and transition paths.** Verify whether legacy flags remain accepted as aliases with a clear stderr deprecation warning, or whether the change is an intentional breaking major bump with migration notes. Ensure deprecation notices go to stderr so stdout pipes stay clean.
4. **Verify regression coverage.** Confirm tests check both the updated flag/default/exit-code behavior and either backward-compatible alias support or the documented error diagnostic (without modifying unrelated callers).

## Output

Report in concise sections:
- **Surface changes**: flags, defaults, or exit codes changed (with `file:line`).
- **Breaking impact**: docs, CI scripts, or callers affected.
- **Remediation / deprecation**: suggested alias, stderr warning, or regression test.
- **Verification**: `--help` diff, scripts, or test commands run and what remains unverified.
