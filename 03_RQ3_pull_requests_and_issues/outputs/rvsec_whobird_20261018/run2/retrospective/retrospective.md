# Retrospective: run2

## Funnel

| Stage | Findings |
|---|---|
| analysed | 3 |
| cause_confirmed | 3 |
| generation_supported | 1 |
| plan_valid | 1 |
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
  - `adjudication:fixed_expected_digest_contract` — open `error_solutions/v2_artifacts/org.woheller69.whobird.debug_54.apk/0_checkModels_adjudication.json`
    > Changing only the two computed MD5 algorithms makes them incomparable with the four fixed MD5 expected values and changes the file-deletion/navigation behavior. The authoritative producer, update proc
- **org.woheller69.whobird.debug_54.apk/lambda$downloadModels$10** ended at `adjudication`
  - `adjudication:no_safe_fix` — open `error_solutions/evidence_reviews/org.woheller69.whobird.debug_54.apk/1_lambda_downloadModels_10_evidence.json`
    > Each reported java.security.MessageDigest.getInstance call is supplied the literal "MD5", which violates the MessageDigestSpec algorithm allow-list requiring SHA-256, SHA-384, or SHA-512 (CLM-001, CLM
- **org.woheller69.whobird.debug_54.apk/lambda$downloadModels$4** ended at `adjudication`
  - `adjudication:authoritative replacement checksum values and their compatibility contract are unknown` — open `error_solutions/v2_artifacts/org.woheller69.whobird.debug_54.apk/2_lambda_downloadModels_4_adjudication.json`
    > The source fixes acceptance on embedded MD5 values but does not identify who produces replacement values or whether downloaded artifacts, releases, or another program must continue to use MD5. A patch

## New failure signatures

- `adjudication:authoritative replacement checksum values and their compatibility contract are unknown` — 1 run(s)
- `adjudication:fixed_expected_digest_contract` — 1 run(s)

## Recurring across runs

- `adjudication:no_safe_fix` — 8 run(s)

## Reappeared after being absent

- `adjudication:no_safe_fix` — 8 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 3 | 0 | 1.5 | 0 | 0 |
| evidence_extraction | 3 | 0 | 2.3 | 0 | 0 |
| external_research.research | 3 | 0 | 2.8 | 0 | 0 |
| external_research.synthesis | 3 | 0 | 1.4 | 0 | 0 |
| issue_presentation | 2 | 0 | 0.2 | 0 | 0 |
| patch_planning | 1 | 0 | 0.4 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
