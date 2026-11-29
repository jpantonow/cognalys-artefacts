# Retrospective: r4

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
| abstentions | 1 | 100% |
| published | 0 | 0% |

Actions taken: `abstain` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **org.cry.otp_31.apk/hmac_sha** ended at `adjudication`
  - `adjudication:no established compliant repair for the selected <id> path` — open `error_solutions/v2_artifacts/org.cry.otp_31.apk/0_hmac_sha_adjudication.json`
    > The MAC rule excludes the selected HmacSHA1 algorithm, while the joint key rule also excludes its matching key label. Replacing SHA-1 changes the selected TOTP variant; substituting an allowed but mis

## New failure signatures

- `adjudication:no established compliant repair for the selected <id> path` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Replays | Minutes | Hung | Failed |
|---|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0 | 1.0 | 0 | 0 |
| evidence_extraction | 1 | 0 | 0 | 0.9 | 0 | 0 |
| external_research | 1 | 0 | 0 | 0.0 | 0 | 0 |
| external_research.research | 1 | 0 | 0 | 0.7 | 0 | 0 |
| external_research.synthesis | 1 | 0 | 0 | 0.4 | 0 | 0 |
| issue_presentation | 1 | 0 | 0 | 0.2 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
