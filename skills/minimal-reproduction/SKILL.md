---
name: minimal-reproduction
description: Turn a bug report into a minimal, standalone reproduction in a clean temporary directory with exact commands, environment details, and observed vs expected output. Use when isolating a reported defect before debugging or writing a regression test.
---

# Minimal reproduction

## Steps

1. **Capture the report baseline.** Record the exact command or entry point, inputs, software versions (runtime, OS, package version), relevant environment variables or flags, expected behavior, and actual failure output from the bug report.
2. **Isolate in a clean directory.** Create a temporary directory outside the project's dirty state (e.g., `mktemp -d`), install or link only what the failing case requires, and run the reported command unmodified first to confirm you can observe the failure.
3. **Minimize the fixture.** Remove unrelated files, dependencies, configuration keys, and code paths one at a time, re-running the exact reproduction command after each step until any further removal makes the bug disappear.
4. **Re-run cleanly and record gaps.** Run the final minimal reproduction from scratch in a fresh temporary directory with explicit commands. Note any OS, hardware, network, or external dependency conditions that could not be verified locally.

## Output

Provide a copyable bug reproduction report containing:
- **Environment**: OS, runtime/compiler versions, package/commit ref, and relevant non-secret config.
- **Minimal fixture**: exact files or inline snippet needed to reproduce (with no unrelated setup).
- **Command**: exact command(s) to run from the clean directory.
- **Expected vs. actual**: concise expected result and verbatim observed output/exit code.
- **Unverified**: any environment, platform, or edge condition that could not be verified locally.
