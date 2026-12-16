---
name: accessibility-compatibility-checks
description: Verify applicable accessibility and platform or browser compatibility criteria.
---

# Check accessibility and compatibility

1. Identify the changed user-facing surfaces, supported platforms or browsers, and any accessibility or compatibility criteria in the requirements. Do not invent a support matrix.
2. Check applicable semantics, accessible names, keyboard operation, focus order and visibility, contrast, status announcements, and reduced-motion behavior.
3. Check platform-specific APIs, feature support, responsive behavior, and graceful fallbacks relevant to the changed code.
4. Use appropriate automated checks and targeted manual scenarios. Automated results do not replace interaction checks when keyboard, screen-reader, or visual behavior matters.
5. Record each criterion with its evidence and result. Mark checks that require unavailable devices, browsers, assistive technology, or environments as unverified, with the reason.
6. Report failures and limitations; do not claim broad conformance based on a partial or automated-only assessment.
