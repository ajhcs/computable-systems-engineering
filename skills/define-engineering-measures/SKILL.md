---
name: define-engineering-measures
description: Define an engineering measure, specify collection conditions or assess how a revision affects baseline comparisons.
---

Give the collector a reproducible definition and a [versioned record](references/record-contract.md). Preserve the measure ID, sources and [accepted meaning](../../docs/meaning-context.md). Specify the formula, scale, units, population, boundary, aggregation, exclusions, window, sampling, conditions and uncertainty. Use `null` and an `unknowns` entry for missing meaning fields. The engineer decides new thresholds and changes in meaning.

Keep observations private. Locally, run `python3 <skill-dir>/scripts/measures.py check RECORD.json` for structure, formula and units. For hosted checks, follow the [hosted MCP rules](../../docs/hosted-runtime.md) before submitting records to `check_measure_definition`. Rerun after repairs. Unknown or unsupported fields prevent a successful comparison.

For revisions, preserve both records and run `python3 <skill-dir>/scripts/measures.py compare BEFORE.json AFTER.json` locally. Explain changed fields and [baseline consequences](references/baseline-and-feedback.md). Even when definitions match, check sampling and calibration before comparing observations. Leave comparability open where evidence is missing.

Use [observation checks](references/observation-validation.md) for aligned data, [evidence planning](../plan-engineering-evidence/SKILL.md) for new collection and [engineering analysis](../../docs/engineering-analysis.md) for calculations. Link discrepancies to proposed actions and follow-up measures without assuming causation.
