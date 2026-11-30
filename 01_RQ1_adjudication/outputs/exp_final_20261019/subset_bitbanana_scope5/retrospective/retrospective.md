# Retrospective: subset_bitbanana_scope5

## Funnel

| Stage | Findings |
|---|---|
| analysed | 1 |
| cause_confirmed | 1 |
| generation_supported | 1 |
| plan_valid | 1 |
| generated | 1 |
| build_passed | 1 |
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

- **app.michaelwuensch.bitbanana_79.apk/encodePbkdf2** ended at `validated`

## No longer seen when the same finding ran again

- app.michaelwuensch.bitbanana_79.apk/encodePbkdf2: `apply:<path>` (last in subset_bitbanana_scope4; now ends at `validated`)

## Stage history of findings run before

- app.michaelwuensch.bitbanana_79.apk/encodePbkdf2: validated → generation → validated → apply → apply → validated

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| solutions.base_port | 1 | 0 | 1.8 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
