# Retrospective: run7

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

Actions taken: `repair_unattended` 3

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **org.woheller69.whobird.debug_54.apk/checkModels** ended at `validated`
- **org.woheller69.whobird.debug_54.apk/lambda$downloadModels$10** ended at `validated`
- **org.woheller69.whobird.debug_54.apk/lambda$downloadModels$4** ended at `validated`

## No longer seen when the same finding ran again

- org.woheller69.whobird.debug_54.apk/checkModels: `generation:semantic:stored_derived_value_changed` (last in run6; now ends at `validated`)
- org.woheller69.whobird.debug_54.apk/lambda$downloadModels$10: `generation:semantic:stored_derived_value_changed` (last in run6; now ends at `validated`)
- org.woheller69.whobird.debug_54.apk/lambda$downloadModels$4: `generation:semantic:obsolete_checked_exception_catch` (last in run6; now ends at `validated`)
- org.woheller69.whobird.debug_54.apk/lambda$downloadModels$4: `generation:semantic:stored_derived_value_changed` (last in run6; now ends at `validated`)

## Stage history of findings run before

- org.woheller69.whobird.debug_54.apk/checkModels: adjudication → adjudication → adjudication → analysis → generation → validated
- org.woheller69.whobird.debug_54.apk/lambda$downloadModels$10: adjudication → adjudication → adjudication → build → generation → validated
- org.woheller69.whobird.debug_54.apk/lambda$downloadModels$4: adjudication → adjudication → adjudication → analysis → generation → validated

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 3 | 3 | 0.0 | 0 | 0 |
| code_generation.coordinated_file | 3 | 0 | 1.3 | 0 | 0 |
| code_generation.coordinated_file.shape_retry | 1 | 0 | 0.4 | 0 | 0 |
| evidence_extraction | 3 | 3 | 0.0 | 0 | 0 |
| external_research.research | 3 | 3 | 0.0 | 0 | 0 |
| external_research.synthesis | 3 | 3 | 0.0 | 0 | 0 |
| patch_planning | 3 | 0 | 0.8 | 0 | 0 |
| pr_generation.maintainer_summary | 3 | 0 | 0.4 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
