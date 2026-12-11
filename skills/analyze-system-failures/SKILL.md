---
name: analyze-system-failures
description: Find minimal cut sets and conditional probabilities for AND/OR fault trees, or check linked failure modes and effects analysis (FMEA) records.
---

Trace the system boundary and any top event to the [source revision](../../docs/meaning-context.md). In the private [analysis record](references/record-contract.md), model shared causes explicitly and reuse each event ID across branches. Adding overlapping cut probabilities can double-count failures.

- Report conditional probability only with a stated mission, event probabilities and a basis for mutual independence of distinct basic events. Preserve supported qualitative cuts when quantitative evidence is missing.
- Leave unknown effects and detection methods open. A standalone FMEA draft can also omit event mappings. Row consistency alone cannot establish actual effects, detection effectiveness, severity or reliability in service.

With declared events and a top event, run `python3 <skill-dir>/scripts/failure_analysis.py RECORD.json` locally. For hosted checks, follow the [hosted MCP rules](../../docs/hosted-runtime.md) before submitting records to `analyze_system_failures`.

Pass each independently retained check (`fault_tree`, `probability`, `fmea`) via repeated `--required` or hosted `required`. Rerun checks after structural repairs without changing accepted logic. Identify unmet checks and [analysis limits](../../docs/failure-analysis.md) even when other findings stand.
