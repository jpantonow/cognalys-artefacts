# Retrospective: run_research_medium

## Funnel

| Stage | Findings |
|---|---|
| analysed | 4 |
| cause_confirmed | 4 |
| generation_supported | 4 |
| plan_valid | 4 |
| generated | 2 |
| build_passed | 0 |
| published | 0 |

## Coverage

Denominator: 5 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 4 | 80% |
| abstentions | 0 | 0% |
| published | 0 | 0% |

Actions taken: `invalid` 1, `repair_for_review` 3, `repair_unattended` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **xyz.zedler.patrick.grocy.debug_64.apk/insertConscrypt** ended at `apply`
  - `apply:original_code_absent_from_base_branch` — open `application_results/execution_report.json`
    > ORIGINAL_CODE_ABSENT_FROM_BASE_BRANCH
- **xyz.zedler.patrick.grocy.debug_64.apk/<init>** ended at `generated`
  - `build:not_run` — open `application_results/execution_report.json`
    > the solution was applied but no build validation is recorded for it
- **xyz.zedler.patrick.grocy.debug_64.apk/save** ended at `generation`
  - `generation:semantic:unintended_behavior_change` — open `error_solutions/coordinated_drafts/xyz.zedler.patrick.grocy.debug_64.apk/2_save/semantic_validation.json`
  - `generation:semantic:unintended_behavior_change` — open `error_solutions/coordinated_drafts/xyz.zedler.patrick.grocy.debug_64.apk/2_save/semantic_validation.json`
- **xyz.zedler.patrick.grocy.debug_64.apk/load** ended at `generation`
  - `generation:semantic:unintended_behavior_change` — open `error_solutions/coordinated_drafts/xyz.zedler.patrick.grocy.debug_64.apk/3_load/semantic_validation.json`
  - `generation:semantic:unintended_behavior_change` — open `error_solutions/coordinated_drafts/xyz.zedler.patrick.grocy.debug_64.apk/3_load/semantic_validation.json`
  - `generation:semantic:unintended_behavior_change` — open `error_solutions/coordinated_drafts/xyz.zedler.patrick.grocy.debug_64.apk/3_load/semantic_validation.json`
- **xyz.zedler.patrick.grocy.debug_64.apk/getTrustManager** ended at `llm_budget_exhausted`
  - `llm_budget_exhausted:the run has spent us$ <n>.<n> of its us$ <n>.<n> ceiling --max-cost no further model call is made` — open `error_solutions/solutions_tracking.json`
    > the run has spent US$ 3.02 of its US$ 3.00 ceiling (--max-cost); no further model call is made

## New failure signatures

- `build:not_run` — 1 run(s)
- `generation:semantic:unintended_behavior_change` — 1 run(s)
- `llm_budget_exhausted:the run has spent us$ <n>.<n> of its us$ <n>.<n> ceiling --max-cost no further model call is made` — 1 run(s)

## Recurring across runs

- `apply:original_code_absent_from_base_branch` — 8 run(s)

## Stage history of findings run before

- xyz.zedler.patrick.grocy.debug_64.apk/insertConscrypt: apply → apply
- xyz.zedler.patrick.grocy.debug_64.apk/<init>: validated → generated
- xyz.zedler.patrick.grocy.debug_64.apk/save: validated → generation
- xyz.zedler.patrick.grocy.debug_64.apk/load: validated → generation
- xyz.zedler.patrick.grocy.debug_64.apk/getTrustManager: validated → llm_budget_exhausted

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 4 | 0 | 3.4 | 0 | 0 |
| code_generation.behavior_review | 6 | 0 | 2.3 | 0 | 0 |
| code_generation.coordinated_file | 8 | 0 | 3.8 | 0 | 0 |
| code_generation.single_method | 1 | 0 | 0.1 | 0 | 0 |
| evidence_extraction | 8 | 0 | 6.5 | 0 | 0 |
| external_research.research | 9 | 1 | 3.4 | 0 | 0 |
| external_research.synthesis | 9 | 1 | 1.9 | 0 | 0 |
| patch_planning | 4 | 0 | 1.6 | 0 | 0 |
| patch_planning.correction | 2 | 0 | 0.6 | 0 | 0 |
| pr_generation.maintainer_summary | 1 | 0 | 0.1 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
