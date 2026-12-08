# Validation — Evidence-driven Optimization 1.2 review preview

Date: 2026-12-08. Base inspected: main commit `ebdcd5d028b822dff1efaa16c3fa14cb99a51d3063727310b1b9c0c80620c4c5` (1.1.0-rc.1 + v0.2). This is a review candidate, not an accepted stable release.

## Executed locally (synthetic only)

Linux / Python 3.13.5. Network checkout was unavailable. The test workspace was reconstructed from the verified embedded source archive of the preceding master memory (exact Git blob SHA-256 matching checked) plus the candidate changes. The test directory contained only the previous `test_pori_efficiency_preview.py` and new `test_pori_evidence.py`. Command: `python -B -m unittest discover -s 03-software-development/tests -v`. **57 passed, 0 failed, 0 skipped** (28 v0.2 regression cases + 29 new evidence cases; 6.411 s for the combined run). This is not a full repository-suite result.

New cases include invalid/incomplete captures, duplicate identity, unknown cache, failed acceptance, pair mismatch and repeat conflict, synthetic 20-task paired threshold and break-even arithmetic, same-pass capture hashing, pin/scope rejection, symlink/hardlink, simulated reparse and changed-file race, checkpoint freshness without test-cache approval, 1024-byte gate boundary, capsule identity, and mocked single invocation, timeout, interruption, incomplete output and executable/store refusal. No real Codex account or model/API invocation was used. Synthetic n* and token reductions used only as test fixtures, not product performance.

Local context gate on actual candidate root/template AGENTS plus five selected skills: pass; root 850 bytes (prior 2028), template 861 bytes (prior 2645); selected skill metadata approximate 1515 bytes, unknown metadata 0; actual rendered context tokens unknown. This is a file budget check, not a provider Cache Hit or total effective prefix guarantee. Full prior guidance retained in the on-demand policies and standard. Rule numbering 01–60 preserved.

## Not established / next acceptance

- Full repository checkout/regression, actual Windows 10/reparse/process-tree interruption behavior, actual Codex CLI model/config compatibility, provider prompt-cache hit rates, and OS-level network isolation are not established. Wrapper process behavior was tested with mocks; the raw output store has no hard live disk cap. Use a private bounded-volume store, review process lifecycle, validate Windows and installed CLI before real use.
- Real 20–30 task paired pilot, measured setup F/maintenance M, n*, cost/quota savings and preservation of product acceptance in practice are **unknown**, not zero. Run the protocol in `templates/PORI_EVIDENCE_PREVIEW.fa.md`. No real token savings are published.
- Optional tooling remains explicit; no enabled CI, hooks, external AI service, global config or automatic merge/release. The v0.2 planner/index remain experimental/advisory. All required acceptance, security and domain checks remain mandatory. Review full test suite and scope before merge; no acceptance implied by a Git commit.
