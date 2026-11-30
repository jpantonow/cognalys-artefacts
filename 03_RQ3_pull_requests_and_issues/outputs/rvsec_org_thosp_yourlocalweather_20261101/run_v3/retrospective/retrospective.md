# Retrospective: run_v3

## Funnel

| Stage | Findings |
|---|---|
| analysed | 1 |
| cause_confirmed | 1 |
| generation_supported | 1 |
| plan_valid | 0 |
| generated | 0 |
| build_passed | 0 |
| published | 0 |

## Coverage

Denominator: 1 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 0 | 0% |
| abstentions | 1 | 100% |
| published | 0 | 0% |

Actions taken: `abstain` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **org.thosp.yourlocalweather.debug_213.apk/encryptKey** ended at `plan`
  - `plan:generalpreferencefragment.encryptkey: replacing pbkdf<n>withhmacsha<n> at the reported call changes newly stored derived` — open `error_solutions/v2_artifacts/org.thosp.yourlocalweather.debug_213.apk/0_encryptKey_patch_plan.json`
    > GeneralPreferenceFragment.encryptKey: replacing PBKDF2WithHmacSHA1 at the reported call changes newly stored derived values, but the adjudication explicitly prohibits changing the derivation until con
  - `plan:generalpreferencefragment migration path: a verify-then-migrate edit cannot be specified because no verification or decr` — open `error_solutions/v2_artifacts/org.thosp.yourlocalweather.debug_213.apk/0_encryptKey_patch_plan.json`
    > GeneralPreferenceFragment migration path: a verify-then-migrate edit cannot be specified because no verification or decryption path, salt recovery mechanism, or rewrite point is established; the polic
  - `plan:constants.java: changing the preference constant or adding a marker or iteration constant alone would not change the alg` — open `error_solutions/v2_artifacts/org.thosp.yourlocalweather.debug_213.apk/0_encryptKey_patch_plan.json`
    > Constants.java: changing the preference constant or adding a marker or iteration constant alone would not change the algorithm received by the reported factory call or establish compatibility. No othe

## New failure signatures

- `plan:constants.java: changing the preference constant or adding a marker or iteration constant alone would not change the alg` — 1 run(s)
- `plan:generalpreferencefragment migration path: a verify-then-migrate edit cannot be specified because no verification or decr` — 1 run(s)
- `plan:generalpreferencefragment.encryptkey: replacing pbkdf<n>withhmacsha<n> at the reported call changes newly stored derived` — 1 run(s)

## No longer seen when the same finding ran again

- org.thosp.yourlocalweather.debug_213.apk/encryptKey: `generation:semantic:current_parameter_below_policy` (last in run_v2; now ends at `plan`)

## Verdict changed since an earlier run

- org.thosp.yourlocalweather.debug_213.apk/encryptKey: proposed (`generation`, run_v2) → abstained (`plan`); the model was given identical evidence, so the flip is model variance.

## Stage history of findings run before

- org.thosp.yourlocalweather.debug_213.apk/encryptKey: validated → generation → plan

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0.6 | 0 | 0 |
| evidence_extraction | 2 | 0 | 1.6 | 0 | 0 |
| external_research.research | 2 | 2 | 0.0 | 0 | 0 |
| external_research.synthesis | 2 | 2 | 0.0 | 0 | 0 |
| patch_planning | 1 | 0 | 0.6 | 0 | 0 |
| patch_planning.call_site_sources | 1 | 0 | 0.7 | 0 | 0 |
| patch_planning.correction | 1 | 0 | 0.6 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
