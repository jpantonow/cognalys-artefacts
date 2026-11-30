# Retrospective: run_v3

## Funnel

| Stage | Findings |
|---|---|
| analysed | 2 |
| cause_confirmed | 2 |
| generation_supported | 2 |
| plan_valid | 2 |
| generated | 2 |
| build_passed | 2 |
| published | 1 |

## Coverage

Denominator: 2 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 2 | 100% |
| abstentions | 0 | 0% |
| published | 1 | 50% |

Actions taken: `repair_for_review` 2

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **org.jimvixx.smsecure.debug_10400.apk/getKeyFromPassphrase** ended at `validated`
- **org.jimvixx.smsecure.debug_10400.apk/<init>** ended at `published`

## No longer seen when the same finding ran again

- org.jimvixx.smsecure.debug_10400.apk/getKeyFromPassphrase: `generation:semantic:unintended_behavior_change` (last in run_v5; now ends at `validated`)

## Stage history of findings run before

- org.jimvixx.smsecure.debug_10400.apk/getKeyFromPassphrase: generation → validated

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 2 | 0 | 1.8 | 0 | 0 |
| adjudication.correction | 1 | 0 | 0.6 | 0 | 0 |
| code_generation.behavior_review | 2 | 0 | 1.5 | 0 | 0 |
| code_generation.coordinated_file | 4 | 0 | 4.8 | 0 | 0 |
| evidence_extraction | 2 | 0 | 1.8 | 0 | 0 |
| external_research.research | 4 | 2 | 3.0 | 0 | 0 |
| external_research.synthesis | 4 | 2 | 1.4 | 0 | 0 |
| fix_prs.maintainer_revision | 1 | 0 | 0.1 | 0 | 0 |
| patch_planning | 2 | 0 | 2.1 | 0 | 0 |
| pr_generation.maintainer_summary | 2 | 0 | 0.3 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
