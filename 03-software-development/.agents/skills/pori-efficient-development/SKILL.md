---
name: pori-efficient-development
description: Use for planning or implementing a coding task, selecting change-sensitive build and test gates, or reducing repeated builds. Do not use for unrelated research or visual-only review.
---

# Efficient development
1. Use the already loaded AGENTS; audit CURRENT_STATE, actual Git HEAD/status/diff, relevant ROADMAP and TEST_GATES once per unchanged wave. Recheck on change/resume. Prefer rg and bounded reads; no repeat of unrelated history. Keep dynamic state out of the stable prefix.
2. Identify risk and affected interfaces; select the smallest sufficient checks. FAST is syntax/types, not behavior. Run MODULE for changed behavior and relevant negative cases. Run INTEGRATION for shared changes, uncertain dependencies, or milestones.
3. For package/security/financial/scientific changes preserve mandatory gates. PACKAGE/FINAL do not replace sign-off. Use the reviewed local gate runner when configured; never invent commands.
4. Save concise evidence, update CURRENT_STATE and continue NEXT. Use the cleanup skill only for the run's actual scratch; context-handoff only for long/resumed tasks.
5. For gate examples or decisions, read references/gates.md only when needed.
