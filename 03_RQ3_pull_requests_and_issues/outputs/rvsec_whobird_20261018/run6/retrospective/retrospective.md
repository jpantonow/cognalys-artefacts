# Retrospective: run6

## Funnel

| Stage | Findings |
|---|---|
| analysed | 3 |
| cause_confirmed | 3 |
| generation_supported | 3 |
| plan_valid | 3 |
| generated | 0 |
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

- **org.woheller69.whobird.debug_54.apk/checkModels** ended at `generation`
  - `generation:semantic:stored_derived_value_changed` — open `error_solutions/coordinated_drafts/org.woheller69.whobird.debug_54.apk/0_checkModels/semantic_validation.json`
    > the patch changes MessageDigest.getInstance("MD5"), and the value it derives is compared with a value fixed in the source (app/src/main/java/org/tensorflow/lite/examples/soundclassifier/Downloader.jav
  - `generation:semantic:stored_derived_value_changed` — open `error_solutions/coordinated_drafts/org.woheller69.whobird.debug_54.apk/0_checkModels/semantic_validation.json`
    > the patch changes MessageDigest.getInstance("MD5"), and the value it derives is compared with a value fixed in the source (app/src/main/java/org/tensorflow/lite/examples/soundclassifier/Downloader.jav
  - `generation:semantic:stored_derived_value_changed` — open `error_solutions/coordinated_drafts/org.woheller69.whobird.debug_54.apk/0_checkModels/semantic_validation.json`
    > the patch changes MessageDigest.getInstance("MD5"), and the value it derives is compared with a value fixed in the source (app/src/main/java/org/tensorflow/lite/examples/soundclassifier/Downloader.jav
- **org.woheller69.whobird.debug_54.apk/lambda$downloadModels$10** ended at `generation`
  - `generation:semantic:stored_derived_value_changed` — open `error_solutions/coordinated_drafts/org.woheller69.whobird.debug_54.apk/1_lambda_downloadModels_10/semantic_validation.json`
    > the patch changes MessageDigest.getInstance("MD5"), and the value it derives is compared with a value fixed in the source (app/src/main/java/org/tensorflow/lite/examples/soundclassifier/Downloader.jav
  - `generation:semantic:stored_derived_value_changed` — open `error_solutions/coordinated_drafts/org.woheller69.whobird.debug_54.apk/1_lambda_downloadModels_10/semantic_validation.json`
    > the patch changes MessageDigest.getInstance("MD5"), and the value it derives is compared with a value fixed in the source (app/src/main/java/org/tensorflow/lite/examples/soundclassifier/Downloader.jav
  - `generation:semantic:stored_derived_value_changed` — open `error_solutions/coordinated_drafts/org.woheller69.whobird.debug_54.apk/1_lambda_downloadModels_10/semantic_validation.json`
    > the patch changes MessageDigest.getInstance("MD5"), and the value it derives is compared with a value fixed in the source (app/src/main/java/org/tensorflow/lite/examples/soundclassifier/Downloader.jav
- **org.woheller69.whobird.debug_54.apk/lambda$downloadModels$4** ended at `generation`
  - `generation:semantic:stored_derived_value_changed` — open `error_solutions/coordinated_drafts/org.woheller69.whobird.debug_54.apk/2_lambda_downloadModels_4/semantic_validation.json`
    > the patch changes MessageDigest.getInstance("MD5"), and the value it derives is compared with a value fixed in the source (app/src/main/java/org/tensorflow/lite/examples/soundclassifier/Downloader.jav
  - `generation:semantic:stored_derived_value_changed` — open `error_solutions/coordinated_drafts/org.woheller69.whobird.debug_54.apk/2_lambda_downloadModels_4/semantic_validation.json`
    > the patch changes MessageDigest.getInstance("MD5"), and the value it derives is compared with a value fixed in the source (app/src/main/java/org/tensorflow/lite/examples/soundclassifier/Downloader.jav
  - `generation:semantic:obsolete_checked_exception_catch` — open `error_solutions/coordinated_drafts/org.woheller69.whobird.debug_54.apk/2_lambda_downloadModels_4/semantic_validation.json`
    > IOException; NoSuchAlgorithmException

## New failure signatures

- `generation:semantic:obsolete_checked_exception_catch` — 1 run(s)
- `generation:semantic:stored_derived_value_changed` — 1 run(s)

## No longer seen when the same finding ran again

- org.woheller69.whobird.debug_54.apk/checkModels: `analysis:safe_internal_digest_migration` (last in run5; now ends at `generation`)
- org.woheller69.whobird.debug_54.apk/lambda$downloadModels$10: `build:original_finding_source_predicate_still_present` (last in run5; now ends at `generation`)
- org.woheller69.whobird.debug_54.apk/lambda$downloadModels$4: `analysis:safe_internal_digest_migration` (last in run5; now ends at `generation`)

## Verdict changed since an earlier run

- org.woheller69.whobird.debug_54.apk/checkModels: abstained (`adjudication`, run4) → proposed (`generation`); the model was given identical evidence, so the flip is model variance.
- org.woheller69.whobird.debug_54.apk/lambda$downloadModels$4: abstained (`adjudication`, run4) → proposed (`generation`); the model was given identical evidence, so the flip is model variance.

## Stage history of findings run before

- org.woheller69.whobird.debug_54.apk/checkModels: adjudication → adjudication → adjudication → analysis → generation
- org.woheller69.whobird.debug_54.apk/lambda$downloadModels$10: adjudication → adjudication → adjudication → build → generation
- org.woheller69.whobird.debug_54.apk/lambda$downloadModels$4: adjudication → adjudication → adjudication → analysis → generation

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 3 | 3 | 0.0 | 0 | 0 |
| code_generation.coordinated_file | 9 | 0 | 4.0 | 0 | 0 |
| code_generation.coordinated_file.shape_retry | 4 | 0 | 1.6 | 0 | 0 |
| evidence_extraction | 3 | 3 | 0.0 | 0 | 0 |
| external_research.research | 3 | 3 | 0.0 | 0 | 0 |
| external_research.synthesis | 3 | 3 | 0.0 | 0 | 0 |
| patch_planning | 3 | 0 | 0.9 | 0 | 0 |
| patch_planning.correction | 1 | 0 | 0.2 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
