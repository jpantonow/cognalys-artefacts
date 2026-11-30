# Retrospective: run_v2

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
  - `generation:semantic:current_parameter_below_policy` — open `error_solutions/coordinated_drafts/org.thosp.yourlocalweather.debug_213.apk/0_encryptKey/semantic_validation.json`
    > The migration policy requires a named current parameter matching (?i)^(?!.*(?:legacy|old)).*iterations.*$ with value >= 100000; found []. Named iteration count for newly created verifiers, above the d

## New failure signatures

- `generation:semantic:current_parameter_below_policy` — 1 run(s)

## Stage history of findings run before

- org.thosp.yourlocalweather.debug_213.apk/encryptKey: validated → generation

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0.9 | 0 | 0 |
| code_generation.behavior_review | 1 | 0 | 0.6 | 0 | 0 |
| code_generation.coordinated_file | 3 | 0 | 1.1 | 0 | 0 |
| evidence_extraction | 2 | 0 | 1.3 | 0 | 0 |
| external_research.research | 2 | 0 | 1.1 | 0 | 0 |
| external_research.synthesis | 2 | 0 | 0.8 | 0 | 0 |
| patch_planning | 1 | 0 | 0.6 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
