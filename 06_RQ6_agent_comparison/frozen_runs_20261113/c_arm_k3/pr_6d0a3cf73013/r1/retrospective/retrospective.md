# Retrospective: r1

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

Actions taken: `repair_for_review` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **me.ash.reader.debug_47.apk/setupSsl** ended at `validated`

## Model calls

| Stage | Calls | Cache hits | Replays | Minutes | Hung | Failed |
|---|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0 | 0.7 | 0 | 0 |
| code_generation.behavior_review | 2 | 0 | 0 | 1.3 | 0 | 0 |
| code_generation.coordinated_file | 3 | 0 | 0 | 7.6 | 0 | 0 |
| evidence_extraction | 1 | 0 | 0 | 0.8 | 0 | 0 |
| external_research | 1 | 0 | 0 | 0.0 | 0 | 0 |
| external_research.research | 1 | 0 | 0 | 0.2 | 0 | 0 |
| external_research.synthesis | 1 | 0 | 0 | 0.2 | 0 | 0 |
| patch_planning | 1 | 0 | 0 | 0.9 | 0 | 0 |
| pr_generation.maintainer_summary | 1 | 0 | 0 | 0.5 | 0 | 0 |

## Verified knowledge recorded for later runs

- me.ash.reader.debug_47.apk: import okhttp3.OkHttpClient
- me.ash.reader.debug_47.apk: import org.junit.Assert.assertSame
- me.ash.reader.debug_47.apk: import org.junit.Assert.assertTrue
- me.ash.reader.debug_47.apk: import org.junit.Rule
- me.ash.reader.debug_47.apk: import org.junit.Test
- me.ash.reader.debug_47.apk: import org.junit.rules.TemporaryFolder
- me.ash.reader.debug_47.apk: import org.mockito.Mockito

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
