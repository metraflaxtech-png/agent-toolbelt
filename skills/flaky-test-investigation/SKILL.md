---
name: flaky-test-investigation
description: Investigate and fix intermittent or flaky tests using repeatable reproduction, root-cause isolation, and multi-run verification. Use when a test passes sometimes and fails other times in CI or locally.
---

# Flaky test investigation

## Steps

1. **Gather evidence.** Record the exact test command, failure rate, whether it fails only in CI or also locally, and the last known good commit. Capture full failure logs before changing anything.
2. **Reproduce deterministically.** Re-run the test repeatedly in a loop, with shuffled test order, under load/parallel workers, or with tighter timeouts. Do not claim a failure is "random" or transient without reproduction logs.
3. **Isolate common causes.** Inspect the test and code under test for:
   - shared mutable state (globals, singletons, database rows, ports, caches)
   - time, date, or timezone assumptions (midnight boundaries, `now()` drift, DST)
   - real network calls or unmocked external services
   - filesystem or async races (temp file collisions, missing `await`/join, eventual consistency)
   - leaked mocks, spies, or environment variables from earlier tests
   - test execution order dependence
4. **Fix the root cause.** Isolate state per test, inject a deterministic clock, wait on an explicit condition or signal, or clean up mocks and temp resources in teardown. Do not paper over flakes by adding arbitrary `sleep` calls or skipping/quarantining the test without fixing it.
5. **Verify stability and add a regression check.** Re-run the affected test multiple times (and in randomized/parallel order if supported), plus the full test suite. Tighten assertions or add a targeted regression test if the race or state leak was previously untested.

## Output

Report the root cause, reproduction evidence (logs/failure pattern), minimal fix, and the exact verification commands run with pass/repeat counts.
