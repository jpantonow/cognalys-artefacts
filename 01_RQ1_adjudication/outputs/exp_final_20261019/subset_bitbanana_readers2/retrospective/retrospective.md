# Retrospective: subset_bitbanana_readers2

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

- **app.michaelwuensch.bitbanana_79.apk/encodePbkdf2** ended at `generation`
  - `generation:semantic:stored_value_readers_not_updated` — open `error_solutions/coordinated_drafts/app.michaelwuensch.bitbanana_79.apk/0_encodePbkdf2/semantic_validation.json`
    > the patch changes how a stored value is written, but other code that reads the same value still checks it the old way, so a value written the new way stops matching there: app/src/main/java/app/michae

## New failure signatures

- `generation:semantic:stored_value_readers_not_updated` — 1 run(s)

## Stage history of findings run before

- app.michaelwuensch.bitbanana_79.apk/encodePbkdf2: generation → generation → generation → validated → validated → generation

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 1 | 1 | 0.0 | 0 | 0 |
| code_generation.coordinated_file | 7 | 0 | 4.7 | 0 | 0 |
| evidence_extraction | 1 | 1 | 0.0 | 0 | 0 |
| external_research.research | 2 | 2 | 0.0 | 0 | 0 |
| external_research.synthesis | 2 | 2 | 0.0 | 0 | 0 |
| patch_planning | 1 | 0 | 1.4 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
