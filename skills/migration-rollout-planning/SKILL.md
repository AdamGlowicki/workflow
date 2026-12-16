---
name: migration-rollout-planning
description: Plan compatible data and interface migrations, rollout, and recovery for a change.
---

# Plan migrations and rollout

1. Determine whether the change affects persisted data, public interfaces, configuration, or deployed components. If not, record why a migration or staged rollout is unnecessary.
2. Identify current and target states, data volume or compatibility constraints that are known, dependent services, and which versions may coexist during deployment.
3. Specify migration steps, ordering, validation, and how to handle partial failure. Prefer repeatable, observable steps; call out operations that are not safe to repeat.
4. Plan rollout and compatibility, including expand-migrate-contract sequencing, backfills, feature flags, or staged exposure when appropriate. Do not prescribe complexity without a real need.
5. Define measurable checks for data integrity and application behavior, plus monitoring and stop conditions. Distinguish automated checks from operational procedures.
6. Describe rollback or forward-recovery limits, including whether migrated data can be reversed safely. Flag destructive or production-affecting actions for explicit authorization; do not execute them while planning.
