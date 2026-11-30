# Retrospective: run_ab61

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

- **org.jimvixx.smsecure.debug_10400.apk/getKeyFromPassphrase** ended at `validated`

## Stage history of findings run before

- org.jimvixx.smsecure.debug_10400.apk/getKeyFromPassphrase: validated → validated

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 2 | 1 | 0.9 | 0 | 0 |
| code_generation.behavior_review | 4 | 0 | 4.4 | 0 | 0 |
| code_generation.coordinated_file | 9 | 0 | 17.1 | 0 | 0 |
| evidence_extraction | 2 | 1 | 0.9 | 0 | 0 |
| external_research.research | 4 | 3 | 0.1 | 0 | 0 |
| external_research.synthesis | 4 | 3 | 0.1 | 0 | 0 |
| patch_planning | 2 | 0 | 2.8 | 0 | 0 |
| pr_generation.maintainer_summary | 1 | 0 | 0.4 | 0 | 0 |
| validation_fix.compiler_repair | 1 | 0 | 0.4 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
