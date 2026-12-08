# Pori reference repository
- Read only the relevant standard section and skill. Keep this prefix stable; state and NEXT belong later, never here.
- Audit HEAD/status/diff once; recheck on material change/resume. Prefer rg and small ranges, no raw logs or repeated reads.
- Preserve all 60 rules, security, acceptance gates, and existing work. No blind retry or unneeded rebuild; use evidence, report tests/skips honestly.
- Before CI/release/publication, read 03-software-development/REFERENCE_REPOSITORY_POLICY.md; keep private assets, secrets, logs and scratch out of Git.
- Use relevant tests in 03-software-development/tests. Windows and live Codex need separate evidence. Optional tools only on demand; no auto hooks, trust, config or merge.
- Keep LICENSE/NOTICE; preserve prior instructions when adopting. End with concise evidence and NEXT.
