---
name: docs-example-check
description: Verify that documented commands and code examples actually work by running them and comparing output to the docs. Use when reviewing README quickstarts, install guides, or after CLI or API changes that may make examples stale.
---

# Docs example check

## Steps

1. **Pick one documented command and list its prerequisites.** Read the surrounding text for the working directory, required tools and versions, environment variables, fixtures, and earlier setup steps (clone, install, login). If a prerequisite is unclear or unavailable, treat the example as not runnable instead of guessing.
2. **Protect the working tree.** Prefer running safe examples in a fresh checkout or isolated temp directory so the docs check does not mutate your project. If the example needs network access, credentials, or has destructive or long-running side effects that are not safe to isolate, do not run it.
3. **Run the command exactly as documented.** Copy flags, arguments, and paths verbatim. Capture the exit status and keep stdout and stderr separate so you can compare the right stream to the docs:
   ```bash
   <documented-command> >stdout.txt 2>stderr.txt; echo "exit=$?"
   ```
4. **Compare behavior to the docs.** Confirm the command exists, the flags are accepted, the exit status matches what the docs imply, and the output or files created match the documented result. If the code changed, report the stale example rather than editing docs to match a broken command.
5. **Example: catching a stale flag.** A README example runs `mytool export --format json out.json`, but the command exits `1` and prints `error: unknown flag '--format'` on stderr. `mytool export --help` shows the current flag is `--output-format`. Report the documented command, the failing exit status and stderr, the current help output, and the suggested doc fix.
6. **Report examples you could not run separately.** List every skipped example with the reason (missing tool or service, needs credentials, destructive, platform-specific) and what is needed to verify it. Never report an unrun example as passing.

## Output

```
Doc: <file:line or documented command>
Ran: <exact command and directory used>
Result: PASS | FAIL | NOT RUN
Observed: <exit status, stdout/stderr excerpt, mismatch with docs>
Fix: <doc or code change needed>
```

End with counts of passed, failed, and not-run examples, and flag anything that needs manual verification.
