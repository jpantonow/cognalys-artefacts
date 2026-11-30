# Retrospective: run_v5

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

- **org.jimvixx.smsecure.debug_10400.apk/getKeyFromPassphrase** ended at `generation`
  - `generation:semantic:unintended_behavior_change` — open `error_solutions/coordinated_drafts/org.jimvixx.smsecure.debug_10400.apk/0_getKeyFromPassphrase/semantic_validation.json`

## Recurring across runs

- `generation:semantic:unintended_behavior_change` — 7 run(s)

## Reappeared after being absent

- `generation:semantic:unintended_behavior_change` — 7 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 2 | 1 | 0.9 | 0 | 0 |
| code_generation.behavior_review | 4 | 0 | 2.4 | 0 | 0 |
| code_generation.coordinated_file | 10 | 0 | 9.7 | 0 | 0 |
| code_generation.coordinated_file.shape_retry | 3 | 0 | 2.5 | 0 | 0 |
| evidence_extraction | 2 | 2 | 0.0 | 0 | 0 |
| external_research.research | 4 | 4 | 0.0 | 0 | 0 |
| external_research.synthesis | 4 | 4 | 0.0 | 0 | 0 |
| patch_planning | 2 | 0 | 2.0 | 0 | 0 |
| patch_planning.correction | 1 | 0 | 1.1 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
