---
name: plan-engineering-evidence
description: Plan requirement verification or intended-use validation, review testability, or identify the next observation needed for a design decision.
---

Tie each claim to its source revision, conditions and decision. Verification compares evidence with a specified requirement. Validation asks whether the system meets stakeholder needs in the intended setting.

Choose an [evidence method](references/methods.md) that can resolve the claim. A demonstration alone cannot establish a timing bound. Specify what to [measure](../define-engineering-measures/SKILL.md), under which conditions, and what result would change the decision. Identify [testability gaps](references/testability.md) in access, equipment or capture. Leave missing criteria for the engineer.

### Recorded plans

Use the [cseWorkflow evidence fields](../../docs/concept-review.md#authoritative-sysml-documentary-record) for target, purpose, method, environment, basis and limitations. Keep `mode: plan` and `result: not_run`. Link relevant questions, decisions and measure revisions.

For retained concept scope, [next-evidence](../../docs/concept-review.md#turn-missing-evidence-into-the-next-investigation) identifies gaps. It collects no observations. Run locally with all model dependencies, the independently retained digest and repeated source bindings as needed.

```sh
python3 <skills-dir>/develop-system-concept/scripts/cse.py concept-review next-evidence MODEL.sysml --scope SCOPE.json --scope-sha256 RETAINED_DIGEST --source ID=SOURCE_PATH
```

A standalone scenario needs no concept scope. Keep records private. For hosted checks, follow the [hosted MCP rules](../../docs/hosted-runtime.md) before sharing project text.

### When execution is requested and authorized

- Model properties — [analysis](../../docs/engineering-analysis.md), [behavior](../../docs/behavior-review.md), [coupled calculations](../../docs/coupled-calculations.md), [queues](../analyze-queues/SKILL.md) or [failure analysis](../analyze-system-failures/SKILL.md).
- Synthetic examples — [variable-influence pairs](../../docs/variable-influence-tests.md).
- Collected evidence — [prototype records](../../docs/prototype-evaluation.md) or [observations](../../docs/observation-validation.md).

Check [what the evidence supports](../../docs/meaning-context.md) against retained scope. Preserve failures and gaps. Check [artifact freshness](../../docs/artifact-freshness.md) and [rerun affected checks](../../docs/engineering-change-review.md) after changes. Acceptance stays with the engineer.
