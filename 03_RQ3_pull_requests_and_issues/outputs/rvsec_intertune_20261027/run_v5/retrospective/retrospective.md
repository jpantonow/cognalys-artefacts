# Retrospective: run_v5

## Funnel

| Stage | Findings |
|---|---|
| analysed | 1 |
| cause_confirmed | 1 |
| generation_supported | 1 |
| plan_valid | 1 |
| generated | 1 |
| build_passed | 1 |
| published | 0 |

## Coverage

Denominator: 1 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 1 | 100% |
| abstentions | 0 | 0% |
| published | 0 | 0% |

Actions taken: `repair_for_review` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **dev.skye.intertune.debug_96.apk/hash** ended at `validated`

## No longer seen when the same finding ran again

- dev.skye.intertune.debug_96.apk/hash: `generation:semantic:unintended_behavior_change` (last in run_v4; now ends at `validated`)

## Stage history of findings run before

- dev.skye.intertune.debug_96.apk/hash: generation → validated → generation → validated

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 2 | 2 | 0.0 | 0 | 0 |
| code_generation.behavior_review | 6 | 0 | 11.7 | 0 | 0 |
| code_generation.coordinated_file | 6 | 0 | 8.2 | 0 | 0 |
| evidence_extraction | 4 | 4 | 0.0 | 0 | 0 |
| external_research.research | 4 | 4 | 0.0 | 0 | 0 |
| external_research.synthesis | 4 | 4 | 0.0 | 0 | 0 |
| patch_planning | 2 | 0 | 2.8 | 0 | 0 |
| pr_generation.maintainer_summary | 2 | 0 | 0.4 | 0 | 0 |
| solutions.base_port | 1 | 0 | 0.4 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
