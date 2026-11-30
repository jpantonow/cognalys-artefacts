# Retrospective: subset_redreader_sha1_v2

## Funnel

| Stage | Findings |
|---|---|
| analysed | 1 |
| cause_confirmed | 1 |
| generation_supported | 1 |
| plan_valid | 1 |
| generated | 1 |
| build_passed | 1 |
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

- **org.quantumbadger.redreader_117.apk/sha1** ended at `validated`

## No longer seen when the same finding ran again

- org.quantumbadger.redreader_117.apk/sha1: `generation:incomplete` (last in subset_redreader_sha1; now ends at `validated`)

## Stage history of findings run before

- org.quantumbadger.redreader_117.apk/sha1: build → generation → validated → validated → generation → validated

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 1 | 0 | 1.1 | 0 | 0 |
| code_generation.behavior_review | 2 | 0 | 1.8 | 0 | 0 |
| code_generation.coordinated_file | 5 | 0 | 14.0 | 0 | 0 |
| code_generation.coordinated_file.shape_retry | 1 | 0 | 1.3 | 0 | 0 |
| evidence_extraction | 2 | 0 | 1.4 | 0 | 0 |
| external_research.research | 2 | 2 | 0.0 | 0 | 0 |
| external_research.synthesis | 2 | 2 | 0.0 | 0 | 0 |
| patch_planning | 1 | 0 | 1.1 | 0 | 0 |
| pr_generation.maintainer_summary | 2 | 0 | 0.4 | 0 | 0 |
| solutions.base_port | 1 | 0 | 0.9 | 0 | 0 |

## Verified knowledge recorded for later runs

- org.quantumbadger.redreader_117.apk: import org.junit.runner.RunWith
- org.quantumbadger.redreader_117.apk: import org.robolectric.RobolectricTestRunner
- org.quantumbadger.redreader_117.apk: import org.quantumbadger.redreader.common.General

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
