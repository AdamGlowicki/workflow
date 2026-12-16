---
name: threat-modeling
description: Identify security risks and mitigations while designing a feature or system change.
---

# Model threats during design

1. Establish the feature's purpose, scope, sensitive assets, security assumptions, and relevant requirements. Keep the analysis proportionate to the change.
2. Map actors, entry points, data flows, trust boundaries, and privileged operations using the existing architecture and proposed design.
3. Consider plausible threats such as spoofing, tampering, data exposure, denial of service, and privilege escalation. Describe realistic conditions and impact; do not assume an attack path without evidence.
4. For each material threat, record affected assets and components, likelihood or exposure, impact, and a concrete mitigation. Identify residual risk and unresolved assumptions.
5. Turn required mitigations into design constraints and verifiable acceptance criteria. Consider secure defaults, authorization, input handling, secrets, logging, privacy, and failure behavior where relevant.
6. Record findings in the architecture artifacts. This is defensive design analysis: do not attempt exploitation or access systems outside the authorized scope.
