---
name: pori-task-cleanup
description: Use before and after build, test, packaging, extraction or other tasks that create temporary files; for disk usage and safe owned-scratch cleanup. Never use to sweep system Temp or delete unknown runs.
---

# Task cleanup
1. Verify project path and dedicated scratch location. Prefer local .pori-local/scratch or an approved D path. Ensure .pori-local is ignored and ACLs are suitable.
2. For reviewed synchronous commands run tools/pori-standard/pori_run.py with --joined only when the adapter guarantees all descendants finish and close handles. Set --preserve for required file artifacts; --keep for intentional retention.
3. Inspect the receipt: exit, cleanup, bytes and evidence path. On failure, cancel, locks, ambiguous ownership, symlink/junction or active process, retain and report; never bypass the guard.
4. Old runs: inventory only, no automatic deletion. Other tools' scratch paths require separate verified adapters.
5. See references/safety.md only for exceptional cases. Final task report includes C before/after, removed logical bytes, residual and reason.
