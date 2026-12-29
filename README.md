# Baseframe TPM Workspace

Baseframe TPM Workspace is an agent starter for technical program managers and engineering leads who run developer documentation, CMS, and content platform programs. It includes seven workflow guides, report and decision templates, a sample migration, and a Python command-line tool for weekly reports and capacity calculations.

## Why I built it

In a documentation migration, the tracker might still show a release blocker while a team chat says the work is ready. The delivery forecast can move even though the approved baseline stays the same. A useful weekly review has to preserve both dates, show where the sources disagree, and make it clear who can resolve the issue.

I also wanted capacity planning to inform delivery decisions. The workspace turns individual schedules, holidays, PTO, and overhead into engineer-hours. It then compares that time against demand from strategic initiatives, keeping the lights on (KTLO), and operational excellence. The CMS decision workflow gives teams a common set of requirements and costs for comparing a rebuild, a structured CMS, and a hosted documentation platform.

## See it in action

The fictional developer portal migration includes a redirect blocker, a pending pilot decision, and a four-day gap between the approved baseline and the current forecast. Its eight-engineer capacity plan shows **224 available hours, 212 hours of demand, and 12 hours of headroom**.

- [Sample weekly review](weekly-report.md)
- [Sample capacity plan](capacity-report.md)
- [CMS investment decision template](decision.md)

## Start in ChatGPT or Codex

1. [Download or open the full workspace bundle](Baseframe_TPM_Workspace.zip) and unzip it. It includes the seven agent skills, templates, sample data and tests.
2. For ChatGPT Workspace Agents, follow the extracted README and use the included builder prompt. For Codex, open the extracted folder as a workspace.
3. Use the first-run prompt below and compare with the sample reports.

> Run a weekly review for DEMO-DOCS through November 27, 2026, Pacific Time. Use only the fictional fixture. Include baseline versus forecast, the blocker and any contradictory evidence, the decision due, and next actions. Then calculate capacity in engineer-hours and show headroom.

| Ask for | What the workspace produces |
| --- | --- |
| Onboard a migration or take over an active program | Project registration, source ownership, baseline, dependencies and gaps |
| Daily snapshot or weekly review | Status, risks, decisions, owners, dates and linked evidence |
| Capacity plan | Engineer-hours for strategic initiatives, KTLO, and operational excellence |
| CMS build-versus-buy | Common cost and feature comparisons, assumptions and decision conditions |
| Follow-up | A recipient-ready draft grounded in the project record |
| Launch readiness or closeout | Gate evidence, unresolved obligations and acceptance ownership |

## Local verification

From the extracted workspace, you can run the demo using Python 3.10+ and the standard library.

```bash
python3 workspace.py validate examples/demo.json
python3 workspace.py weekly examples/demo.json
python3 workspace.py capacity examples/demo.json
python3 -m unittest discover -s tests
```

The local commands validate and render a point-in-time export. You can run them without a ChatGPT agent or any connectors. Hosted agent setup and live connector testing happen in your workspace. Use the evidence rules in the skills for live reconciliation and historical reporting.

For a live pilot, map your exact issue tracker, decision register, evidence sources and report destination inside an approved workspace. Use the source map and acceptance checks in the workspace bundle. The sample outputs are generated from the fictional inputs and require no connectors.



## Product case study

**User and job:** technical program leads coordinating content-platform delivery need to know whether a milestone is credible, reconcile conflicting status and surface capacity gaps.

**MVP trade-off:** a transparent Python CLI and evidence-linked files before live tracker integrations. Validate a point-in-time export, then render weekly and capacity reports; human owners resolve contradictions and authorize actions. Inspect [source](workspace.py), [fixture](demo.json), [weekly report](weekly-report.md) and [capacity report](capacity-report.md). The full agent workflow is distributed in the ZIP; the CLI does not demonstrate live connectors or autonomous execution.

**Proposed pilot measures:** preparation time, unsupported status claims, decisions with evidence and forecast accuracy. Establish a baseline and record results before claiming impact. The sample outputs use fictional inputs.
