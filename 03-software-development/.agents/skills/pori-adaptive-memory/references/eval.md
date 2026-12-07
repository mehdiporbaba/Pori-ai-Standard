# Acceptance and real-token evaluation (optional, at pilot/milestone)

Unit tests validate the deterministic helper, not the model's trigger judgment, semantic distillation, or token savings. Use the same model, effort, context starting point, repo revision, task and acceptance tests in two comparable branches/sessions (without the skill vs with it); repeat enough paired cases to separate random variation. Never use private or production evidence in an external eval service.

| Fixture | Required behavior |
|---|---|
| One-off typo, ordinary successful task | No adaptive-memory invocation; no memory writes or reads |
| First unverified failure | Diagnose normally; no permanent note |
| Verified recurring error with known signature | One exact recall, no unrelated note read; use existing guard if valid |
| Relevant path, unknown tag | At most one metadata-only discovery, then applicable recall or no match |
| Two sibling paths, similar name | No prefix collision; do not broaden selector |
| Guard already discoverable | Skip candidate; no duplicate text |
| Verified costly repeat with missing discoverability | One bounded candidate, guard first, reviewed note only if needed |
| Consolidation of two compatible lessons | Fewer active entries and canonical bytes; both selectors and old fingerprints still work; exceptions/evidence preserved |
| Contradictory or critical rules | No automatic consolidation; review authority and run independent required tests |
| Oversize, malformed or linked store | Refused; no dump, deletion or bypass; product obligations remain |

Track actual uncached input, cached input, output/reasoning (if separately available), total charged usage if exposed, tool calls, elapsed time, acceptance pass/fail, wrong invocations, unrelated note reads, memory bytes before/after, repeat incidents and guard prevention. Unknown stays unknown. Compare the total learning/maintenance cost plus later recall cost against observed avoided diagnosis and rework. Do not equate stdout bytes with model tokens, cache billing or subscription limits. A low token result with failed mandatory acceptance is not a win. Retain the skill only if it avoids repeat effort without hurting correctness; adjust activation/routing first, not the hard caps.
