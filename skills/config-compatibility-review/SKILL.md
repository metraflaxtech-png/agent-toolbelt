---
name: config-compatibility-review
description: Review a configuration change before merging when a new setting, override, default, or deprecation could alter behavior for existing users.
---

# Review configuration compatibility

## Steps

1. Read the entry point, config loader, current examples, and changed tests. Identify the settings and commands touched by the patch.
2. Trace the effective value through CLI flag, environment, config file, and default wherever those sources exist. Record the winner when two sources disagree. Flag accidental changes to the documented order.
3. Verify that an old config with the key absent behaves as before. Check explicit false, zero, and empty values when supported, since treating them as missing can change behavior.
4. Run focused tests using disposable config files. Include an old config, a valid new key, conflicting overrides, and one invalid value. Check the message and exit behavior. Use sample values rather than production data or credentials.
5. For a deprecated key, verify that old usage still behaves as promised, that any notice names the replacement, and that existing documented examples still parse.
6. For a command that used to run without a config file, compare the old and new default outputs and exit status. Record any difference an existing caller could observe.

## Example

An audit tool adds an optional status map. Run the same synthetic export with and without the flag and check that only the mapped status changes. Compare a run without the flag against the previous release. An invalid rule on line two should name the file and line without producing a partial report.

## Output

Report findings with the setting, input sources, expected effective value, actual behavior, and exact test or fixture behind the finding. List which cases ran and which remain unverified. Keep findings focused on observable behavior.
