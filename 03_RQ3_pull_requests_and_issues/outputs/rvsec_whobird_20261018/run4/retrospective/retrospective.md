# Retrospective: run4

## Funnel

| Stage | Findings |
|---|---|
| analysed | 3 |
| cause_confirmed | 3 |
| generation_supported | 3 |
| plan_valid | 3 |
| generated | 0 |
| build_passed | 0 |
| published | 0 |

## Coverage

Denominator: 3 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 0 | 0% |
| abstentions | 3 | 100% |
| published | 0 | 0% |

Actions taken: `abstain` 3

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **org.woheller69.whobird.debug_54.apk/checkModels** ended at `adjudication`
  - `adjudication:no_safe_fix` — open `error_solutions/evidence_reviews/org.woheller69.whobird.debug_54.apk/0_checkModels_evidence.json`
    > The governed java.security.MessageDigest.getInstance calls in Downloader.java use the literal MD5, which violates the MessageDigestSpec algorithm allow-list requiring SHA-256, SHA-384, or SHA-512. The
- **org.woheller69.whobird.debug_54.apk/lambda$downloadModels$10** ended at `adjudication`
  - `adjudication:no_safe_fix` — open `error_solutions/evidence_reviews/org.woheller69.whobird.debug_54.apk/1_lambda_downloadModels_10_evidence.json`
    > Four resolved java.security.MessageDigest.getInstance calls use the literal MD5, which violates the reported MessageDigest rule constraint requiring SHA-256, SHA-384, or SHA-512. These digests gate ac
- **org.woheller69.whobird.debug_54.apk/lambda$downloadModels$4** ended at `adjudication`
  - `adjudication:no_safe_fix` — open `error_solutions/evidence_reviews/org.woheller69.whobird.debug_54.apk/2_lambda_downloadModels_4_evidence.json`
    > The reported constraint is violated: the complete reviewed Downloader.java source has four governed java.security.MessageDigest.getInstance calls with literal "MD5", while the MessageDigest rule permi

## Recurring across runs

- `adjudication:no_safe_fix` — 10 run(s)

## Stage history of findings run before

- org.woheller69.whobird.debug_54.apk/checkModels: adjudication → adjudication → adjudication
- org.woheller69.whobird.debug_54.apk/lambda$downloadModels$10: adjudication → adjudication → adjudication
- org.woheller69.whobird.debug_54.apk/lambda$downloadModels$4: adjudication → adjudication → adjudication

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 3 | 0 | 1.8 | 0 | 0 |
| evidence_extraction | 3 | 0 | 2.5 | 0 | 0 |
| external_research.research | 3 | 3 | 0.0 | 0 | 0 |
| external_research.synthesis | 3 | 3 | 0.0 | 0 | 0 |
| patch_planning | 3 | 0 | 0.9 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
