# Retrospective: run_valB3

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

- **xyz.zedler.patrick.grocy.debug_64.apk/load** ended at `generation`
  - `generation:semantic:unintended_behavior_change` — open `error_solutions/coordinated_drafts/xyz.zedler.patrick.grocy.debug_64.apk/1_load/semantic_validation.json`

## New failure signatures

- `generation:semantic:unintended_behavior_change` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Replays | Minutes | Hung | Failed |
|---|---|---|---|---|---|---|
| adjudication | 2 | 1 | 0 | 1.2 | 0 | 0 |
| code_generation.behavior_review | 3 | 0 | 0 | 18.3 | 0 | 0 |
| code_generation.coordinated_file | 3 | 0 | 0 | 2.5 | 0 | 0 |
| evidence_extraction | 4 | 2 | 0 | 2.0 | 0 | 0 |
| external_research | 1 | 0 | 1 | 0.0 | 0 | 0 |
| external_research.research | 3 | 1 | 0 | 1.8 | 0 | 0 |
| external_research.synthesis | 3 | 1 | 0 | 0.9 | 0 | 0 |
| patch_planning | 2 | 0 | 0 | 1.3 | 0 | 0 |
| patch_planning.correction | 2 | 0 | 0 | 1.7 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
