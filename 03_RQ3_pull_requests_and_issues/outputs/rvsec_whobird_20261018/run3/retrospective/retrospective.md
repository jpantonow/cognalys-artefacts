# Retrospective: run3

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
    > The reported constraint violation is established: Downloader.java directly invokes java.security.MessageDigest.getInstance("MD5") at four file-verification locations, including the two checkModels cal
- **org.woheller69.whobird.debug_54.apk/lambda$downloadModels$10** ended at `adjudication`
  - `adjudication:no_safe_fix` — open `error_solutions/evidence_reviews/org.woheller69.whobird.debug_54.apk/1_lambda_downloadModels_10_evidence.json`
    > Downloader.java invokes the governed java.security.MessageDigest.getInstance(String) API four times with the literal MD5; MD5 violates the MessageDigestSpec algorithm constraint. The resulting values 
- **org.woheller69.whobird.debug_54.apk/lambda$downloadModels$4** ended at `adjudication`
  - `adjudication:no_safe_fix` — open `error_solutions/evidence_reviews/org.woheller69.whobird.debug_54.apk/2_lambda_downloadModels_4_evidence.json`
    > The governed java.security.MessageDigest factory calls in Downloader.java pass the literal algorithm "MD5", which is outside the verified MessageDigestSpec allow-list of SHA-256, SHA-384, and SHA-512.

## Recurring across runs

- `adjudication:no_safe_fix` — 9 run(s)

## No longer seen when the same finding ran again

- org.woheller69.whobird.debug_54.apk/checkModels: `adjudication:fixed_expected_digest_contract` (last in run2; now ends at `adjudication`)
- org.woheller69.whobird.debug_54.apk/lambda$downloadModels$4: `adjudication:authoritative replacement checksum values and their compatibility contract are unknown` (last in run2; now ends at `adjudication`)

## Stage history of findings run before

- org.woheller69.whobird.debug_54.apk/checkModels: adjudication → adjudication
- org.woheller69.whobird.debug_54.apk/lambda$downloadModels$10: adjudication → adjudication
- org.woheller69.whobird.debug_54.apk/lambda$downloadModels$4: adjudication → adjudication

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 3 | 0 | 1.4 | 0 | 0 |
| evidence_extraction | 3 | 0 | 2.1 | 0 | 0 |
| external_research.research | 3 | 3 | 0.0 | 0 | 0 |
| external_research.synthesis | 3 | 3 | 0.0 | 0 | 0 |
| patch_planning | 3 | 0 | 0.9 | 0 | 0 |
| patch_planning.correction | 1 | 0 | 0.2 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
