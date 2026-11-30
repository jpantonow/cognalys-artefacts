# Retrospective: run_v3

## Funnel

| Stage | Findings |
|---|---|
| analysed | 2 |
| cause_confirmed | 2 |
| generation_supported | 2 |
| plan_valid | 2 |
| generated | 0 |
| build_passed | 0 |
| published | 0 |

## Coverage

Denominator: 2 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 2 | 100% |
| abstentions | 0 | 0% |
| published | 0 | 0% |

Actions taken: `repair_for_review` 1, `repair_unattended` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **com.orgzlyrevived.debug_292.apk/sha1** ended at `analysis`
  - `analysis:multi_file_fix_supported` — open `error_solutions/evidence_reviews/com.orgzlyrevived.debug_292.apk/0_sha1_evidence.json`
- **com.orgzlyrevived.debug_292.apk/generateKeystoreNativeKey** ended at `generation`
  - `generation:semantic:unrelated_parameter_changed` — open `error_solutions/coordinated_drafts/com.orgzlyrevived.debug_292.apk/1_generateKeystoreNativeKey/semantic_validation.json`
    > `generateKeystoreNativeKey`: parameter(s) `requireAuthentication` were removed or lost their default value, but the reported finding, its confirmed cause and its strategy do not concern them; Keep eve

## New failure signatures

- `generation:semantic:unrelated_parameter_changed` — 1 run(s)

## Recurring across runs

- `analysis:multi_file_fix_supported` — 2 run(s)

## Reappeared after being absent

- `analysis:multi_file_fix_supported` — 2 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 2 | 0 | 1.4 | 0 | 0 |
| code_generation.behavior_review | 1 | 0 | 0.4 | 0 | 0 |
| code_generation.coordinated_file | 6 | 0 | 2.6 | 0 | 0 |
| evidence_extraction | 2 | 0 | 1.9 | 0 | 0 |
| external_research.research | 4 | 2 | 2.8 | 0 | 0 |
| external_research.synthesis | 4 | 2 | 1.1 | 0 | 0 |
| patch_planning | 2 | 0 | 0.9 | 0 | 0 |
| patch_planning.correction | 1 | 0 | 1.6 | 0 | 0 |
| pr_generation.maintainer_summary | 1 | 0 | 0.2 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
