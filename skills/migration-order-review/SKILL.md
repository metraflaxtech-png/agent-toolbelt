---
name: migration-order-review
description: Review the ordering of database schema changes, backfills and application rollouts so old and new versions can safely coexist. Use for rolling deployments, field renames, constraint changes or retiring old schema.
---

# Migration order review

## Steps

1. **Map the rollout.** Read the migration files, deployment plan, application reads and writes, background jobs, and rollback plan. List the schema stages and code versions in their intended order. Identify every independent writer or reader (including delayed jobs and external clients). Mark unknown deployment ordering as a risk rather than assuming an atomic deploy.
2. **Build a compatibility matrix.** For each intermediate schema, check whether old and new application versions can read, create and update records. Check old consumers against newly written rows too. Name the minimum schema each version requires. Separate SQL engine risks (see the SQL migration review skill) from rollout-order risks.
3. **Review expansion and migration.** Add compatible schema before using it. Check that dual-writes or an equivalent synchronization strategy handle mixed-version updates; backfills must be resumable, idempotent, and must not overwrite newer values. Identify how to detect missing, divergent, or late writes before switching reads.
4. **Review the switch and contraction.** Define a data-completeness gate and a read-path observability check before enabling new reads. Keep rollback possible while old code or producers remain live. Remove legacy fields only after old consumers and queued work are gone, new data is verified, and the rollback window is explicitly closed.
5. **Define local verification.** Identify the project's migration and application test commands. Require old-code/new-schema and new-code/expanded-schema tests, including preexisting rows, records written during backfill, interruption/resume, conflicting updates, rollback and the final contraction. For each missing test give the fixture, expected result and safe environment. This is a review, not an instruction to run migrations or production writes.

## Example: rename a column

For `accounts.display_name` becoming `accounts.public_name`, do not rename/drop in the first deployment:

1. Add nullable `public_name`; old code remains valid.
2. Deploy compatible writers that keep both names in sync. Wait for old-only writers to drain, or provide a proven synchronization mechanism that catches their updates.
3. Backfill existing rows in repeatable batches without clobbering simultaneous writes. Reconcile both values and verify completeness.
4. Switch readers to `public_name` while retaining compatibility and monitoring fallback/mismatch counts.
5. After the rollback window closes and all old readers/writers are gone, remove `display_name` in a separate migration.

Reorder these phases only if the plan demonstrates equivalent safety.

## Output

- **Verdict:** ready, changes required, or blocked by missing evidence.
- **Rollout matrix:** schema stage, active code versions, read/write compatibility, safety gate.
- **Findings:** priority, relevant file/plan step, failure scenario, and proposed reordering.
- **Verification:** local tests to add or run, expected results, rollback/cleanup gates, unresolved assumptions.

Do not apply schema changes, trigger deployments, or modify production data during this review.
