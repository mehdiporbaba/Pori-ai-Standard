---
name: pori-ci-triage
description: Diagnose CI failures and avoid wasteful retries or obsolete development runs using exact commit, first-failure evidence, and reviewed CI gates. Use when CI fails, workflow cadence changes, or a run is proposed for retry.
---

1. Read the local CI_POLICY and relevant CI_CD_STANDARD section only. Resolve actual HEAD/ref and exact workflow run/attempt/job.
2. Inspect the first failing step; classify from evidence, not its name. Record bounded sanitized evidence in CI_FAILURE_REPORT; never expose raw private logs.
3. Build a local receipt using the schema/sample and invoke tools/pori-standard/ci_triage.py if installed. Its action is advice, not a pass or permission. Refer to references/retry-and-gates.md for ambiguous cases.
4. Retry at most one safe job for proven transient infrastructure failure after review; otherwise fix the cause and use a new run at the new SHA. Never relax assertions, identity pins, required or sensitive gates.
5. Review actual job/test coverage before recording success; preserve manual/release/migration/evidence-critical runs and leave acceptance blocked when evidence is missing.
6. Record outcome and counts in CURRENT_STATE or private report. Avoid repeated polling or downloading logs.
