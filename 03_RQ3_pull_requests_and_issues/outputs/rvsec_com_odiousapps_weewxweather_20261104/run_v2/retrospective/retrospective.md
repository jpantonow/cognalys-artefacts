# Retrospective: run_v2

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

- **com.odiousapps.weewxweather.debug_2002016.apk/<clinit>** ended at `adjudication`
  - `adjudication:no_safe_fix` — open `error_solutions/evidence_reviews/com.odiousapps.weewxweather.debug_2002016.apk/0__clinit__evidence.json`
    > The SSLContext.init trust-manager array contains an application-defined anonymous X509TrustManager rather than managers produced by a TrustManagerFactory, violating generatedTrustManagers. Its trust c

## Recurring across runs

- `adjudication:no_safe_fix` — 13 run(s)

## Reappeared after being absent

- `adjudication:no_safe_fix` — 13 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0.9 | 0 | 0 |
| evidence_extraction | 2 | 0 | 1.6 | 0 | 0 |
| external_research.research | 2 | 2 | 0.0 | 0 | 0 |
| external_research.synthesis | 2 | 2 | 0.0 | 0 | 0 |
| issue_presentation | 1 | 0 | 0.2 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
