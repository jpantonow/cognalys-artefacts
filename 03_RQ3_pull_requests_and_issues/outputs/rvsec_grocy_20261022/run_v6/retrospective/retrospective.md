# Retrospective: run_v6

## Funnel

| Stage | Findings |
|---|---|
| analysed | 4 |
| cause_confirmed | 4 |
| generation_supported | 3 |
| plan_valid | 3 |
| generated | 3 |
| build_passed | 2 |
| published | 0 |

## Coverage

Denominator: 4 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 3 | 75% |
| abstentions | 1 | 25% |
| published | 0 | 0% |

Actions taken: `abstain` 1, `repair_for_review` 3

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **xyz.zedler.patrick.grocy.debug_64.apk/insertConscrypt** ended at `apply`
  - `apply:original_code_absent_from_base_branch` — open `application_results/execution_report.json`
    > ORIGINAL_CODE_ABSENT_FROM_BASE_BRANCH
- **xyz.zedler.patrick.grocy.debug_64.apk/<init>** ended at `validated`
- **xyz.zedler.patrick.grocy.debug_64.apk/load** ended at `validated`
- **xyz.zedler.patrick.grocy.debug_64.apk/getTrustManager** ended at `adjudication`
  - `adjudication:no_safe_fix` — open `error_solutions/evidence_reviews/xyz.zedler.patrick.grocy.debug_64.apk/4_getTrustManager_evidence.json`
    > The reported required-predicate violation is caused by the default MemorizingTrustManager constructor calling getTrustManager(null), whose parameter is passed directly to TrustManagerFactory.init(ks).

## Recurring across runs

- `adjudication:no_safe_fix` — 13 run(s)
- `apply:original_code_absent_from_base_branch` — 11 run(s)

## Reappeared after being absent

- `adjudication:no_safe_fix` — 13 run(s)

## No longer seen when the same finding ran again

- xyz.zedler.patrick.grocy.debug_64.apk/<init>: `generation:semantic:unintended_behavior_change` (last in run_v4; now ends at `validated`)
- xyz.zedler.patrick.grocy.debug_64.apk/load: `generation:semantic:unintended_behavior_change` (last in run_v4; now ends at `validated`)
- xyz.zedler.patrick.grocy.debug_64.apk/getTrustManager: `generation:semantic:unintended_behavior_change` (last in run_v4; now ends at `adjudication`)

## Verdict changed since an earlier run

- xyz.zedler.patrick.grocy.debug_64.apk/getTrustManager: proposed (`generation`, run_v4) → abstained (`adjudication`); the model was given identical evidence, so the flip is model variance.

## Stage history of findings run before

- xyz.zedler.patrick.grocy.debug_64.apk/insertConscrypt: apply → apply → apply → apply → apply
- xyz.zedler.patrick.grocy.debug_64.apk/<init>: validated → generated → generation → generation → validated
- xyz.zedler.patrick.grocy.debug_64.apk/load: validated → generation → generation → generation → validated
- xyz.zedler.patrick.grocy.debug_64.apk/getTrustManager: validated → llm_budget_exhausted → generation → generation → adjudication

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 4 | 0 | 4.1 | 0 | 0 |
| code_generation.behavior_review | 6 | 0 | 2.5 | 0 | 0 |
| code_generation.coordinated_file | 6 | 0 | 2.3 | 0 | 0 |
| evidence_extraction | 8 | 6 | 1.8 | 0 | 0 |
| external_research.research | 8 | 7 | 0.2 | 0 | 0 |
| external_research.synthesis | 8 | 7 | 0.1 | 0 | 0 |
| issue_presentation | 1 | 0 | 0.2 | 0 | 0 |
| patch_planning | 3 | 0 | 0.9 | 0 | 0 |
| patch_planning.correction | 1 | 0 | 0.2 | 0 | 0 |
| pr_generation.maintainer_summary | 4 | 0 | 0.5 | 0 | 0 |
| solutions.base_port | 1 | 0 | 0.2 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
