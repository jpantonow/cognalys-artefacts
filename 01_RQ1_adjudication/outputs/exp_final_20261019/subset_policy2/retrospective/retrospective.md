# Retrospective: subset_policy2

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

Actions taken: `repair_for_review` 3

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **app.michaelwuensch.bitbanana_79.apk/encodePbkdf2** ended at `generation`
  - `generation:semantic:obsolete_checked_exception_catch` — open `error_solutions/coordinated_drafts/app.michaelwuensch.bitbanana_79.apk/0_encodePbkdf2/semantic_validation.json`
    > GeneralSecurityException; IOException
- **app.michaelwuensch.bitbanana_79.apk/encodePbkdf2** ended at `generation`
  - `generation:semantic:obsolete_checked_exception_catch` — open `error_solutions/coordinated_drafts/app.michaelwuensch.bitbanana_79.apk/1_encodePbkdf2/semantic_validation.json`
    > RuntimeException
  - `generation:semantic:obsolete_checked_exception_catch` — open `error_solutions/coordinated_drafts/app.michaelwuensch.bitbanana_79.apk/1_encodePbkdf2/semantic_validation.json`
    > GeneralSecurityException; IOException
  - `generation:semantic:obsolete_checked_exception_catch` — open `error_solutions/coordinated_drafts/app.michaelwuensch.bitbanana_79.apk/1_encodePbkdf2/semantic_validation.json`
    > GeneralSecurityException; IOException
- **org.cry.otp_31.apk/<init>** ended at `generation`
  - `generation:semantic:protocol_mandated_algorithm` — open `error_solutions/coordinated_drafts/org.cry.otp_31.apk/2__init_/semantic_validation.json`
    > the code implements mOTP, and the patch stops using MD5 there: every mOTP token and server derives the code with MD5. Values computed the new way stop matching the other side, whatever helper still ex

## Recurring across runs

- `generation:semantic:obsolete_checked_exception_catch` — 4 run(s)
- `generation:semantic:protocol_mandated_algorithm` — 2 run(s)

## Reappeared after being absent

- `generation:semantic:protocol_mandated_algorithm` — 2 run(s)

## No longer seen when the same finding ran again

- app.michaelwuensch.bitbanana_79.apk/encodePbkdf2: `generation:semantic:stored_derived_value_changed` (last in subset_policy; now ends at `generation`)
- app.michaelwuensch.bitbanana_79.apk/encodePbkdf2: `generation:semantic:symbol_not_declared_in_repository` (last in subset_policy; now ends at `generation`)
- app.michaelwuensch.bitbanana_79.apk/encodePbkdf2: `generation:semantic:stored_derived_value_changed` (last in subset_policy; now ends at `generation`)
- org.cry.otp_31.apk/<init>: `build:original_finding_source_predicate_still_present` (last in subset_policy; now ends at `generation`)

## Stage history of findings run before

- app.michaelwuensch.bitbanana_79.apk/encodePbkdf2: apply → crashed → validated → generation → generation → generation
- app.michaelwuensch.bitbanana_79.apk/encodePbkdf2: validated → crashed → build → generation → generation → generation
- org.cry.otp_31.apk/<init>: analysis → build → crashed → build → build → generation

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 3 | 3 | 0.0 | 0 | 0 |
| adjudication.correction | 1 | 1 | 0.0 | 0 | 0 |
| code_generation.coordinated_file | 29 | 0 | 15.4 | 0 | 0 |
| code_generation.coordinated_file.shape_retry | 2 | 0 | 0.7 | 0 | 0 |
| evidence_extraction | 3 | 3 | 0.0 | 0 | 0 |
| external_research.research | 6 | 6 | 0.0 | 0 | 0 |
| external_research.synthesis | 6 | 6 | 0.0 | 0 | 0 |
| patch_planning | 3 | 0 | 2.9 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
