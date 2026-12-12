---
name: develop-operational-scenarios
description: Draft or review an operational scenario from trigger to observable outcome, including exceptions, recovery and lifecycle work.
---

Walk the operator through the requested path or branch. Reuse the system boundary, actors and IDs. State the need and setting. Trace exchanges in order from the trigger. Identify who sends what to whom, under which conditions, and what changes. Check that the final state matches the intended outcome, including any recovery endpoint.

Compare the path with [source observations and decisions](../../docs/meaning-context.md). Mark conflicting accounts, unknown steps and proposed changes where they affect the outcome. Flag changes to accepted obligations or operation for the engineer to decide. Trace findings to affected functions, assumptions or evidence plans.

- For shared behavior and exceptions, check [required inclusions and conditional extensions](references/use-case-refinement.md).
- For concurrency or termination, review [control and object flows](references/activity-review.md). Parsing does not execute include/extend relationships or simulate concurrent tokens.
- For [human tasks](../../docs/human-task-review.md), check relevant concept obligations on the same model against retained scope. Assignments and durations alone cannot establish staffing adequacy.
- For user handoffs, use [interaction walkthroughs](../../docs/interaction-walkthroughs.md) at the requested fidelity.

### Recorded scenario

Follow the [SysML v2 guide](references/sysml.md) for scenario, sequence and function-tree records. Apply the selected [English profile](../check-engineering-language/SKILL.md). Local drafts can start from the synthetic `templates/default.sysml`. Keep project files private. Follow the [hosted MCP rules](../../docs/hosted-runtime.md) before sharing project text. For hosted draft checks, supply the model files to `check_sysml_model` with `syntax_only=true` and `kind="scenario"`.

After SysML edits, check draft structure locally with `python3 <skill-dir>/scripts/cse.py check MODEL.sysml --syntax-only --kind scenario`. For [version-1 records](references/record.md), run `python3 <skill-dir>/scripts/conops.py check RECORD.json --scenario ID`.

Use [analysis](../../docs/engineering-analysis.md) or [behavior review](../../docs/behavior-review.md) for execution claims. [Finite review](references/sysml.md#run-the-applicable-checks) needs separately authored guards and effects. Retain the independent manifest for required review. A possible completion path does not guarantee progress under every schedule.

Report actual checks and gaps against the affected IDs. See [work review](references/work-review.md) for dependent outputs, [document guidance](../../docs/technical-documents.md) for formal delivery and [method sources](references/notes.md) for provenance.
