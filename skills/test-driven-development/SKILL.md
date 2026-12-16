---
name: test-driven-development
description: Implement behavior through a failing test, a minimal fix, and a safe refactor.
---

# Use test-driven development

1. Identify one behavior from the approved requirements or task. Choose the narrowest relevant test location and follow the project's test conventions.
2. Add or adjust a test that expresses the expected behavior, then run it and confirm it fails for the intended reason. A setup error or unrelated failure is not a valid red result.
3. Implement the smallest change that makes the new test pass. Avoid unrelated cleanup or speculative behavior.
4. Run the focused test and relevant regression checks. Refactor only while the tests remain green, then rerun affected checks.
5. Include meaningful boundary and failure cases when they are part of the requirement. Do not weaken assertions merely to obtain a pass.
6. Record commands, outcomes, and unavailable checks honestly in the implementation record. If a red test cannot be established, explain why and use the safest project-standard verification available.
