# Retrospective: run_v6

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

- **com.orgzlyrevived.debug_292.apk/generateKeystoreNativeKey** ended at `adjudication`
  - `adjudication:no_safe_source_remediation` — open `error_solutions/v2_artifacts/com.orgzlyrevived.debug_292.apk/0_generateKeystoreNativeKey_adjudication.json`
    > The packet establishes documented AndroidKeyStore KeyGenParameterSpec use but supplies no rule-recognized producer that can establish preparedRSA/preparedEC for that same parameter object. Replacing t

## New failure signatures

- `adjudication:no_safe_source_remediation` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0.7 | 0 | 0 |
| evidence_extraction | 1 | 0 | 0.9 | 0 | 0 |
| external_research.research | 2 | 2 | 0.0 | 0 | 0 |
| external_research.synthesis | 2 | 2 | 0.0 | 0 | 0 |
| issue_presentation | 1 | 0 | 0.2 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
