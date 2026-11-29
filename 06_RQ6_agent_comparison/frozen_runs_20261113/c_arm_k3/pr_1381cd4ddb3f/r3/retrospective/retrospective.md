# Retrospective: r3

## Funnel

| Stage | Findings |
|---|---|
| analysed | 1 |
| cause_confirmed | 1 |
| generation_supported | 1 |
| plan_valid | 1 |
| generated | 1 |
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

- **de.jepfa.yapm.debug_202006.apk/getAndroidSecretKey** ended at `apply`
  - `apply:original_code_absent_from_base_branch` — open `application_results/execution_report.json`
    > ORIGINAL_CODE_ABSENT_FROM_BASE_BRANCH

## New failure signatures

- `apply:original_code_absent_from_base_branch` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Replays | Minutes | Hung | Failed |
|---|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0 | 0.5 | 0 | 0 |
| code_generation.behavior_review | 1 | 0 | 0 | 0.2 | 0 | 0 |
| code_generation.coordinated_file | 1 | 0 | 0 | 0.2 | 0 | 0 |
| evidence_extraction | 1 | 0 | 0 | 0.8 | 0 | 0 |
| external_research | 1 | 0 | 0 | 0.0 | 0 | 0 |
| external_research.research | 1 | 0 | 0 | 0.4 | 0 | 0 |
| external_research.synthesis | 1 | 0 | 0 | 0.2 | 0 | 0 |
| patch_planning | 1 | 0 | 0 | 0.4 | 0 | 0 |
| pr_generation.maintainer_summary | 1 | 0 | 0 | 0.1 | 0 | 0 |
| solutions.base_port | 1 | 0 | 0 | 0.1 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
