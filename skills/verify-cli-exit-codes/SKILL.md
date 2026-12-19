---
name: verify-cli-exit-codes
description: Verify an existing CLI command's exit status, stdout and stderr for success, bad usage and runtime failure as a script calls it. Use when checking whether a CLI reports failures correctly. This is contract verification, not a new CLI design skill.
---

# Verify CLI exit codes

Verify the contract of one existing command as a script calls it. Do not redesign the CLI.

## Steps

1. **Find the caller.** Read the script that invokes the command and copy its exact command, arguments, working directory, environment and stdin. Test that invocation, not a simplified version.
2. **Capture status, stdout and stderr separately.** Use temporary files so streams cannot mix and the exit status is recorded before anything else runs:

```bash
out=$(mktemp); err=$(mktemp)
set +e
./scripts/your-command.sh --valid >"$out" 2>"$err"
status=$?
set -e
printf 'status=%s\nstdout:\n' "$status"; cat "$out"
printf '\nstderr:\n'; cat "$err"
rm -f "$out" "$err"
```

3. **Exercise three cases:**
   - **Success:** valid input and arguments. Expect exit `0`, the normal result on stdout, and no error text on stderr.
   - **Bad usage:** missing or unknown flag/argument. Expect a non-zero exit (commonly `2`), with usage or a diagnostic on stderr. Usage should not be on stdout unless the CLI documents that.
   - **Runtime failure:** valid usage that fails during execution (missing input file, unreachable host, permission denied). Expect a non-zero exit, a concise diagnostic on stderr, and no success output on stdout.
4. **Watch for errors that exit `0`.** For example:

```bash
$ ./scripts/your-command.sh missing.txt >/tmp/out 2>/tmp/err; echo $?
0
$ cat /tmp/err
Error: file not found: missing.txt
```

Here stderr reports an error but the status is `0`, so a script doing `your-command.sh ... || exit 1` treats the failure as success. Record this as a contract failure.
5. **Report each case.** Use a table with columns: case, exact command, exit status, stdout summary, stderr summary, verdict. Quote the captured evidence and name the minimal fix (for example, return non-zero on error) only if requested.

## Output

Report the commands run and the captured exit status, stdout and stderr for success, bad usage and runtime failure. Explicitly flag any error path that exited `0`, and state whether the command satisfies the calling script's contract.
