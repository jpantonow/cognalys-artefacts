# Retrospective: run_v6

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

- **com.philkes.notallyx.debug_71134.apk/md5Hash** ended at `generation`
  - `generation:semantic:unintended_behavior_change` — open `error_solutions/coordinated_drafts/com.philkes.notallyx.debug_71134.apk/0_md5Hash/semantic_validation.json`

## Recurring across runs

- `generation:semantic:unintended_behavior_change` — 5 run(s)

## Reappeared after being absent

- `generation:semantic:unintended_behavior_change` — 5 run(s)

## No longer seen when the same finding ran again

- com.philkes.notallyx.debug_71134.apk/md5Hash: `analysis:multi_file_fix_supported` (last in run_v5; now ends at `generation`)

## Stage history of findings run before

- com.philkes.notallyx.debug_71134.apk/md5Hash: analysis → generation

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 2 | 2 | 0.0 | 0 | 0 |
| code_generation.behavior_review | 6 | 0 | 2.4 | 0 | 0 |
| code_generation.coordinated_file | 9 | 0 | 3.5 | 0 | 0 |
| evidence_extraction | 4 | 4 | 0.0 | 0 | 0 |
| external_research.research | 4 | 4 | 0.0 | 0 | 0 |
| external_research.synthesis | 4 | 4 | 0.0 | 0 | 0 |
| patch_planning | 2 | 0 | 0.9 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
