# Pori AI Standard
- Keep this prefix stable. Put changing state and NEXT outside AGENTS; read only relevant policy/skills.
- Audit Git HEAD/status/diff and CURRENT_STATE once; read related ROADMAP. Recheck on material change/resume; prefer rg and bounded reads.
- Follow PORI_ENGINEERING_POLICY.md and TEST_GATES.md for relevant controls; no weaker tests, unsafe skips, blind retry or redundant full build.
- Keep raw logs private; preserve evidence; clean only owned scratch after child exit. No global Temp/cache deletion. Use capsule on demand.
- No extra AI/API, automatic hooks/config, external tools or disclosure without permission. Keep secrets/private data out of prompts and Git.
- Resume from verified checkpoint; preserve required acceptance, security and prior work. Get approval for destructive/release actions. Report real tests/skips and NEXT.
