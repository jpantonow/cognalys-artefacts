# Retrospective: run_v5

## Funnel

| Stage | Findings |
|---|---|
| analysed | 1 |
| cause_confirmed | 1 |
| generation_supported | 1 |
| plan_valid | 1 |
| generated | 0 |
| build_passed | 0 |
| published | 0 |

## Coverage

Denominator: 1 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 1 | 100% |
| abstentions | 0 | 0% |
| published | 0 | 0% |

Actions taken: `repair_unattended` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **com.philkes.notallyx.debug_71134.apk/md5Hash** ended at `analysis`
  - `analysis:multi_file_fix_supported` — open `error_solutions/evidence_reviews/com.philkes.notallyx.debug_71134.apk/0_md5Hash_evidence.json`

## New failure signatures

- `analysis:multi_file_fix_supported` — 1 run(s)

## No longer seen when the same finding ran again

- com.philkes.notallyx.debug_71134.apk/md5Hash: `build:gradle_return_code_<n>` (last in run_v4; now ends at `analysis`)

## Stage history of findings run before

- com.philkes.notallyx.debug_71134.apk/md5Hash: build → analysis

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 2 | 2 | 0.0 | 0 | 0 |
| code_generation.behavior_review | 4 | 0 | 2.0 | 0 | 0 |
| code_generation.coordinated_file | 6 | 0 | 1.9 | 0 | 0 |
| evidence_extraction | 4 | 4 | 0.0 | 0 | 0 |
| external_research.research | 4 | 4 | 0.0 | 0 | 0 |
| external_research.synthesis | 4 | 4 | 0.0 | 0 | 0 |
| patch_planning | 2 | 0 | 0.9 | 0 | 0 |
| pr_generation.maintainer_summary | 1 | 0 | 0.1 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
