# Retrospective: subset_newpr3

## Funnel

| Stage | Findings |
|---|---|
| analysed | 2 |
| cause_confirmed | 2 |
| generation_supported | 2 |
| plan_valid | 2 |
| generated | 2 |
| build_passed | 2 |
| published | 0 |

## Coverage

Denominator: 2 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 2 | 100% |
| abstentions | 0 | 0% |
| published | 0 | 0% |

Actions taken: `repair_for_review` 2

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **org.quantumbadger.redreader_117.apk/sha1** ended at `validated`
- **rocks.poopjournal.metadataremover_20020.apk/<clinit>** ended at `validated`

## No longer seen when the same finding ran again

- org.quantumbadger.redreader_117.apk/sha1: `generation:semantic:rename_references_not_updated` (last in subset_newpr2; now ends at `validated`)
- org.quantumbadger.redreader_117.apk/sha1: `generation:semantic:unnecessary_public_api_expansion` (last in subset_newpr2; now ends at `validated`)
- rocks.poopjournal.metadataremover_20020.apk/<clinit>: `analysis:proposed_fix_requires_review` (last in subset_newpr2; now ends at `validated`)

## Stage history of findings run before

- org.quantumbadger.redreader_117.apk/sha1: adjudication → generation → generation → build → generation → validated
- rocks.poopjournal.metadataremover_20020.apk/<clinit>: build → crashed → build → build → analysis → validated

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 2 | 1 | 1.1 | 0 | 0 |
| code_generation.coordinated_file | 7 | 0 | 4.8 | 0 | 0 |
| evidence_extraction | 3 | 1 | 1.3 | 0 | 0 |
| external_research.research | 4 | 4 | 0.0 | 0 | 0 |
| external_research.synthesis | 4 | 4 | 0.0 | 0 | 0 |
| patch_planning | 2 | 0 | 1.4 | 0 | 0 |
| pr_generation.maintainer_summary | 2 | 0 | 0.2 | 0 | 0 |
| solutions.base_port | 1 | 0 | 0.5 | 0 | 0 |

## Verified knowledge recorded for later runs

- org.quantumbadger.redreader_117.apk: import org.junit.Test
- org.quantumbadger.redreader_117.apk: import static org.junit.Assert.assertArrayEquals
- org.quantumbadger.redreader_117.apk: import static org.junit.Assert.assertEquals
- org.quantumbadger.redreader_117.apk: import static org.junit.Assert.assertFalse
- org.quantumbadger.redreader_117.apk: import static org.junit.Assert.assertTrue
- org.quantumbadger.redreader_117.apk: import static org.junit.Assert.fail

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
