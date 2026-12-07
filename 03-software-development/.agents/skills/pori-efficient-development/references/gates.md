# Gate selection
- Pure doc changes: verify relevant links/claims, no binary build unless docs alter bundled output.
- Isolated code: syntax/type + affected test and dependent contracts; test source and negative cases together.
- Shared math/policy/schema/security/runtime: integration and independent evidence as required, even mid-wave.
- Package allowlist, installer, startup, signing, migration or release: real package and install/re-read checks.
- Full regression at meaningful milestones. Never infer pass from missing tests, cache or stale builds.
Use TEST_GATES.md and tools/pori-standard/pori_gate.py in the adopting project. Profile examples are inactive until adapted and reviewed.
