# Retrospective: run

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
| proposals (a patch exists) | 1 | 100% |
| abstentions | 0 | 0% |
| published | 0 | 0% |

Actions taken: `repair_for_review` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **com.ericlowry.dnstoggle.debug_36.apk/encrypt** ended at `generation`
  - `generation:semantic:unintended_behavior_change` — open `error_solutions/coordinated_drafts/com.ericlowry.dnstoggle.debug_36.apk/1_encrypt/semantic_validation.json`

## Recurring across runs

- `generation:semantic:unintended_behavior_change` — 8 run(s)

## Reappeared after being absent

- `generation:semantic:unintended_behavior_change` — 8 run(s)

## No longer seen when the same finding ran again

- com.ericlowry.dnstoggle.debug_36.apk/encrypt: `generation:semantic:unnecessary_public_api_expansion` (last in run_v3; now ends at `generation`)

## Stage history of findings run before

- com.ericlowry.dnstoggle.debug_36.apk/encrypt: generation → generation

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 2 | 1 | 0.9 | 0 | 0 |
| code_generation.behavior_review | 2 | 0 | 1.9 | 0 | 0 |
| code_generation.coordinated_file | 15 | 0 | 16.5 | 0 | 0 |
| code_generation.coordinated_file.shape_retry | 1 | 0 | 0.4 | 0 | 0 |
| evidence_extraction | 2 | 1 | 0.9 | 0 | 0 |
| external_research.research | 4 | 4 | 0.0 | 0 | 0 |
| external_research.synthesis | 4 | 4 | 0.0 | 0 | 0 |
| issue_text_rewrite | 1 | 0 | 0.2 | 0 | 0 |
| patch_planning | 2 | 0 | 2.8 | 0 | 0 |
| patch_planning.correction | 1 | 0 | 2.8 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
