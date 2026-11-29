# Retrospective: subset_gates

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
  - `generation:semantic:stored_derived_value_changed` — open `error_solutions/coordinated_drafts/app.michaelwuensch.bitbanana_79.apk/0_encodePbkdf2/semantic_validation.json`
    > the patch changes PBEKeySpec(password,salt,iterations,bytes*8), and the value it derives is stored (app/src/main/java/app/michaelwuensch/bitbanana/appLock/PinSetupActivity.java:103: .putString(PrefsUt
- **app.michaelwuensch.bitbanana_79.apk/encodePbkdf2** ended at `generation`
  - `generation:semantic:user_option_neutralized` — open `error_solutions/coordinated_drafts/app.michaelwuensch.bitbanana_79.apk/1_encodePbkdf2/semantic_validation.json`
    > the patch keeps an option's check but removes what the option turned on, so users who enabled it silently lose that behaviour: if (PrefsUtil.isEmergencyPinEnabled()): hashedValue no longer exist. Keep
  - `generation:semantic:stored_derived_value_changed` — open `error_solutions/coordinated_drafts/app.michaelwuensch.bitbanana_79.apk/1_encodePbkdf2/semantic_validation.json`
    > the patch changes SecretKeyFactory.getInstance("PBKDF2WithHmacSHA1"), and the value it derives is stored (app/src/main/java/app/michaelwuensch/bitbanana/appLock/PinSetupActivity.java:103: .putString(P
  - `generation:semantic:obsolete_checked_exception_catch` — open `error_solutions/coordinated_drafts/app.michaelwuensch.bitbanana_79.apk/1_encodePbkdf2/semantic_validation.json`
    > GeneralSecurityException; IOException
- **github.paroj.dsub2000_217.apk/<init>** ended at `apply`
  - `apply:original_code_absent_from_base_branch` — open `application_results/execution_report.json`
    > ORIGINAL_CODE_ABSENT_FROM_BASE_BRANCH
- **systems.sieber.droid_scep_7.apk/CertReq** ended at `generation`
  - `generation:semantic:caller_supplied_value_overridden` — open `error_solutions/coordinated_drafts/systems.sieber.droid_scep_7.apk/2_CertReq/semantic_validation.json`
    > the patch replaces a value the caller or the user chose with one the patch picks, so existing choices silently stop taking effect: isKeyLen: int keyLength = isKeyLen == 3072 ? 3072 : 4096;. Keep honou

## New failure signatures

- `generation:semantic:caller_supplied_value_overridden` — 1 run(s)
- `generation:semantic:user_option_neutralized` — 1 run(s)

## Recurring across runs

- `apply:original_code_absent_from_base_branch` — 6 run(s)
- `generation:semantic:stored_derived_value_changed` — 4 run(s)
- `generation:semantic:obsolete_checked_exception_catch` — 2 run(s)

## Reappeared after being absent

- `generation:semantic:obsolete_checked_exception_catch` — 2 run(s)

## No longer seen when the same finding ran again

- app.michaelwuensch.bitbanana_79.apk/encodePbkdf2: `build:unreported exception ioexception must be caught or declared to be thrown` (last in run2; now ends at `generation`)

## Stage history of findings run before

- app.michaelwuensch.bitbanana_79.apk/encodePbkdf2: build → validated → apply → crashed → validated → generation
- app.michaelwuensch.bitbanana_79.apk/encodePbkdf2: apply → crashed → validated → crashed → build → generation
- github.paroj.dsub2000_217.apk/<init>: apply → validated → apply → crashed → validated → apply
- systems.sieber.droid_scep_7.apk/CertReq: validated → adjudication → adjudication → generation → validated → generation

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 4 | 4 | 0.0 | 0 | 0 |
| adjudication.correction | 1 | 1 | 0.0 | 0 | 0 |
| code_generation.coordinated_file | 24 | 1 | 12.9 | 0 | 0 |
| evidence_extraction | 4 | 4 | 0.0 | 0 | 0 |
| external_research.research | 8 | 8 | 0.0 | 0 | 0 |
| external_research.synthesis | 8 | 8 | 0.0 | 0 | 0 |
| patch_planning | 4 | 1 | 2.1 | 0 | 0 |
| pr_generation.maintainer_summary | 1 | 0 | 0.1 | 0 | 0 |
| solutions.base_port | 1 | 0 | 0.2 | 0 | 0 |
| solutions.base_port.correction | 1 | 0 | 0.4 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
