# Retrospective: run_v2

## Funnel

| Stage | Findings |
|---|---|
| analysed | 1 |
| cause_confirmed | 1 |
| generation_supported | 1 |
| plan_valid | 1 |
| generated | 0 |
| build_passed | 0 |
| published | 0 |

## Coverage

Denominator: 1 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 1 | 100% |
| abstentions | 0 | 0% |
| published | 0 | 0% |

Actions taken: `repair_for_review` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **com.yogeshpaliyal.keypass.debug_1442.apk/decrypt** ended at `generation`
  - `generation:semantic:caller_iv_refused_by_keystore_key` — open `error_solutions/coordinated_drafts/com.yogeshpaliyal.keypass.debug_1442.apk/0_decrypt/semantic_validation.json`
    > an AndroidKeyStore key requires randomized encryption by default, so Cipher.init refuses a caller-provided IV and every encryption would throw: init(ENCRYPT_MODE, getKeyForNewRecord(), IvParameterSpec

## New failure signatures

- `generation:semantic:caller_iv_refused_by_keystore_key` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0.6 | 0 | 0 |
| code_generation.coordinated_file | 4 | 0 | 3.3 | 0 | 0 |
| evidence_extraction | 2 | 0 | 2.1 | 0 | 0 |
| external_research.research | 2 | 0 | 1.3 | 0 | 0 |
| external_research.synthesis | 2 | 0 | 0.5 | 0 | 0 |
| patch_planning | 1 | 0 | 0.4 | 0 | 0 |
| patch_planning.correction | 1 | 0 | 1.4 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
