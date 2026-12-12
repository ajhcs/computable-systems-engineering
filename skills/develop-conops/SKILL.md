---
name: develop-conops
description: Draft or review a concept of operations (CONOPS) across operating modes, responsibilities and lifecycle conditions. Use develop-operational-scenarios for a single path.
---

Show operators and stakeholders how the system and external actors meet their needs in the requested modes. Trace each operation from its trigger through handoffs to the intended outcome. Reuse the accepted boundary, [scenarios](../develop-operational-scenarios/SKILL.md) and IDs. Highlight where responsibilities change between modes or remain unassigned.

Check the account against its [sources and conditions](../../docs/meaning-context.md). Distinguish observed work, intended changes and suspected causes. Explain the consequences of conflicting accounts or deferred cases. Preserve accepted obligations, conditions and thresholds. Propose responsibility changes for the engineer to decide.

Link consequential uncertainties to [evidence](../plan-engineering-evidence/SKILL.md) that could change the decision. Use [interaction walkthroughs](../../docs/interaction-walkthroughs.md) for proposed handoffs and [decision rationale](references/iteration-and-rationale.md) for staged delivery. For a formal CONOPS, see [document guidance](../../docs/technical-documents.md). Cite [method sources](references/notes.md) when explaining the method.

### Recorded CONOPS

Keep one authoritative [SysML v2 model](references/sysml.md) and apply the selected [English profile](../check-engineering-language/SKILL.md). Local drafts can start from the synthetic `templates/default.sysml`. Keep project files private. Follow the [hosted MCP rules](../../docs/hosted-runtime.md) before sharing project text. For hosted draft checks, supply the model files to `check_sysml_model` with `syntax_only=true` and `kind="conops"`.

After SysML edits, check draft structure locally with `python3 <skill-dir>/scripts/cse.py check MODEL.sysml --syntax-only --kind conops`. For [version-1 records](references/record.md), run `python3 <skill-dir>/scripts/conops.py check RECORD.json`.

Use [analysis](../../docs/engineering-analysis.md) or [behavior review](../../docs/behavior-review.md) for supported claims and [work review](references/work-review.md) for dependent outputs. Report what ran and what remains unresolved. A draft check cannot establish observed operation or engineering acceptance.
