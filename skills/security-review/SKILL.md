---
name: security-review
description: Review scoped code changes for security weaknesses and report evidence-backed findings.
---

# Review security defensively

1. Establish the authorized change scope and relevant security expectations. Inspect the diff together with the surrounding code and tests; do not infer safety from a clean diff alone.
2. Trace untrusted inputs and sensitive data through relevant boundaries. Check applicable controls such as authentication, authorization, validation, output encoding, secret handling, cryptography use, resource limits, and error or audit behavior.
3. For each suspected issue, verify the code path and preconditions with static evidence or safe tests already in scope. Do not exploit live systems, retrieve secrets, or run intrusive security tests.
4. Report only actionable findings with location, triggering conditions, impact, severity, and confidence. Separate confirmed defects from hypotheses and note relevant limitations.
5. Prioritize findings by severity and confidence. If no findings are supported, say so and describe meaningful areas that were not assessed.
6. Do not modify code or run risky checks unless separately authorized. Follow the workflow's review gates and report the evidence without overstating exploitability.
