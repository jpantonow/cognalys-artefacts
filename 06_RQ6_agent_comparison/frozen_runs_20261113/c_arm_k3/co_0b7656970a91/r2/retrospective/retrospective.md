# Retrospective: r2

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

- **com.password.monitor_102.apk/appModule$lambda$0$3** ended at `adjudication`
  - `adjudication:policy_scope` — open `error_solutions/v2_artifacts/com.password.monitor_102.apk/0_appModule_lambda_0_3_adjudication.json`
    > The case policy expressly excludes a digest sent out of the process, so it does not authorize the proposed algorithm substitution.
  - `adjudication:external_digest_compatibility` — open `error_solutions/v2_artifacts/com.password.monitor_102.apk/0_appModule_lambda_0_3_adjudication.json`
    > Determine the endpoint's accepted digest and response format, and preserve interoperability before changing the transmitted prefix or comparison suffix.

## New failure signatures

- `adjudication:external_digest_compatibility` — 1 run(s)
- `adjudication:policy_scope` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Replays | Minutes | Hung | Failed |
|---|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0 | 0.7 | 0 | 0 |
| evidence_extraction | 2 | 0 | 0 | 1.6 | 0 | 0 |
| external_research | 1 | 0 | 0 | 0.0 | 0 | 0 |
| external_research.research | 1 | 0 | 0 | 0.4 | 0 | 0 |
| external_research.synthesis | 1 | 0 | 0 | 0.2 | 0 | 0 |
| issue_presentation | 1 | 0 | 0 | 3.4 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
