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

- **nl.privacydragon.bookwyrm.debug_16.apk/LogIn** ended at `validated`
- **nl.privacydragon.bookwyrm.debug_16.apk/onCreate** ended at `validated`

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 2 | 0 | 2.2 | 0 | 0 |
| code_generation.behavior_review | 2 | 0 | 0.8 | 0 | 0 |
| code_generation.coordinated_file | 4 | 0 | 1.7 | 0 | 0 |
| evidence_extraction | 4 | 0 | 4.4 | 0 | 0 |
| external_research.research | 4 | 2 | 0.8 | 0 | 0 |
| external_research.synthesis | 4 | 2 | 0.3 | 0 | 0 |
| patch_planning | 2 | 0 | 1.8 | 0 | 0 |
| patch_planning.correction | 2 | 0 | 2.0 | 0 | 0 |
| pr_generation.maintainer_summary | 2 | 0 | 0.4 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
