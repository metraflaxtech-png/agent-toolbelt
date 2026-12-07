---
name: performance-profiling
description: Find and fix a real performance bottleneck by measuring a baseline, profiling the hot path, changing one thing, and re-measuring. Use when a program, test suite, API, or page is slow or when the user asks to make it faster.
---

# Performance profiling

Do not optimize from a hunch. Measure first, change one thing, measure again, keep only wins.

## Steps

1. **Define the metric.** Agree on one number and how it is collected, for example wall-clock for a command, p95 latency, requests/sec, or memory peak. Write down the exact command or scenario you will rerun.
2. **Capture a baseline.** Run that command at least three times on a quiet machine (or a representative load) and record the results. Note the runtime, OS, and hardware. If the run-to-run spread is huge, fix the measurement first.
3. **Pick a profiler** for the language in this repo, for example:
   - Python: `python -m cProfile -o prof.out -m pytest ...` then `python -m pstats prof.out` or a snakeviz/flamegraph view.
   - Go: `go test -cpuprofile cpu.out -bench ...` and `go tool pprof`.
   - Rust: `cargo flamegraph` or `perf record` / `perf report`.
   - Node: `node --cpu-prof` or the Chrome DevTools Performance panel.
   - C/C++ and system-wide: `perf record -g -- <cmd>` and a flamegraph.
   - Front end: Chrome DevTools Performance, covering load *and* interaction.
4. **Read the hot path from the data.** Name the function, query, or render work that accounts for most of the cost. Confirm it by reading that code. If the profiler points at "the runtime" or I/O, say so and look at wait time, not just CPU.
5. **Change one thing** you can justify from the profile: a tighter query, a cache, a better algorithm, fewer allocations, less I/O. Do not batch unrelated "while we're here" cleanups.
6. **Re-measure** with the same command as the baseline. Keep the change only if the metric improved enough to matter and tests still pass. Revert or isolate anything that did not help.
7. **Stop when the original bottleneck is gone** or the next gain is too small to justify complexity. Say what you would profile next if more work is needed.

## Output

```
Metric: ...
Command: ...
Baseline: ... (n runs)
Hot path: ... (file:line, % of cost or similar)
Change: ...
After: ...
Kept?: yes/no, and why
Tests: <commands run>
```
