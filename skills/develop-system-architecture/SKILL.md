---
name: develop-system-architecture
description: Develop or review functions, parts, allocations and interfaces, including consistency across SysML v2 architecture views.
---

Trace the requested architecture to the accepted boundary, outcomes and scenarios. Revisit the [concept](../develop-system-concept/SKILL.md) if the need is unsettled.

- [Functions](references/functional.md) — Which transformation covers each selected step? Check apparent gaps against scenario coverage.
- [Physical configuration](references/physical.md) — Which roles and quantities are selected? A type declaration alone cannot establish installation.
- [Allocation](references/allocation.md) — Who performs the work, which resources support it and who is accountable?
- [Interfaces](references/interfaces.md) — What moves between which endpoints, in which direction and under what conditions? Adjacency alone cannot establish delivery.

Bind each view and analysis to [the authoritative model](../develop-system-concept/references/sysml.md) by revision and stable IDs. Check [source meaning](../../docs/meaning-context.md) against native declarations and applicable conditions. Treat artwork as presentation. Explain unresolved mappings and propose changes to functions, allocations or obligations for the engineer to decide.

Keep project files private. For hosted checks, follow the [hosted MCP rules](../../docs/hosted-runtime.md) before sharing project text.

For [physical composition views](../../docs/workbench/composition-diagrams.md), use the workbench to check `CSE-VIEWS/1.1`. The general draft checker only supports `CSE-VIEWS/1.0` view records.

For ordinary SysML edits, run `python3 <skills-dir>/develop-system-concept/scripts/cse.py check MODEL.sysml --syntax-only` locally with the absolute launcher path and all model files. Apply the selected [English profile](../check-engineering-language/SKILL.md). Check each requested concept, CONOPS or scenario with its own `--kind`. Report results against independently retained scope. If execution is unavailable, finish the supported review and identify unrun checks.

For dependent outputs use [work review](../develop-system-concept/references/work-review.md). Follow the applicable guidance for requested [diagrams](../generate-engineering-diagrams/SKILL.md), [documents](../../docs/technical-documents.md) or [evidence plans](../plan-engineering-evidence/SKILL.md).
