# Retrospective: run5

## Funnel

| Stage | Findings |
|---|---|
| analysed | 3 |
| cause_confirmed | 3 |
| generation_supported | 3 |
| plan_valid | 3 |
| generated | 1 |
| build_passed | 0 |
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

- **org.woheller69.whobird.debug_54.apk/checkModels** ended at `analysis`
  - `analysis:safe_internal_digest_migration` — open `error_solutions/evidence_reviews/org.woheller69.whobird.debug_54.apk/0_checkModels_evidence.json`
- **org.woheller69.whobird.debug_54.apk/lambda$downloadModels$10** ended at `build`
  - `build:original_finding_source_predicate_still_present` — open `application_results/build_validation/c1b04143bc5b/production/logs/projects/e6c7c1718d.log`
    > original_finding_source_predicate_still_present
- **org.woheller69.whobird.debug_54.apk/lambda$downloadModels$4** ended at `analysis`
  - `analysis:safe_internal_digest_migration` — open `error_solutions/evidence_reviews/org.woheller69.whobird.debug_54.apk/2_lambda_downloadModels_4_evidence.json`

## New failure signatures

- `analysis:safe_internal_digest_migration` — 1 run(s)

## Recurring across runs

- `build:original_finding_source_predicate_still_present` — 2 run(s)

## Reappeared after being absent

- `build:original_finding_source_predicate_still_present` — 2 run(s)

## No longer seen when the same finding ran again

- org.woheller69.whobird.debug_54.apk/checkModels: `adjudication:no_safe_fix` (last in run4; now ends at `analysis`)
- org.woheller69.whobird.debug_54.apk/lambda$downloadModels$10: `adjudication:no_safe_fix` (last in run4; now ends at `build`)
- org.woheller69.whobird.debug_54.apk/lambda$downloadModels$4: `adjudication:no_safe_fix` (last in run4; now ends at `analysis`)

## Verdict changed since an earlier run

- org.woheller69.whobird.debug_54.apk/lambda$downloadModels$10: abstained (`adjudication`, run4) → proposed (`build`); the model was given identical evidence, so the flip is model variance.

## Stage history of findings run before

- org.woheller69.whobird.debug_54.apk/checkModels: adjudication → adjudication → adjudication → analysis
- org.woheller69.whobird.debug_54.apk/lambda$downloadModels$10: adjudication → adjudication → adjudication → build
- org.woheller69.whobird.debug_54.apk/lambda$downloadModels$4: adjudication → adjudication → adjudication → analysis

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 3 | 3 | 0.0 | 0 | 0 |
| code_generation.single_method | 3 | 0 | 0.3 | 0 | 0 |
| evidence_extraction | 3 | 3 | 0.0 | 0 | 0 |
| external_research.research | 3 | 3 | 0.0 | 0 | 0 |
| external_research.synthesis | 3 | 3 | 0.0 | 0 | 0 |
| patch_planning | 3 | 0 | 1.1 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
