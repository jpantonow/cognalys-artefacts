# Retrospective: run_v5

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
| proposals (a patch exists) | 0 | 0% |
| abstentions | 1 | 100% |
| published | 0 | 0% |

Actions taken: `abstain` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **com.orgzlyrevived.debug_292.apk/generateKeystoreNativeKey** ended at `plan`
  - `plan:supported adjudication requires at least one planned edit` — open `error_solutions/v2_artifacts/com.orgzlyrevived.debug_292.apk/0_generateKeystoreNativeKey_patch_plan.json`
    > supported adjudication requires at least one planned edit
  - `plan:generation-eligible adjudication requires planned edits` — open `error_solutions/v2_artifacts/com.orgzlyrevived.debug_292.apk/0_generateKeystoreNativeKey_patch_plan.json`
    > generation-eligible adjudication requires planned edits
  - `plan:multi-file adjudication requires at least two planned paths` — open `error_solutions/v2_artifacts/com.orgzlyrevived.debug_292.apk/0_generateKeystoreNativeKey_patch_plan.json`
    > multi-file adjudication requires at least two planned paths

## Recurring across runs

- `plan:supported adjudication requires at least one planned edit` — 3 run(s)
- `plan:multi-file adjudication requires at least two planned paths` — 2 run(s)
- `plan:generation-eligible adjudication requires planned edits` — 2 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0.7 | 0 | 0 |
| evidence_extraction | 1 | 0 | 1.1 | 0 | 0 |
| external_research.research | 2 | 2 | 0.0 | 0 | 0 |
| external_research.synthesis | 2 | 2 | 0.0 | 0 | 0 |
| patch_planning | 1 | 0 | 0.4 | 0 | 0 |
| patch_planning.correction | 1 | 0 | 0.7 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
