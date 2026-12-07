# Efficiency Preview v0.2 — validation and limitations

Date: 2026-12-07. Scope: five opt-in utilities, their shared helper, and synthetic regression tests. No existing Pori files replaced.

## Executed

- Linux, Python 3.13.5, standard library only.
- 28/28 new synthetic regression cases passed; initial run took 6.123 s.
- The two existing dependency files were reconstructed from GitHub connector reads and checked against the exact Git SHA-256 blob identifiers:
  - `pori_local.py`: `41de75fcefa8e8b8477ad698871581a7e3a008c83b9d43d6743e5f31b491ac76`
  - `pori_index.py`: `d8739b62524a2d9d2e4447d26effc8487cfbd0663bc9059c7d9064d6113aa3f1`
- Regression coverage: observed and unknown usage, malformed/duplicate JSON, arithmetic and reviewed comparison; gate maximum/fallback, milestone, repeated request and rename; large streaming log, unchanged source, receipt identity, reviewed expansion; context size, metadata and duplicate-line count; index filtering, paging, stale source and import hints; CLI error redaction and audit guard.
- The test suite uses only temporary synthetic inputs. No Codex or other model/API call and no user session log was needed.

## Not established

Windows 10 execution, NTFS and junction behavior, complete existing repository test suite, real Codex CLI capture against the user's installed version, repeated paired task benchmark and token/cost/subscription quota reduction. No GitHub branch, PR, merge, or release was performed by this package's local build. Approval/acceptance is not established by any tool output.

The new tools are read-only and use the existing defensive audit guard. This is not an OS sandbox, not proof against a hostile interpreter or mounted remote filesystem, and not a privacy guarantee for content subsequently passed to a cloud model. Gate Planner uses operator-reviewed Git-derived snapshots, not independently verified live Git state, and never skips tests or caches acceptance. Context and Index metadata/import clues are not semantic analysis. Consult the guide before enabling any tool.
