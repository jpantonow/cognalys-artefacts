# Retrospective: run

## Funnel

| Stage | Findings |
|---|---|
| analysed | 3 |
| cause_confirmed | 3 |
| generation_supported | 3 |
| plan_valid | 3 |
| generated | 2 |
| build_passed | 2 |
| published | 0 |

## Coverage

Denominator: 3 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 3 | 100% |
| abstentions | 0 | 0% |
| published | 0 | 0% |

Actions taken: `repair_for_review` 2, `repair_unattended` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **com.orgzlyrevived.debug_292.apk/sha1** ended at `analysis`
  - `analysis:multi_file_fix_supported` — open `error_solutions/evidence_reviews/com.orgzlyrevived.debug_292.apk/0_sha1_evidence.json`
- **com.orgzlyrevived.debug_292.apk/generateKeystoreNativeKey** ended at `validated`
- **com.orgzlyrevived.debug_292.apk/generateKeystoreNativeKey** ended at `validated`

## New failure signatures

- `analysis:multi_file_fix_supported` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 3 | 0 | 1.6 | 0 | 0 |
| code_generation.behavior_review | 3 | 0 | 0.8 | 0 | 0 |
| code_generation.coordinated_file | 6 | 0 | 1.6 | 0 | 0 |
| evidence_extraction | 3 | 0 | 2.7 | 0 | 0 |
| external_research.research | 6 | 3 | 1.2 | 0 | 0 |
| external_research.synthesis | 6 | 3 | 0.6 | 0 | 0 |
| patch_planning | 3 | 0 | 0.8 | 0 | 0 |
| patch_planning.correction | 2 | 0 | 1.4 | 0 | 0 |
| pr_generation.maintainer_summary | 3 | 0 | 0.3 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
