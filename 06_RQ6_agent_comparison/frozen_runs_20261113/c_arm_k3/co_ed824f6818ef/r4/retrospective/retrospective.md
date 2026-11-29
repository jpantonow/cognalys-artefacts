# Retrospective: r4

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
    > Unresolved: the reported IV constraint is not shown to fail for the one-argument constructor, whose offset and len are unbound in the rule. The cause of the joint SecretKeySpec report is also not esta
  - `adjudication:reported_cause` — open `error_solutions/v2_artifacts/io.treehouses.remote_6098.apk/0_encrypt_adjudication.json`
    > The source does not establish which constraint fails for the reported IV constructor, and the joint key report is not independently established for the observed positive-iteration path. A change canno

## New failure signatures

- `adjudication:cause_unknown` — 1 run(s)
- `adjudication:reported_cause` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Replays | Minutes | Hung | Failed |
|---|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0 | 0.7 | 0 | 0 |
| evidence_extraction | 1 | 0 | 0 | 0.9 | 0 | 0 |
| external_research | 1 | 0 | 0 | 0.0 | 0 | 0 |
| external_research.research | 1 | 0 | 0 | 0.2 | 0 | 0 |
| external_research.synthesis | 1 | 0 | 0 | 0.2 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
