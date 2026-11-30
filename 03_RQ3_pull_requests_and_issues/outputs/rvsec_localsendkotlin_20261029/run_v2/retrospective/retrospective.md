# Retrospective: run_v2

## Funnel

| Stage | Findings |
|---|---|
| analysed | 2 |
| cause_confirmed | 2 |
| generation_supported | 2 |
| plan_valid | 1 |
| generated | 0 |
| build_passed | 0 |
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

- **io.github.mouse233.localsendkotlin.debug_23.apk/loadOrCreateKeyStore** ended at `generation`
  - `generation:incomplete` — open `error_solutions/coordinated_drafts/io.github.mouse233.localsendkotlin.debug_23.apk/0_loadOrCreateKeyStore/manifest.json`
    > patch_has_no_effect
- **io.github.mouse233.localsendkotlin.debug_23.apk/createSslContext** ended at `generation`
  - `generation:semantic:unintended_behavior_change` — open `error_solutions/coordinated_drafts/io.github.mouse233.localsendkotlin.debug_23.apk/2_createSslContext/semantic_validation.json`
  - `generation:semantic:unintended_behavior_change` — open `error_solutions/coordinated_drafts/io.github.mouse233.localsendkotlin.debug_23.apk/2_createSslContext/semantic_validation.json`

## New failure signatures

- `generation:incomplete` — 1 run(s)

## Recurring across runs

- `generation:semantic:unintended_behavior_change` — 5 run(s)

## Reappeared after being absent

- `generation:semantic:unintended_behavior_change` — 5 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 3 | 1 | 1.8 | 0 | 0 |
| code_generation.behavior_review | 4 | 0 | 3.2 | 0 | 0 |
| code_generation.coordinated_file | 6 | 0 | 5.0 | 0 | 0 |
| evidence_extraction | 4 | 1 | 2.5 | 0 | 0 |
| external_research.research | 6 | 5 | 0.4 | 0 | 0 |
| external_research.synthesis | 6 | 5 | 0.2 | 0 | 0 |
| patch_planning | 3 | 0 | 1.5 | 0 | 0 |
| patch_planning.correction | 2 | 0 | 2.1 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
