---
name: analyze-queues
description: Compute waiting time, queue occupancy and utilization from a finite FCFS workload or stationary M/M/c assumptions.
---

Match the pool, available capacity, work and time units, population and window to the [measure definitions](../define-engineering-measures/SKILL.md) and [model revision](../../docs/meaning-context.md). Choose the applicable [queue model](../../docs/queue-analysis.md).

- **FCFS replay** uses supplied arrivals and service times in one fixed pool. Report completed-job means alongside jobs still waiting or in service at the horizon. Label full-cohort projections separately. Priorities, routing and jobs requiring multiple resource types need a different model.
- **M/M/c** needs explicit distribution and stationarity assumptions and a service rate per server. If the arrival rate meets or exceeds total service capacity, report instability. A replay alone cannot establish these assumptions.

Keep workload data private. Locally, run `python3 <skill-dir>/scripts/queueing.py RECORD.json`. Add `--details` for job timings. For hosted checks, follow the [hosted MCP rules](../../docs/hosted-runtime.md) before submitting records to `analyze_engineering_queue`.

All authored checks run. Supply independently retained IDs with repeated `--required ID` or hosted `required`. After repairs, rerun checks under the accepted assumptions and flag unmet checks. Staffing and competence claims need [operating evidence](../plan-engineering-evidence/SKILL.md).
