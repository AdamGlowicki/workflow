---
name: exploratory-testing
description: Explore a feature systematically to discover edge cases beyond scripted test coverage.
---

# Explore behavior systematically

1. Work within the approved QA scope and plan. Identify the feature, intended behavior, risk areas, prerequisites, and safe test environment.
2. Create focused test charters that state what to explore and what risk or behavior is under examination. Vary inputs, user actions, state transitions, timing, and recovery paths where relevant.
3. Observe actual behavior and preserve enough steps and context to reproduce any anomaly. Distinguish product defects from environment, test-data, or setup issues.
4. When a possible defect appears, minimize the reproduction and compare it with requirements and existing behavior. Do not modify code or silently expand the approved QA scope.
5. Record charter, scenarios exercised, results, evidence, and untested areas. Report confirmed findings separately from hypotheses and include impact and reproducibility.
6. Request approval before running tests under the QA process. Ask separately before actions with persistent, external, destructive, or uncertain side effects.
