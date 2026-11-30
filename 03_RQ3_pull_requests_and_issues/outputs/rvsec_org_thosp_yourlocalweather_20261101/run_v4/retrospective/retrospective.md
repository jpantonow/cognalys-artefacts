# Retrospective: run_v4

## Funnel

| Stage | Findings |
|---|---|
| analysed | 1 |
| cause_confirmed | 1 |
| generation_supported | 1 |
| plan_valid | 1 |
| generated | 0 |
| build_passed | 0 |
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

- **org.thosp.yourlocalweather.debug_213.apk/encryptKey** ended at `generation`
  - `generation:semantic:unintended_behavior_change` — open `error_solutions/coordinated_drafts/org.thosp.yourlocalweather.debug_213.apk/0_encryptKey/semantic_validation.json`

## Recurring across runs

- `generation:semantic:unintended_behavior_change` — 6 run(s)

## Reappeared after being absent

- `generation:semantic:unintended_behavior_change` — 6 run(s)

## No longer seen when the same finding ran again

- org.thosp.yourlocalweather.debug_213.apk/encryptKey: `plan:constants.java: changing the preference constant or adding a marker or iteration constant alone would not change the alg` (last in run_v3; now ends at `generation`)
- org.thosp.yourlocalweather.debug_213.apk/encryptKey: `plan:generalpreferencefragment migration path: a verify-then-migrate edit cannot be specified because no verification or decr` (last in run_v3; now ends at `generation`)
- org.thosp.yourlocalweather.debug_213.apk/encryptKey: `plan:generalpreferencefragment.encryptkey: replacing pbkdf<n>withhmacsha<n> at the reported call changes newly stored derived` (last in run_v3; now ends at `generation`)

## Verdict changed since an earlier run

- org.thosp.yourlocalweather.debug_213.apk/encryptKey: abstained (`plan`, run_v3) → proposed (`generation`); the model was given identical evidence, so the flip is model variance.

## Stage history of findings run before

- org.thosp.yourlocalweather.debug_213.apk/encryptKey: generation → plan → generation

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 2 | 1 | 0.9 | 0 | 0 |
| code_generation.behavior_review | 4 | 0 | 1.4 | 0 | 0 |
| code_generation.coordinated_file | 6 | 0 | 2.9 | 0 | 0 |
| evidence_extraction | 4 | 2 | 1.1 | 0 | 0 |
| external_research.research | 4 | 4 | 0.0 | 0 | 0 |
| external_research.synthesis | 4 | 4 | 0.0 | 0 | 0 |
| patch_planning | 2 | 0 | 0.9 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
