# Retrospective: run8

## Funnel

| Stage | Findings |
|---|---|
| analysed | 3 |
| cause_confirmed | 3 |
| generation_supported | 3 |
| plan_valid | 3 |
| generated | 3 |
| build_passed | 3 |
| published | 0 |

## Coverage

Denominator: 3 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 3 | 100% |
| abstentions | 0 | 0% |
| published | 0 | 0% |

Actions taken: `repair_for_review` 3

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **org.woheller69.whobird.debug_54.apk/checkModels** ended at `validated`
- **org.woheller69.whobird.debug_54.apk/lambda$downloadModels$10** ended at `validated`
- **org.woheller69.whobird.debug_54.apk/lambda$downloadModels$4** ended at `validated`

## Stage history of findings run before

- org.woheller69.whobird.debug_54.apk/checkModels: adjudication → adjudication → analysis → generation → validated → validated
- org.woheller69.whobird.debug_54.apk/lambda$downloadModels$10: adjudication → adjudication → build → generation → validated → validated
- org.woheller69.whobird.debug_54.apk/lambda$downloadModels$4: adjudication → adjudication → analysis → generation → validated → validated

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 3 | 0 | 2.0 | 0 | 0 |
| adjudication.correction | 3 | 0 | 1.1 | 0 | 0 |
| code_generation.coordinated_file | 5 | 0 | 1.8 | 0 | 0 |
| evidence_extraction | 4 | 0 | 3.7 | 0 | 0 |
| external_research.research | 3 | 3 | 0.0 | 0 | 0 |
| external_research.synthesis | 3 | 3 | 0.0 | 0 | 0 |
| patch_planning | 3 | 0 | 1.1 | 0 | 0 |
| pr_generation.maintainer_summary | 3 | 0 | 0.4 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
