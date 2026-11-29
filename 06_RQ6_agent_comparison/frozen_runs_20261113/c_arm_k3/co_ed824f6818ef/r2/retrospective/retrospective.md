# Retrospective: r2

## Funnel

| Stage | Findings |
|---|---|
| analysed | 1 |
| cause_confirmed | 0 |
| generation_supported | 0 |
| plan_valid | 0 |
| generated | 0 |
| build_passed | 0 |
| published | 0 |

## Coverage

Denominator: 1 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 0 | 0% |
| abstentions | 1 | 100% |
| published | 0 | 0% |

Actions taken: `abstain` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **io.treehouses.remote_6098.apk/encrypt** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/io.treehouses.remote_6098.apk/0_encrypt_adjudication.json`
    > The cause of the reported IV UnsatisfiedConstraint is not established: the rule's numeric constraints refer to offset and length values that the observed constructor event does not bind. The separate 
  - `adjudication:reported_constraint_unresolved` — open `error_solutions/v2_artifacts/io.treehouses.remote_6098.apk/0_encrypt_adjudication.json`
    > The one-argument IV constructor does not bind the offset and length variables used by the rule's numeric constraints. The evidence does not establish which reported constraint failed or how it is eval
  - `adjudication:joint_report_unresolved` — open `error_solutions/v2_artifacts/io.treehouses.remote_6098.apk/0_encrypt_adjudication.json`
    > The joint SecretKeySpec report has no identified failed predicate; the supplied evidence does not establish a repair for that report.

## New failure signatures

- `adjudication:cause_unknown` — 1 run(s)
- `adjudication:joint_report_unresolved` — 1 run(s)
- `adjudication:reported_constraint_unresolved` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Replays | Minutes | Hung | Failed |
|---|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0 | 1.0 | 0 | 0 |
| evidence_extraction | 1 | 0 | 0 | 1.3 | 0 | 0 |
| external_research | 1 | 0 | 0 | 0.0 | 0 | 0 |
| external_research.research | 1 | 0 | 0 | 0.2 | 0 | 0 |
| external_research.synthesis | 1 | 0 | 0 | 0.2 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
