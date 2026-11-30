# Retrospective: run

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

- **io.github.exclude0122.xivpn.debug_484.apk/<clinit>** ended at `validated`
- **network.loki.messenger.fdroid.debug_4545.apk/createRegularNodeOkHttpClient** ended at `validated`

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 2 | 0 | 2.0 | 0 | 0 |
| adjudication.correction | 1 | 0 | 0.2 | 0 | 0 |
| code_generation.coordinated_file | 6 | 0 | 2.9 | 0 | 0 |
| code_generation.coordinated_file.shape_retry | 1 | 0 | 1.1 | 0 | 0 |
| evidence_extraction | 3 | 0 | 2.2 | 0 | 0 |
| external_research.research | 2 | 0 | 2.5 | 0 | 0 |
| external_research.synthesis | 2 | 0 | 1.1 | 0 | 0 |
| patch_planning | 2 | 0 | 1.3 | 0 | 0 |
| pr_generation.maintainer_summary | 2 | 0 | 0.2 | 0 | 0 |

## Verified knowledge recorded for later runs

- io.github.exclude0122.xivpn.debug_484.apk: import static org.junit.Assert.assertFalse
- io.github.exclude0122.xivpn.debug_484.apk: import static org.junit.Assert.assertNotNull
- io.github.exclude0122.xivpn.debug_484.apk: import static org.junit.Assert.assertTrue
- io.github.exclude0122.xivpn.debug_484.apk: import org.junit.Test
- network.loki.messenger.fdroid.debug_4545.apk: import org.junit.Assert.assertTrue
- network.loki.messenger.fdroid.debug_4545.apk: import org.junit.Test

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
