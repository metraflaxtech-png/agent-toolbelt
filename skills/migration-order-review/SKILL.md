---
name: migration-order-review
description: Review the ordering of a database schema change and the app rollout around it so old and new code can overlap safely. Use when a migration and code change ship together, or when planning a column rename, split, or removal.
---

# Migration order review

Review the plan only. Do not run migrations, backfills, or deploys.

## Steps

1. List every step in the plan in order: each migration, backfill, code
   deploy, config or flag change, and cleanup. Note which release or job
   runs each step, and whether steps can be reordered by the deploy system.
2. For each step, ask what the other side sees while it is live:
   - Old code against the new schema (during and after the migration).
   - New code against the old schema (if code deploys first, or a rollback
     puts old code back).
   - Mixed versions during a rolling deploy, plus background jobs, cron
     tasks, and other services that touch the same tables.
3. Flag any step that breaks that overlap:
   - Renaming or dropping something old code still reads or writes.
   - Adding `NOT NULL`, a unique constraint, or a foreign key before the
     data and writers satisfy it.
   - Switching reads to a new column before its backfill has finished and
     been verified.
   - A backfill that races live writes without dual-write or a catch-up
     pass, so rows changed mid-backfill end up stale.
   - Cleanup (drop old column, remove dual-write) scheduled in the same
     release as the switch, leaving no rollback path.
4. Rewrite unsafe sequences as expand, migrate, contract, with each phase
   deployable and reversible on its own. State what must be true before
   the next phase starts (backfill counts match, error rate flat, old
   version fully drained).
5. Name the local tests that prove the overlap, for example: run the old
   code's test suite against the migrated schema, run the new code
   against the pre-migration schema, and a backfill test on a copy with
   rows written during the backfill. Identify them; do not run migrations
   against shared or production databases to check.

## Example: renaming `users.name` to `users.display_name`

Unsafe in one release: rename the column and deploy code that reads
`display_name`. Old instances still running during the rollout query
`name` and fail.

Safer order:

1. **Add**: migration adds nullable `display_name`; deploy code that
   writes both columns and still reads `name`.
2. **Backfill**: copy `name` to `display_name` in batches, then re-run
   for rows changed since; verify no `display_name IS NULL` rows remain
   where `name` is set.
3. **Switch reads**: deploy code that reads `display_name` (falling back
   to `name` only if a row slipped through), still writing both.
4. **Remove**: in a later release, after the old version is gone, stop
   writing `name`, then drop it in its own migration.

## Output

The reviewed sequence as an ordered list, marking each step safe or
unsafe for old/new overlap. For every unsafe step: what breaks, which
version breaks, and the reordered sequence that fixes it. End with the
local tests to run before each phase, and the condition that gates
moving to the next phase.
