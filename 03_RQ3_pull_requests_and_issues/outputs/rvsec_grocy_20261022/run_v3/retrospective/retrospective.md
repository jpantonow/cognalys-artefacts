# Retrospective: run_v3

## Funnel

| Stage | Findings |
|---|---|
| analysed | 5 |
| cause_confirmed | 5 |
| generation_supported | 5 |
| plan_valid | 5 |
| generated | 1 |
| build_passed | 0 |
| published | 0 |

## Coverage

Denominator: 5 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 5 | 100% |
| abstentions | 0 | 0% |
| published | 0 | 0% |

Actions taken: `repair_for_review` 4, `repair_unattended` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **xyz.zedler.patrick.grocy.debug_64.apk/insertConscrypt** ended at `apply`
  - `apply:original_code_absent_from_base_branch` — open `application_results/execution_report.json`
    > ORIGINAL_CODE_ABSENT_FROM_BASE_BRANCH
- **xyz.zedler.patrick.grocy.debug_64.apk/<init>** ended at `generation`
  - `generation:semantic:unintended_behavior_change` — open `error_solutions/coordinated_drafts/xyz.zedler.patrick.grocy.debug_64.apk/1__init_/semantic_validation.json`
- **xyz.zedler.patrick.grocy.debug_64.apk/save** ended at `generation`
  - `generation:semantic:unintended_behavior_change` — open `error_solutions/coordinated_drafts/xyz.zedler.patrick.grocy.debug_64.apk/2_save/semantic_validation.json`
- **xyz.zedler.patrick.grocy.debug_64.apk/load** ended at `generation`
  - `generation:semantic:unintended_behavior_change` — open `error_solutions/coordinated_drafts/xyz.zedler.patrick.grocy.debug_64.apk/3_load/semantic_validation.json`
- **xyz.zedler.patrick.grocy.debug_64.apk/getTrustManager** ended at `generation`
  - `generation:semantic:unintended_behavior_change` — open `error_solutions/coordinated_drafts/xyz.zedler.patrick.grocy.debug_64.apk/4_getTrustManager/semantic_validation.json`
  - `generation:semantic:unintended_behavior_change` — open `error_solutions/coordinated_drafts/xyz.zedler.patrick.grocy.debug_64.apk/4_getTrustManager/semantic_validation.json`
  - `generation:semantic:unintended_behavior_change` — open `error_solutions/coordinated_drafts/xyz.zedler.patrick.grocy.debug_64.apk/4_getTrustManager/semantic_validation.json`

## Recurring across runs

- `apply:original_code_absent_from_base_branch` — 9 run(s)
- `generation:semantic:unintended_behavior_change` — 2 run(s)

## No longer seen when the same finding ran again

- xyz.zedler.patrick.grocy.debug_64.apk/<init>: `build:not_run` (last in run_research_medium; now ends at `generation`)
- xyz.zedler.patrick.grocy.debug_64.apk/getTrustManager: `llm_budget_exhausted:the run has spent us$ <n>.<n> of its us$ <n>.<n> ceiling --max-cost no further model call is made` (last in run_research_medium; now ends at `generation`)

## Stage history of findings run before

- xyz.zedler.patrick.grocy.debug_64.apk/insertConscrypt: apply → apply → apply
- xyz.zedler.patrick.grocy.debug_64.apk/<init>: validated → generated → generation
- xyz.zedler.patrick.grocy.debug_64.apk/save: validated → generation → generation
- xyz.zedler.patrick.grocy.debug_64.apk/load: validated → generation → generation
- xyz.zedler.patrick.grocy.debug_64.apk/getTrustManager: validated → llm_budget_exhausted → generation

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 5 | 5 | 0.0 | 0 | 0 |
| adjudication.correction | 1 | 1 | 0.0 | 0 | 0 |
| code_generation.behavior_review | 11 | 0 | 4.2 | 0 | 0 |
| code_generation.coordinated_file | 12 | 0 | 4.3 | 0 | 0 |
| code_generation.single_method | 1 | 0 | 0.1 | 0 | 0 |
| evidence_extraction | 10 | 10 | 0.0 | 0 | 0 |
| external_research.research | 10 | 10 | 0.0 | 0 | 0 |
| external_research.synthesis | 10 | 10 | 0.0 | 0 | 0 |
| patch_planning | 5 | 0 | 2.7 | 0 | 0 |
| patch_planning.correction | 3 | 0 | 0.5 | 0 | 0 |
| solutions.base_port | 1 | 0 | 0.1 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
