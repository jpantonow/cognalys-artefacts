# Retrospective: subset_policy

## Funnel

| Stage | Findings |
|---|---|
| analysed | 4 |
| cause_confirmed | 4 |
| generation_supported | 4 |
| plan_valid | 4 |
| generated | 1 |
| build_passed | 0 |
| published | 0 |

## Coverage

Denominator: 4 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 4 | 100% |
| abstentions | 0 | 0% |
| published | 0 | 0% |

Actions taken: `repair_for_review` 4

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **app.michaelwuensch.bitbanana_79.apk/encodePbkdf2** ended at `generation`
  - `generation:semantic:symbol_not_declared_in_repository` — open `error_solutions/coordinated_drafts/app.michaelwuensch.bitbanana_79.apk/0_encodePbkdf2/semantic_validation.json`
    > UtilFunctions declares no static isMarkedAppLockVerifier(...); UtilFunctions declares no static migrateLegacyAppLockVerifier(...)
  - `generation:semantic:stored_derived_value_changed` — open `error_solutions/coordinated_drafts/app.michaelwuensch.bitbanana_79.apk/0_encodePbkdf2/semantic_validation.json`
    > the patch changes SecretKeyFactory.getInstance("PBKDF2WithHmacSHA1"), and the value it derives is stored (app/src/main/java/app/michaelwuensch/bitbanana/appLock/PinSetupActivity.java:103: .putString(P
- **app.michaelwuensch.bitbanana_79.apk/encodePbkdf2** ended at `generation`
  - `generation:semantic:stored_derived_value_changed` — open `error_solutions/coordinated_drafts/app.michaelwuensch.bitbanana_79.apk/1_encodePbkdf2/semantic_validation.json`
    > the patch changes SecretKeyFactory.getInstance("PBKDF2WithHmacSHA1"), and the value it derives is stored (app/src/main/java/app/michaelwuensch/bitbanana/appLock/PinSetupActivity.java:103: .putString(P
  - `generation:semantic:obsolete_checked_exception_catch` — open `error_solutions/coordinated_drafts/app.michaelwuensch.bitbanana_79.apk/1_encodePbkdf2/semantic_validation.json`
    > GeneralSecurityException; IOException
  - `generation:semantic:obsolete_checked_exception_catch` — open `error_solutions/coordinated_drafts/app.michaelwuensch.bitbanana_79.apk/1_encodePbkdf2/semantic_validation.json`
    > GeneralSecurityException; IOException
- **com.gelakinetic.mtgfam_99.apk/fetch** ended at `generation`
  - `generation:semantic:checked_exception_not_propagated` — open `error_solutions/coordinated_drafts/com.gelakinetic.mtgfam_99.apk/3_fetch/semantic_validation.json`
    > IOException
- **org.cry.otp_31.apk/<init>** ended at `build`
  - `build:original_finding_source_predicate_still_present` — open `application_results/build_validation/9da181fd6978/production/logs/projects/9cbdd5e126.log`
    > original_finding_source_predicate_still_present

## Recurring across runs

- `generation:semantic:stored_derived_value_changed` — 5 run(s)
- `build:original_finding_source_predicate_still_present` — 5 run(s)
- `generation:semantic:symbol_not_declared_in_repository` — 4 run(s)
- `generation:semantic:checked_exception_not_propagated` — 4 run(s)
- `generation:semantic:obsolete_checked_exception_catch` — 3 run(s)

## Reappeared after being absent

- `build:original_finding_source_predicate_still_present` — 5 run(s)
- `generation:semantic:checked_exception_not_propagated` — 4 run(s)
- `generation:semantic:symbol_not_declared_in_repository` — 4 run(s)

## No longer seen when the same finding ran again

- app.michaelwuensch.bitbanana_79.apk/encodePbkdf2: `generation:semantic:user_option_neutralized` (last in subset_gates; now ends at `generation`)

## Stage history of findings run before

- app.michaelwuensch.bitbanana_79.apk/encodePbkdf2: validated → apply → crashed → validated → generation → generation
- app.michaelwuensch.bitbanana_79.apk/encodePbkdf2: crashed → validated → crashed → build → generation → generation
- com.gelakinetic.mtgfam_99.apk/fetch: adjudication → validated → crashed → adjudication → validated → generation
- org.cry.otp_31.apk/<init>: generation → analysis → build → crashed → build → build

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 4 | 2 | 1.6 | 0 | 0 |
| adjudication.correction | 1 | 1 | 0.0 | 0 | 0 |
| code_generation.coordinated_file | 34 | 0 | 18.4 | 0 | 0 |
| code_generation.coordinated_file.shape_retry | 1 | 0 | 0.4 | 0 | 0 |
| detector_rule_proposal | 2 | 0 | 2.1 | 0 | 0 |
| evidence_extraction | 4 | 2 | 1.3 | 0 | 0 |
| external_research.research | 8 | 8 | 0.0 | 0 | 0 |
| external_research.synthesis | 8 | 8 | 0.0 | 0 | 0 |
| patch_planning | 4 | 0 | 2.7 | 0 | 0 |
| patch_planning.correction | 1 | 0 | 1.1 | 0 | 0 |
| pr_generation.maintainer_summary | 1 | 0 | 0.2 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
