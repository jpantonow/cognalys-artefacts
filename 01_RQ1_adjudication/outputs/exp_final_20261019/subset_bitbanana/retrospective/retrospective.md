# Retrospective: subset_bitbanana

## Funnel

| Stage | Findings |
|---|---|
| analysed | 2 |
| cause_confirmed | 2 |
| generation_supported | 2 |
| plan_valid | 2 |
| generated | 1 |
| build_passed | 1 |
| published | 0 |

## Coverage

Denominator: 2 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 2 | 100% |
| abstentions | 0 | 0% |
| published | 0 | 0% |

Actions taken: `repair_for_review` 2

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **app.michaelwuensch.bitbanana_79.apk/encodePbkdf2** ended at `validated`
- **app.michaelwuensch.bitbanana_79.apk/encodePbkdf2** ended at `generation`
  - `generation:semantic:symbol_not_declared_in_repository` — open `error_solutions/coordinated_drafts/app.michaelwuensch.bitbanana_79.apk/1_encodePbkdf2/semantic_validation.json`
    > AppLockUtil declares no static verifyAppLockVerifier(...)
  - `generation:semantic:symbol_not_declared_in_repository` — open `error_solutions/coordinated_drafts/app.michaelwuensch.bitbanana_79.apk/1_encodePbkdf2/semantic_validation.json`
    > AppLockUtil declares no static createCurrentAppLockVerifier(...)
  - `generation:semantic:symbol_not_declared_in_repository` — open `error_solutions/coordinated_drafts/app.michaelwuensch.bitbanana_79.apk/1_encodePbkdf2/semantic_validation.json`
    > AppLockUtil declares no static createCurrentAppLockVerifier(...); AppLockUtil declares no static verifyAppLockVerifier(...)

## Recurring across runs

- `generation:semantic:symbol_not_declared_in_repository` — 5 run(s)

## Reappeared after being absent

- `generation:semantic:symbol_not_declared_in_repository` — 5 run(s)

## No longer seen when the same finding ran again

- app.michaelwuensch.bitbanana_79.apk/encodePbkdf2: `generation:semantic:obsolete_checked_exception_catch` (last in subset_policy2; now ends at `validated`)
- app.michaelwuensch.bitbanana_79.apk/encodePbkdf2: `generation:semantic:obsolete_checked_exception_catch` (last in subset_policy2; now ends at `generation`)

## Stage history of findings run before

- app.michaelwuensch.bitbanana_79.apk/encodePbkdf2: crashed → validated → generation → generation → generation → validated
- app.michaelwuensch.bitbanana_79.apk/encodePbkdf2: crashed → build → generation → generation → generation → generation

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 2 | 2 | 0.0 | 0 | 0 |
| code_generation.coordinated_file | 16 | 0 | 11.7 | 0 | 0 |
| evidence_extraction | 2 | 2 | 0.0 | 0 | 0 |
| external_research.research | 4 | 4 | 0.0 | 0 | 0 |
| external_research.synthesis | 4 | 4 | 0.0 | 0 | 0 |
| patch_planning | 2 | 0 | 1.8 | 0 | 0 |
| pr_generation.maintainer_summary | 1 | 0 | 0.2 | 0 | 0 |
| solutions.base_port | 1 | 0 | 0.7 | 0 | 0 |
| solutions.base_port.correction | 1 | 0 | 0.7 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
