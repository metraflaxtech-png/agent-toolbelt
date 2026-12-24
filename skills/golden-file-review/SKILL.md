---
name: golden-file-review
description: Review snapshot and golden fixture changes when tests pin generated output, so intended behavior changes stay distinct from unstable environment drift.
---

# Review golden file updates

1. Identify the command and input that generated the fixture. Run the smallest failing test before regenerating anything. Capture the failure, tool version, and relevant environment inputs.
2. Compare the committed expected output against the newly generated output. Describe the changed fields, records, or rendered behavior. Look for timestamps, machine paths, unstable ordering, random seeds, and dependency-specific rendering.
3. For a suspected environmental difference, hold that input constant and rerun the same focused test. Keep meaningful changes visible. Avoid stripping fields just to make a snapshot pass.
4. If the change is intentional, write down the old behavior, the intended new behavior, and the exact focused check that justifies the new output. Regenerate only the affected fixture using the project command.
5. Rerun the focused test. Run `git diff --name-only HEAD` from the repository root to list changed tracked files, including staged changes, and use `git status --short` to spot new untracked fixtures. Investigate unexpected paths anywhere in the repository before reviewing the full fixture diff. Report which inputs and runtime versions you used.

## Example

A report snapshot differs only in the system date after midnight. Rerun the test with the fixture's reference date. If it passes, make the test date deterministic and preserve the committed snapshot.

## Output

List the fixture, the intended change or noise source, the decision to keep or regenerate it, and the focused command and result. Call out any unexplained differences.
