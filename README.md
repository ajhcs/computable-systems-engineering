# Computable Systems Engineering

Computable Systems Engineering (CSE) helps engineers turn a question into a model, draw the parts that matter, and check claims against evidence. Its eleven skills work in Codex and through a hosted service for ChatGPT. You can start with plain language, bring an existing SysML v2 model, or run the checkers directly.

**Alpha** · [Get started](#get-started) · [Choose a skill](#choose-a-skill) · [Read a result](#what-a-result-tells-you) · [Explore the gallery](#examples-you-can-open-and-inspect) · [MIT license](LICENSE)

## Start with the question that matters to you

> Two containers arrive at a sampling station. The second one gets a receipt first. Did each container get the right receipt on time?

In the [fictional station model](examples/engineering-gallery/water-sampling/station.sysml), each receipt must match its container ID and arrive within two seconds of presentation. Order alone can't answer the question.

### Receipt deadlines

[![W002 arrives second and gets its receipt first. W001 meets its two-second deadline in the first trace and misses it by 0.1 seconds in the second.](examples/readme-showcase/generated/05-receipt-deadlines.png)](examples/readme-showcase/README.md#receipt-deadlines)

Only one event changes. Move W001's receipt from 2.0 to 2.1 seconds and the checker identifies **W001** as the counterexample. The other two requirements still pass. These are synthetic observations you can use to test the rule.

[Passing events](examples/engineering-gallery/water-sampling/evidence-pass.json) · [Late events](examples/engineering-gallery/water-sampling/evidence-late.json) · [Failed check](examples/engineering-gallery/water-sampling/generated/native-late.json) · [Editable timeline and text alternative](examples/readme-showcase/README.md#receipt-deadlines)

## Get started

### ChatGPT with hosted tools

If your workspace has CSE connected, attach the [sample queue](examples/queueing/service-pool.json) or paste its JSON into a new chat.

> Use CSE to run both required checks, Replay and Stationary. Show each mean wait in seconds. Why would comparing those numbers alone be a poor way to choose staffing?

In the one-server replay, the three requests wait **100 seconds on average**. The separate two-server model estimates **10 seconds** under its steady-state assumptions. The workload assumptions change along with the server count.

The [hosted service](docs/hosted-runtime.md) at `https://cse.open-informatics.org/mcp` receives the selected text through ChatGPT. It can't read your computer or save your project. Keep a copy of returned files and reports. Keep restricted data and credentials out of requests. Use the local commands below for material that must stay on your machine.

### Requirements and checkout

With Python 3.10 or later, you can reproduce the same queue results locally.

```bash
git clone https://github.com/ajhcs/computable-systems-engineering.git
cd computable-systems-engineering
python3 scripts/queueing.py examples/queueing/service-pool.json --required Replay --required Stationary
```

The JSON report gives `supplied_cohort_mean_wait` as `5/3` minutes and `mean_wait` as `1/6` minute. See the [queue model](docs/queue-analysis.md) for the assumptions behind each result.

### Try it with Codex

Open the checkout in Codex and start a new conversation. The repository registers all eleven skills in `.agents/skills/`. The station example includes everything you need for this question.

> Use the water-sampling station example. Walk me through the unreadable-label hold. Who provides the correction, what stays on hold, and who has authority to release it? Cite the model and flag anything it leaves open.

Compare the answer with the [recovery exchanges](examples/readme-showcase/README.md#label-recovery). The operator supplies corrected identification. The model leaves reconciliation authority and policy open.

### Run the receipt check locally

For native SysML checks, use Linux with Python 3.10+ and a JDK providing both `java` and `javac` 21+. From the repository root, install the [pinned OMG pilot parser](docs/sysml-v2-profile.md#install-and-run) and check all three requirements in the [saved scope](examples/engineering-gallery/water-sampling/scope.json).

```bash
python3 scripts/install_sysml_parser.py
station=examples/engineering-gallery/water-sampling
python3 scripts/sysml.py "$station/station.sysml" --review \
  --manifest "$station/scope.json" --evidence "$station/evidence-pass.json"
```

All three checks should pass. Keep the same model and scope for the late case.

```bash
python3 scripts/sysml.py "$station/station.sysml" --review \
  --manifest "$station/scope.json" --evidence "$station/evidence-late.json"
```

Expect exit code **1**, `R_CORRELATION__correlation: fail`, and a counterexample naming `W001`. The [station walkthrough](examples/engineering-gallery/water-sampling/README.md) also covers missing receipts, unfinished observations and a separate finite model.

### Using the skills outside this checkout

The [local Codex plugin](docs/technical-guide.md#use-the-skills) bundles the skills and checkers. If your configured marketplace offers CSE, [install the complete package](docs/plugin-packaging.md) and start a new conversation.

For an installed or read-only runtime, set `CSE_SYSML_CACHE` to a private writable directory outside the plugin before parser installation and use the same setting for checks. The checkout defaults to `.cache/sysml`.

## Choose a skill

Each skill works independently. A concept or a single scenario can be the whole deliverable.

| What do you need to decide? | Start with |
| --- | --- |
| Which activities and views need to change together? | [Coordinate engineering work](skills/coordinate-engineering-work/SKILL.md) |
| Which alternatives could meet the need? | [Develop a system concept](skills/develop-system-concept/SKILL.md) |
| Who operates and supports the system across its lifecycle? | [Develop a concept of operations (CONOPS)](skills/develop-conops/SKILL.md) |
| What happens during a handoff, exception or recovery? | [Develop operational scenarios](skills/develop-operational-scenarios/SKILL.md) |
| How do functions, parts and interfaces fit together? | [Develop system architecture](skills/develop-system-architecture/SKILL.md) |
| Can two measurements share a baseline? | [Define engineering measures](skills/define-engineering-measures/SKILL.md) |
| How will we verify a requirement or validate intended use? | [Plan engineering evidence](skills/plan-engineering-evidence/SKILL.md) |
| How long do jobs wait under this workload? | [Analyze queues](skills/analyze-queues/SKILL.md) |
| Which failure combinations or shared causes matter? | [Analyze system failures](skills/analyze-system-failures/SKILL.md) |
| Does the wording preserve agreed terms, units and obligations? | [Check engineering language](skills/check-engineering-language/SKILL.md) |
| Which editable view will help a reader inspect the model? | [Generate engineering diagrams](skills/generate-engineering-diagrams/SKILL.md) |

## How the work fits together

1. **State the decision.** Identify the governing sources, accepted constraints and open questions. The engineer decides changes to intent, thresholds and responsibilities.
2. **Keep one model.** New recorded concepts, operations and scenarios use textual SysML v2. Keep each view linked to the same revision and element IDs. Existing version-1 JSON workflows remain available.
3. **Save the review scope separately.** Record which obligations must pass before reviewing the candidate. A diagram can omit detail for readability while the review still covers every required check.
4. **Inspect the result.** Check the actual report, diagram or code against the sources. Record failures, assumptions and missing evidence alongside the successful checks.

[Illustrated overview](assets/readme/cse-overview.png) · [Editable SVG](assets/readme/cse-overview.svg) · [Meaning and context](docs/meaning-context.md) · [Concept review](docs/concept-review.md) · [Human tasks](docs/human-task-review.md) · [Ownership](docs/ownership-review.md)

### What a result tells you

| Evidence | What it supports |
| --- | --- |
| A parsed model and draft checks | The supplied model meets the selected syntax, reference and structural checks. |
| A passing check on observations | The supplied observations meet the named rule under the stated conditions. |
| A reachable failure in a finite model | A specific sequence allowed by the authored guards and effects leads to the failure. |
| An engineering decision | The responsible engineer judges whether the evidence covers the intended use and remaining risks. |

**Every required check must pass.** A failed check identifies a problem. Unknown, unsupported, incomplete, unrun or errored checks leave the review unresolved. A plan describes evidence still to collect. A synthetic trace tests a rule. Neither demonstrates field performance.

CSE checks a [defined subset of SysML](docs/sysml-v2-profile.md). It cannot execute arbitrary scenarios or certify a design. Hashes help detect changed inputs against a retained copy. They do not authenticate approvals. See the [limits of local review](docs/protected-runner.md) and [measured omissions in a small drafting study](docs/context-generation-comparison.md).

### Analyze a connected engineering question

- **Behavior.** Check [samples and correlated events](docs/behavior-review.md) against observations. Explore [finite paths](docs/verifier-v2.md) with explicitly authored states, guards and effects.
- **Quantities.** Check [calculations, units and flows](docs/engineering-analysis.md), [coupled calculations](docs/coupled-calculations.md), [measure definitions](docs/measurement-definitions.md) or [observations](docs/observation-validation.md).
- **Operations.** Inspect [queue assumptions](docs/queue-analysis.md), [fault trees and FMEA](docs/failure-analysis.md), or [selected word limits](docs/prose-checks.md) in operating instructions.

### Retrieve the meaning needed for a question

In the [handoff example](examples/meaning-context/README.md), sending starts the exchange. Acknowledgment completes it. The [context guide](docs/meaning-context.md#retrieve-an-assembled-view) shows how to retrieve the relevant identities, conditions, evidence and gaps. For directly authored traces, check the [sampled-trace input format](docs/behavior-review.md#discover-the-sampled-trace-input-contract) before supplying observations.

### See the system you actually selected

Two receivers can have the same type and port names. The [configuration review](docs/configuration-review.md) follows the actual endpoint paths and compares them with a [saved selection](examples/configuration-review/connected/scope.json).

[![The current system contains a sensor whose output connects to the external receiver named enterprise.](assets/readme/connected-context.png)](assets/readme/connected-overview.svg)

This [synthetic model](examples/configuration-review/connected/README.md) also contains a historical system and another receiver. The illustration shortens labels and omits multiplicity. The line records an undirected connection. Flow direction and protocol compatibility remain open.

[Checked system view](examples/configuration-review/connected/generated/system.svg) · [HTML reader](examples/configuration-review/connected/generated/index.html) · [View ledger](examples/configuration-review/connected/generated/view.json) · [Recheck a saved view](docs/configuration-system-view.md) · [Physical composition workbench in development](docs/workbench/README.md#choose-a-physical-composition-operation)

## Examples you can open and inspect

### Understand the work

[![Station functions include sample intake, handoff records, sample release and station maintenance.](examples/engineering-gallery/water-sampling/generated/overview.png)](examples/engineering-gallery/water-sampling/README.md)

Open the [full tree](examples/engineering-gallery/water-sampling/generated/function-tree/index.html) locally. Follow the [station ledger](examples/engineering-gallery/water-sampling/semantic-ledger.json) to trace functions to the model. The [gallery guide](examples/engineering-gallery/README.md) explains how to open full-size HTML views locally.

### See the effect of a concrete check

Return to the [receipt timeline](#receipt-deadlines) or expand the seven other examples. Each preview links to source files, editable SVGs and text alternatives. These explanatory views use fictional data. On narrow screens, open the [scrollable reader](examples/readme-showcase/generated/index.html) locally with its sibling files.

<details>
<summary>Explore handoffs, responsibilities, limits and alternatives</summary>

#### Normal handoffs

[![Four ordered exchanges among an operator, the station and a courier.](examples/readme-showcase/generated/01-normal-handoffs.png)](examples/readme-showcase/README.md#normal-handoffs)

#### Missing-label recovery

[![The container stays on hold until identification is corrected and the station confirms reconciliation.](examples/readme-showcase/generated/02-label-recovery.png)](examples/readme-showcase/README.md#label-recovery)

#### Responsibilities

[![Five selected assignments link people or equipment to station functions. The courier has no recorded assignment.](examples/readme-showcase/generated/03-responsibilities.png)](examples/readme-showcase/README.md#responsibilities)

#### Needs and requirements

[![Six typed links connect stakeholder needs, requirements and use cases. The duration requirement lacks a scenario link.](examples/readme-showcase/generated/04-need-traces.png)](examples/readme-showcase/README.md#need-traces)

#### Quantity bounds

[![At recorded receipt, an observed four seconds meets the quantity limit and five seconds exceeds it.](examples/readme-showcase/generated/06-quantity-bound.png)](examples/readme-showcase/README.md#quantity-bound)

#### A blocked handoff

[![A contradictory guard prevents completion in a separately authored finite model.](examples/readme-showcase/generated/07-blocked-handoff.png)](examples/readme-showcase/README.md#blocked-handoff)

#### Alternative approaches

[![Paper and laptop workflows for a tool library have different assumptions and open evidence needs.](examples/readme-showcase/generated/08-tool-library.png)](examples/readme-showcase/README.md#tool-library)

</details>

[All eight examples](examples/readme-showcase/README.md) · [Reproduce the examples](examples/readme-showcase/README.md#meaning-and-reproduction) · [Review the gallery method](docs/gallery-method.md) · [Browse visual references](docs/reference-library.md)

## Reusable engineering components

Search the [1,076 components](docs/component-library.md), inspect an exact ID, then export to a new directory outside the checkout. Edit geometry in the SVG master and change labels or placement in Draw.io.

```bash
python3 scripts/icons.py list --query pulley
python3 scripts/icons.py show mech-pulley-variant-c
python3 scripts/icons.py export --format drawio --ids mech-pulley-variant-c --out ../cse-presentation
```

[Palette PDF](assets/engineering-library/palette.pdf) · [Editable overview](assets/engineering-library/palette.svg) · [Component index](assets/engineering-library/index.json) · [Draw.io library](assets/engineering-library/integrations/drawio/cse-all.xml) · [Kernspan adapter](assets/engineering-library/integrations/kernspan/README.md) · [Selection and export](docs/component-agent-review.md)

## Keep the work connected as it grows

Save the model revision, review scope and evidence with each decision. After a change, [trace affected dependencies](docs/impact-analysis.md), repeat their checks and [verify saved outputs](docs/artifact-freshness.md). If coverage is uncertain, recheck the full scope. Keep private sources, models and credentials out of Git.

## Explore further

- [Technical guide](docs/technical-guide.md) and [first concept and scenario](docs/end-user-test.md)
- [Capability matrix](docs/capability-completion.md), [verification design](docs/model-and-verification.md) and [engineering brief](docs/first-version-brief.md)
- [Contributing](CONTRIBUTING.md), [release history](docs/release-handoff.md) and [hosted package submission](docs/chatgpt-submission.md)

For development, install the parser as above, then run the regression suite in a virtual environment with the [pinned analysis dependencies](requirements-analysis.txt).

```bash
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements-analysis.txt
python3 scripts/check.py --require-sysml
```

Project code is [MIT licensed](LICENSE). The downloaded parser, bundled fonts and attributed third-party material retain their own licenses and notices.
