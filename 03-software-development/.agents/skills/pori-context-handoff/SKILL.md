---
name: pori-context-handoff
description: Use for long coding tasks, before context compaction, after resume or when switching sessions; maintain a short verified checkpoint and avoid repeating finished work.
---

# Context handoff
1. Save a private concise .pori-local/RUN_STATE.md using the root RUN_STATE.md template: HEAD/DONE/NEXT/TEST/LOG/SCRATCH plus blockers.
2. Record test scope, exit, skip, receipt and diff fingerprint; do not paste entire logs or sensitive data.
3. On resume/compaction, compare actual HEAD, diff and environment to the checkpoint; use the optional evidence checkpoint check if already adopted. Revalidate changed inputs and rerun affected checks. Matching metadata never authorizes reuse of an old test. Only omit a repeated read if the exact range and hash remain available in context.
4. Update CURRENT_STATE.md only with durable project progress. Keep history in Git; do not copy all prior messages into a new session.
5. Read references/checkpoint.md only if compaction repeats or a checkpoint is ambiguous.
