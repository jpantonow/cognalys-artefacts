# Retrospective: run_v4

## Funnel

| Stage | Findings |
|---|---|
| analysed | 2 |
| cause_confirmed | 2 |
| generation_supported | 2 |
| plan_valid | 1 |
| generated | 1 |
| build_passed | 1 |
| published | 0 |

## Coverage

Denominator: 2 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 1 | 50% |
| abstentions | 1 | 50% |
| published | 0 | 0% |

Actions taken: `abstain` 1, `repair_for_review` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **com.orgzlyrevived.debug_292.apk/sha1** ended at `validated`
- **com.orgzlyrevived.debug_292.apk/generateKeystoreNativeKey** ended at `plan`
  - `plan:no repository file can be planned for a compliant production edit: the adjudication establishes that the required <path>` — open `error_solutions/v2_artifacts/com.orgzlyrevived.debug_292.apk/1_generateKeystoreNativeKey_patch_plan.json`
    > No repository file can be planned for a compliant production edit: the adjudication establishes that the required preparedRSA/preparedEC producer semantics and the traced initialization-object provena
  - `plan:the retained multi_file_fix_proposed_for_review decision cannot truthfully satisfy the requirement for two code paths un` — open `error_solutions/v2_artifacts/com.orgzlyrevived.debug_292.apk/1_generateKeystoreNativeKey_patch_plan.json`
    > The retained MULTI_FILE_FIX_PROPOSED_FOR_REVIEW decision cannot truthfully satisfy the requirement for two code paths until the rule-pack producer semantics identifies a behaviorally equivalent confor
  - `plan:supported adjudication requires at least one planned edit` — open `error_solutions/v2_artifacts/com.orgzlyrevived.debug_292.apk/1_generateKeystoreNativeKey_patch_plan.json`
    > supported adjudication requires at least one planned edit

## New failure signatures

- `plan:no repository file can be planned for a compliant production edit: the adjudication establishes that the required <path>` — 1 run(s)
- `plan:supported adjudication requires at least one planned edit` — 1 run(s)
- `plan:the retained multi_file_fix_proposed_for_review decision cannot truthfully satisfy the requirement for two code paths un` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 2 | 2 | 0.0 | 0 | 0 |
| code_generation.behavior_review | 1 | 0 | 0.4 | 0 | 0 |
| code_generation.coordinated_file | 2 | 0 | 0.3 | 0 | 0 |
| evidence_extraction | 2 | 2 | 0.0 | 0 | 0 |
| external_research.research | 4 | 4 | 0.0 | 0 | 0 |
| external_research.synthesis | 4 | 4 | 0.0 | 0 | 0 |
| patch_planning | 2 | 0 | 0.7 | 0 | 0 |
| patch_planning.correction | 1 | 0 | 1.1 | 0 | 0 |
| pr_generation.maintainer_summary | 1 | 0 | 0.2 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
