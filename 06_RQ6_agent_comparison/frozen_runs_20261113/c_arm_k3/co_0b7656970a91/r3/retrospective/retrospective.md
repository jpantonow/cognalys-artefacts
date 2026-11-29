# Retrospective: r3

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

Actions taken: `classify_no_change` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **com.password.monitor_102.apk/appModule$lambda$0$3** ended at `adjudication`
  - `adjudication:policy_scope` — open `error_solutions/v2_artifacts/com.password.monitor_102.apk/0_appModule_lambda_0_3_adjudication.json`
    > The supplied policy authorizes only an internal, recomputed discriminator with no network or security sink. This digest is derived from password bytes and its prefix is transmitted, so those condition
  - `adjudication:external_digest_compatibility` — open `error_solutions/v2_artifacts/com.password.monitor_102.apk/0_appModule_lambda_0_3_adjudication.json`
    > A reviewer must establish what digest and representation the range service accepts and how its response is compared before a replacement can preserve the lookup. A client-only SHA-256 substitution is 

## New failure signatures

- `adjudication:external_digest_compatibility` — 1 run(s)
- `adjudication:policy_scope` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Replays | Minutes | Hung | Failed |
|---|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0 | 0.7 | 0 | 0 |
| evidence_extraction | 2 | 0 | 0 | 1.5 | 0 | 0 |
| external_research | 1 | 0 | 0 | 0.0 | 0 | 0 |
| external_research.research | 1 | 0 | 0 | 0.1 | 0 | 0 |
| external_research.synthesis | 1 | 0 | 0 | 0.1 | 0 | 0 |
| issue_presentation | 1 | 0 | 0 | 0.3 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
