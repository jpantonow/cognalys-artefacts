# Retrospective: subset_revisao_lacunas_v6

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

- **org.fedorahosted.freeotp_48.apk/encrypt** ended at `validated`

## No longer seen when the same finding ran again

- org.fedorahosted.freeotp_48.apk/encrypt: `generation:semantic:unintended_behavior_change` (last in subset_revisao_lacunas_v4; now ends at `validated`)

## Stage history of findings run before

- org.fedorahosted.freeotp_48.apk/encrypt: adjudication → validated → generation → generation → generation → validated

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 2 | 2 | 0.0 | 0 | 0 |
| adjudication.correction | 2 | 2 | 0.0 | 0 | 0 |
| code_generation.behavior_review | 5 | 0 | 4.9 | 0 | 0 |
| code_generation.coordinated_file | 11 | 0 | 10.0 | 0 | 0 |
| evidence_extraction | 2 | 2 | 0.0 | 0 | 0 |
| external_research.research | 4 | 4 | 0.0 | 0 | 0 |
| external_research.synthesis | 4 | 4 | 0.0 | 0 | 0 |
| patch_planning | 2 | 1 | 0.7 | 0 | 0 |
| patch_planning.correction | 2 | 0 | 3.0 | 0 | 0 |
| pr_generation.maintainer_summary | 1 | 0 | 0.2 | 0 | 0 |

## Verified knowledge recorded for later runs

- org.fedorahosted.freeotp_48.apk: import org.junit.Assert
- org.fedorahosted.freeotp_48.apk: import org.junit.Test

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
