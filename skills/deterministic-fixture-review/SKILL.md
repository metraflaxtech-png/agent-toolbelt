---
name: deterministic-fixture-review
description: Review test fixtures for hidden clock, randomness, environment and execution-order dependencies when adding test data or diagnosing inconsistent results.
---

# Review deterministic fixtures

## Trace the inputs

1. Pick one failing assertion. Follow each value back to its source in the
   test, setup hooks and shared fixtures. Record which inputs can change
   between two invocations of the same test.
2. Replace machine-specific examples with literal, synthetic values such as
   `case-01` and `reader@example.test`. Avoid interpolating a login, home
   directory or environment variable. When a real file is necessary, create
   it in a per-test temporary directory and assert on its relative name.
3. Identify the clock the code reads. For a calendar cutoff, inject a fixed
   UTC instant at that boundary. For elapsed time, advance a fake monotonic
   clock across the threshold. Leave unrelated clocks running so timeouts
   still work. Restore any patch even if the assertion fails.
4. If randomness affects the assertion, give that test its own generator
   with a recorded seed. For a specific branch, inject an explicit sequence
   of draws instead. Check that setup creates fresh state for each test.
   Leave the suite-wide generator alone.

## Check for an order dependency

Choose the suspect test A and the test B that ran immediately before it.
Use the same runtime and inputs for each run. Start a fresh process per
line and keep both tests in each pair in the same process. For example,
replace the names below with the project's unittest IDs.

```sh
python3 -m unittest test_jobs.Cases.test_a
python3 -m unittest test_jobs.Cases.test_b test_jobs.Cases.test_a
python3 -m unittest test_jobs.Cases.test_a test_jobs.Cases.test_b
```

Confirm the runner honored the requested order. If A fails only after B,
inspect B's cleanup for a shared mock, cache, iterator or mutable default.
Move ownership into the test or register cleanup at setup. Repeat all three
runs and the containing suite. Passing both orders rules out only the
reproduced interaction under those inputs.

## Report

Name the assertion, the variable input and its owner. Include the commands,
observed order, results before and after the change, and the smallest
fixture change that makes the test repeatable. Flag anything unverified.
