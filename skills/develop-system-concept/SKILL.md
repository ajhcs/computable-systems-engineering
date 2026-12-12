---
name: develop-system-concept
description: Develop a system concept by clarifying needs and boundaries or comparing alternatives against stakeholder outcomes and constraints.
---

Distinguish observations, desired outcomes, possible causes and proposed solutions. When explanations lead to different designs, test them against the available evidence. Trace needs to functions and operating conditions before choosing components.

Compare alternatives against the same accepted criteria, including human, integration and lifecycle effects where material. Ground weights and numerical targets in sources. Explain which evidence supports or challenges each option and what could change the decision. Keep inferred requirements and changes to accepted scope or thresholds as proposals for the engineer.

Trace findings to the affected [source definitions](../../docs/meaning-context.md), IDs and assumptions.

- Operations and handoffs — [scenario](../develop-operational-scenarios/SKILL.md), [CONOPS](../develop-conops/SKILL.md) or [interaction walkthrough](../../docs/interaction-walkthroughs.md).
- Design and responsibility — [architecture](references/architecture-handoff.md), [human tasks](../../docs/human-task-review.md) or [ownership](../../docs/ownership-review.md).
- Feasibility — [capacity inquiry](../../docs/inquiry-profile.md) with explicit rates, units and availability, [calculations and flows](../../docs/engineering-analysis.md), [behavior](../../docs/behavior-review.md) or [prototype observations](../../docs/prototype-evaluation.md).

### Recorded concepts

For discussion alone, no files are needed. For recorded work, maintain one authoritative [SysML v2 model](references/sysml.md) with stable IDs and the selected [English profile](../check-engineering-language/SKILL.md). Local drafts can start from the synthetic `templates/default.sysml`. For version-1 JSON use the [legacy contract](references/record.md) and its helper.

Keep project files private. Follow the [hosted MCP rules](../../docs/hosted-runtime.md) before sharing project text. For hosted draft checks, supply the model files to `check_sysml_model` with `syntax_only=true` and `kind="concept"`.

After SysML edits, run `python3 <skill-dir>/scripts/cse.py check MODEL.sysml --syntax-only --kind concept` locally with all model files to check draft structure.

Check [concept coverage](references/concept-review.md) against independently retained obligations. If scope is missing, propose it from the question and sources. Locally run `cse.py concept-review check` with the retained digest and explicit sources after relevant changes. Report results and gaps by model revision and ID. A coverage pass leaves feasibility and acceptance open.

Use [work review](references/work-review.md) for dependent outputs, [document guidance](../../docs/technical-documents.md) for formal deliverables and [method notes](references/notes.md) for provenance.
