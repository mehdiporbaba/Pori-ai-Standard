# Retry and gates
- Same failure after unchanged input: stop. Manifest unknown, missing dependency, schema drift and invalid lock are not transient.
- A runner/network outage needs actual evidence; an arbitrary timeout is unknown until diagnosed.
- Only a reviewed, idempotent disposable job may receive one targeted retry. GitHub rerun uses the original SHA/ref and actor privileges. A code fix requires a new run.
- Cancellation group: workflow + ref + safe automatic development push. Use unique run ID for other events. Never treat canceled/skipped or zero discovered tests as evidence.
- Path filters must account for transitive changes and required checks; keep sensitive SQL/security/financial/scientific tests and acceptance intact.
- Use evidence-limited receipts. See CI_CD_STANDARD.fa.md, CI_POLICY.md and CI_FAILURE_REPORT.md.
