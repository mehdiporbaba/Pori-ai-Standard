---
name: pori-adaptive-memory
description: Retrieve a known engineering lesson for a specific recurring failure, record a verified costly or recurring lesson, or consolidate related memory when its budget is reached. Never use as a routine end-of-task journal.
---

# Adaptive engineering memory

Do not invoke for routine tasks, isolated typos, ordinary completed tests, or session summaries. Required project, scientific, financial and security controls always apply independently of memory. Memory is advisory; verify evidence and current code before applying a rule.

## Choose exactly one workflow

- **Recall:** For an explicit recurring symptom or known relevant subsystem, use `scripts/memory.py --project <project> route` with exact `--error domain.signature`, or `--path repo/relative/path --signal domain.topic`. Use the actual skill directory to locate the script. If the exact signal is unknown but a relevant path is known, use `discover --path` once: metadata only, at most five selectors and 1024 bytes. Choose the exact applicable selector, then `route`. Recall returns at most three selected notes and 3072 UTF-8 bytes; do not dump the index, recurse through memory, or open unrelated notes. `no_match` means continue normally; `needs_narrowing` means select a more precise signal/path, never omit required controls.
- **Learn:** Only after a verified reusable root cause that recurred or had material impact, when an existing discoverable guard is insufficient, read `references/learn.md` and use `screen`. Prefer a regression test, assertion, or deterministic guard over a new note. At most one learning proposal per incident/wave by default; update a matching fingerprint or historical alias, do not append another copy. No end-of-task hook, raw log, or automatic write.
- **Distill:** Only if a budget threshold, duplicate/conflict, material staleness, or owner review warrants it, read `references/distill.md` and use `audit`. Examine just the selected family; use `distill-check` before a reviewed consolidation. Reduce active entries and canonical bytes, preserve selectors, cause aliases, exceptions, guards and evidence lineage. No automatic archive/delete or relaxation of mandatory rules.

Use `references/store.md` only to initialize, edit, or validate the store. Read source evidence only when needed. If a budget or safety check fails, retain prior evidence and investigate; do not bypass the guard by printing all files. Stop memory work after the decision and resume the product task.
