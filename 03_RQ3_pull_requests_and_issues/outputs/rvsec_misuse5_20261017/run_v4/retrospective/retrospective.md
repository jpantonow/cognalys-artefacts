# Retrospective: run_v4

## Funnel

| Stage | Findings |
|---|---|
| analysed | 2 |
| cause_confirmed | 2 |
| generation_supported | 0 |
| plan_valid | 0 |
| generated | 0 |
| build_passed | 0 |
| published | 0 |

## Coverage

Denominator: 2 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 0 | 0% |
| abstentions | 2 | 100% |
| published | 0 | 0% |

Actions taken: `abstain` 2

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **de.danoeh.antennapod.debug_3120395.apk/getSystemTrustManager** ended at `adjudication`
  - `adjudication:other` — open `error_solutions/v2_artifacts/de.danoeh.antennapod.debug_3120395.apk/0_getSystemTrustManager_adjudication.json`
    > There is no semantics-preserving source edit for the reported predicate: replacing init(null) changes the platform-default trust-store selection and therefore changes what certificates this client tru
- **de.danoeh.antennapod.debug_3120395.apk/<init>** ended at `adjudication`
  - `adjudication:no_safe_fix` — open `error_solutions/evidence_reviews/de.danoeh.antennapod.debug_3120395.apk/1__init__evidence.json`
    > The constructor passes null as the KeyManager[] argument to javax.net.ssl.SSLContext.init. This violates SSLContextSpec's generatedKeyManagers[km] provenance predicate because a platform-default manag

## New failure signatures

- `adjudication:other` — 1 run(s)

## Recurring across runs

- `adjudication:no_safe_fix` — 13 run(s)

## Reappeared after being absent

- `adjudication:no_safe_fix` — 13 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 2 | 0 | 1.3 | 0 | 0 |
| adjudication.correction | 1 | 0 | 0.4 | 0 | 0 |
| evidence_extraction | 4 | 0 | 4.2 | 0 | 0 |
| external_research.research | 4 | 3 | 1.4 | 0 | 0 |
| external_research.synthesis | 4 | 3 | 0.7 | 0 | 0 |
| issue_presentation | 2 | 0 | 0.4 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
