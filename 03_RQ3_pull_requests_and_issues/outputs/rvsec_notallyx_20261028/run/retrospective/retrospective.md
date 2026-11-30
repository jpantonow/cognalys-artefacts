# Retrospective: run

## Funnel

| Stage | Findings |
|---|---|
| analysed | 1 |
| cause_confirmed | 1 |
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
| abstentions | 0 | 0% |
| published | 0 | 0% |

Actions taken: `await_policy` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **com.philkes.notallyx.debug_71134.apk/md5Hash** ended at `adjudication`
  - `adjudication:rename_safety_authorization_missing` — open `error_solutions/v2_artifacts/com.philkes.notallyx.debug_71134.apk/0_md5Hash_adjudication.json`
    > The case policy forbids making a function named md5 compute a different digest and permits renaming only with rename_safety authorization. No such authorization is supplied. A compatible migration the

## New failure signatures

- `adjudication:rename_safety_authorization_missing` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0.9 | 0 | 0 |
| evidence_extraction | 2 | 0 | 2.0 | 0 | 0 |
| external_research.research | 2 | 0 | 1.5 | 0 | 0 |
| external_research.synthesis | 2 | 0 | 0.7 | 0 | 0 |
| issue_presentation | 1 | 0 | 0.2 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
