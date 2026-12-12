---
name: generate-engineering-diagrams
description: Create or review editable engineering diagrams from model records, or find and export reusable graphics for diagrams and technical documents.
---

Design for the reader’s task and final screen or print size. For hosted tools, follow the [hosted MCP rules](../../docs/hosted-runtime.md) before sharing project text.

- **Component lookup or export.** Limit [catalog results](../../docs/component-library.md) and inspect exact IDs and source contexts. [Export selected components](references/component-agents.md) as SVG or a Draw.io library when requested. Kernspan requires the full catalog. Keep artwork, placement and model IDs distinct.
- **Presentation.** Start new views from the [design kit](references/design-kit.md) masters, fonts and swatches. The [project reference](../../docs/technical-documents.md#select-the-visual-reference) and required notation take precedence. Record sources and adaptations. Use [visual profiles](../../docs/visual-profiles.md) for recurring styles. See the [reference library](../../docs/reference-library.md) and [station gallery method](../../docs/gallery-method.md) for precedents. Inspect the full example locally in `examples/engineering-gallery/water-sampling/`.
- **Native physical composition.** For `CSE-VIEWS/1.1`, use the [workbench](../../docs/workbench/README.md#choose-a-physical-composition-operation). Inspect the exact candidate against the saved revision and retained scope before an authorized save.

### Model views

Label the view type and source revision, distinguishing originals from derivatives. Build formal diagrams from the model. Keep SysML authoritative and link SVG and Draw.io views to it. Refer proposed [architecture changes](../develop-system-architecture/SKILL.md) to the engineer.

Before drawing, record a semantic ledger of [source IDs and relationships](../../docs/meaning-context.md). Preserve definition versus usage, default versus binding, ownership, visibility, multiplicity, port kind, direction and units where applicable. For behavior, preserve control and object flows, guards, events, effects and transitions. A [function tree](../../docs/visual-presentation.md) shows decomposition.

Inspect an early render and the final export against the reference at reading size. Check [labels, glyphs, contrast, clipping, routes and endpoints](references/readable-presentation.md), renderer errors and legend units. Fix defects and re-render. Keep narrow views readable with zoom or scrolling. Verify [embedded assets and fonts](../../docs/document-rendering.md) for HTML/PDF.

Check the view against its ledger, comparing the same IDs across revisions. Exercise requested interactions and inspect resulting states. When persistence is in scope, verify the edit, authorized save and reopened source and view in the intended editor. Test numerical or behavioral claims separately through [bounded analysis](../../docs/engineering-analysis.md) against independent expectations.

For local checks, resolve symlinks to find `<runtime>`, the parent of `skills/`. Run the [pinned parser](../develop-system-concept/references/sysml.md) after SysML v2 changes. When available, use it to test shared runtime or library changes with `python3 <runtime>/scripts/check.py --require-sysml`. Keep project files and parser cache outside the installed plugin.

Deliver the requested view and editable source or review findings. Report omissions and results of visual, native and interaction checks, including unrun checks. Check [freshness](../../docs/artifact-freshness.md) for generated sets and [review dependent outputs](references/work-review.md).
