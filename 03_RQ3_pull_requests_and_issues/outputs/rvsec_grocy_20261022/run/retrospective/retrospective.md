# Retrospective: run

## Funnel

| Stage | Findings |
|---|---|
| analysed | 5 |
| cause_confirmed | 5 |
| generation_supported | 5 |
| plan_valid | 4 |
| generated | 4 |
| build_passed | 3 |
| published | 0 |

## Coverage

Denominator: 5 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 4 | 80% |
| abstentions | 1 | 20% |
| published | 0 | 0% |

Actions taken: `abstain` 1, `repair_for_review` 3, `repair_unattended` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **xyz.zedler.patrick.grocy.debug_64.apk/insertConscrypt** ended at `apply`
  - `apply:original_code_absent_from_base_branch` — open `application_results/execution_report.json`
    > ORIGINAL_CODE_ABSENT_FROM_BASE_BRANCH
- **xyz.zedler.patrick.grocy.debug_64.apk/<init>** ended at `validated`
- **xyz.zedler.patrick.grocy.debug_64.apk/save** ended at `validated`
- **xyz.zedler.patrick.grocy.debug_64.apk/load** ended at `validated`
- **xyz.zedler.patrick.grocy.debug_64.apk/getTrustManager** ended at `plan`
  - `plan:duplicate planned path: <path>` — open `error_solutions/v2_artifacts/xyz.zedler.patrick.grocy.debug_64.apk/4_getTrustManager_patch_plan.json`
    > duplicate planned path: app/src/main/java/xyz/zedler/patrick/grocy/ssl/mtm/MemorizingTrustManager.java

## New failure signatures

- `llm:call_failed:external_research.synthesis` — 1 run(s)

## Recurring across runs

- `apply:original_code_absent_from_base_branch` — 7 run(s)
- `plan:duplicate planned path: <path>` — 2 run(s)

## Reappeared after being absent

- `apply:original_code_absent_from_base_branch` — 7 run(s)
- `plan:duplicate planned path: <path>` — 2 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 5 | 0 | 4.3 | 0 | 0 |
| adjudication.correction | 1 | 0 | 0.2 | 0 | 0 |
| code_generation.coordinated_file | 3 | 0 | 1.5 | 0 | 0 |
| code_generation.single_method | 1 | 0 | 0.1 | 0 | 0 |
| evidence_extraction | 10 | 0 | 8.7 | 0 | 0 |
| external_research.research | 10 | 2 | 4.4 | 0 | 0 |
| external_research.synthesis | 10 | 2 | 11.7 | 0 | 1 |
| patch_planning | 5 | 0 | 1.8 | 0 | 0 |
| patch_planning.correction | 1 | 0 | 0.4 | 0 | 0 |
| pr_generation.maintainer_summary | 3 | 0 | 0.4 | 0 | 0 |
| solutions.base_port | 1 | 0 | 0.1 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
