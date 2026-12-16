---
name: systematic-debugging
description: Find the root cause of a defect using reproducible evidence before changing code.
---

# Debug systematically

1. Capture the reported behavior, expected behavior, environment, and reproduction steps. Inspect current changes before running commands; preserve unrelated work.
2. Reproduce the issue with the narrowest safe check. Record the observed failure and distinguish it from setup or environmental failures.
3. Trace the relevant inputs, state transitions, and call path. Form a specific hypothesis from evidence, then run a focused check that can confirm or reject it.
4. Change one causal factor at a time. Avoid symptom-only workarounds and unrelated refactoring; repeat the reproduction after each meaningful change.
5. Once the root cause is supported, add a regression test when feasible, implement the smallest durable fix, and run focused plus relevant regression checks.
6. Report the cause, evidence, fix, checks, and remaining uncertainty. Do not claim a root cause or successful verification that the evidence does not establish.
