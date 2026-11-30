# Retrospective: subset_revisao_lacunas_v7

## Funnel

| Stage | Findings |
|---|---|
| analysed | 1 |
| cause_confirmed | 1 |
| generation_supported | 1 |
| plan_valid | 1 |
| generated | 1 |
| build_passed | 1 |
| published | 1 |

## Coverage

Denominator: 1 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 1 | 100% |
| abstentions | 0 | 0% |
| published | 1 | 100% |

Actions taken: `repair_for_review` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **org.fedorahosted.freeotp_48.apk/encrypt** ended at `published`

## Stage history of findings run before

- org.fedorahosted.freeotp_48.apk/encrypt: validated → generation → generation → generation → validated → published

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 2 | 2 | 0.0 | 0 | 0 |
| adjudication.correction | 2 | 2 | 0.0 | 0 | 0 |
| code_generation.behavior_review | 5 | 0 | 4.5 | 0 | 0 |
| code_generation.coordinated_file | 12 | 0 | 10.2 | 0 | 0 |
| code_generation.coordinated_file.shape_retry | 1 | 0 | 0.4 | 0 | 0 |
| evidence_extraction | 2 | 2 | 0.0 | 0 | 0 |
| external_research.research | 4 | 4 | 0.0 | 0 | 0 |
| external_research.synthesis | 4 | 4 | 0.0 | 0 | 0 |
| patch_planning | 2 | 0 | 0.9 | 0 | 0 |
| patch_planning.correction | 2 | 0 | 2.4 | 0 | 0 |
| pr_generation.maintainer_summary | 1 | 0 | 0.2 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
