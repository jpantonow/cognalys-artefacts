# Retrospective: run

## Funnel

| Stage | Findings |
|---|---|
| analysed | 4 |
| cause_confirmed | 4 |
| generation_supported | 4 |
| plan_valid | 4 |
| generated | 4 |
| build_passed | 3 |
| published | 0 |

## Coverage

Denominator: 4 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 4 | 100% |
| abstentions | 0 | 0% |
| published | 0 | 0% |

Actions taken: `repair_for_review` 3, `repair_unattended` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **com.yogeshpaliyal.keypass.debug_1442.apk/getKey** ended at `validated`
- **com.yogeshpaliyal.keypass.debug_1442.apk/decrypt** ended at `validated`
- **com.yogeshpaliyal.keypass.debug_1442.apk/decrypt** ended at `build`
  - `build:gradle_return_code_<n>` — open `application_results/build_validation/f405a4bcc73a/patched_tests/logs/projects/9024169647.log`
    > gradle_return_code_1
- **com.yogeshpaliyal.keypass.debug_1442.apk/encrypt** ended at `validated`

## Recurring across runs

- `build:gradle_return_code_<n>` — 5 run(s)

## Reappeared after being absent

- `build:gradle_return_code_<n>` — 5 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 4 | 0 | 2.2 | 0 | 0 |
| code_generation.behavior_review | 5 | 0 | 2.1 | 0 | 0 |
| code_generation.coordinated_file | 10 | 0 | 6.1 | 0 | 0 |
| code_generation.single_method | 1 | 0 | 0.1 | 0 | 0 |
| evidence_extraction | 8 | 0 | 7.2 | 0 | 0 |
| external_research.research | 8 | 4 | 1.0 | 0 | 0 |
| external_research.synthesis | 8 | 4 | 0.6 | 0 | 0 |
| patch_planning | 4 | 0 | 1.3 | 0 | 0 |
| patch_planning.correction | 3 | 0 | 2.5 | 0 | 0 |
| pr_generation.maintainer_summary | 3 | 0 | 0.3 | 0 | 0 |

## Verified knowledge recorded for later runs

- com.yogeshpaliyal.keypass.debug_1442.apk: import com.yogeshpaliyal.common.utils.CryptoManager
- com.yogeshpaliyal.keypass.debug_1442.apk: import org.junit.Assert.assertArrayEquals
- com.yogeshpaliyal.keypass.debug_1442.apk: import org.junit.Assert.assertTrue
- com.yogeshpaliyal.keypass.debug_1442.apk: import org.junit.Assert.fail
- com.yogeshpaliyal.keypass.debug_1442.apk: import org.junit.Test
- com.yogeshpaliyal.keypass.debug_1442.apk: import org.junit.runner.RunWith

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
