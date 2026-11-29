# Retrospective: r4

## Funnel

| Stage | Findings |
|---|---|
| analysed | 1 |
| cause_confirmed | 1 |
| generation_supported | 1 |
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

- **com.yogeshpaliyal.keypass.debug_1442.apk/encrypt** ended at `plan`
  - `plan:changing cryptomanager to generate and use a new key at encryption would alter the persisted key handling that the adjud` — open `error_solutions/v2_artifacts/com.yogeshpaliyal.keypass.debug_1442.apk/0_encrypt_patch_plan.json`
    > Changing CryptoManager to generate and use a new key at encryption would alter the persisted key handling that the adjudication requires unchanged and could make existing settings unreadable. The exis
  - `plan:changing cryptomanager key retrieval or the object supplied to cipher.init would change key handling without evidence th` — open `error_solutions/v2_artifacts/com.yogeshpaliyal.keypass.debug_1442.apk/0_encrypt_patch_plan.json`
    > Changing CryptoManager key retrieval or the object supplied to Cipher.init would change key handling without evidence that it supplies an admitted producer for the reported key. A platform getter alon
  - `plan:changing usersettingsserializer alone cannot establish the producer of the key passed to cipher.init. a coordinated key` — open `error_solutions/v2_artifacts/com.yogeshpaliyal.keypass.debug_1442.apk/0_encrypt_patch_plan.json`
    > Changing UserSettingsSerializer alone cannot establish the producer of the key passed to Cipher.init. A coordinated key or ciphertext migration would require the key-handling change the adjudication d

## New failure signatures

- `plan:changing cryptomanager key retrieval or the object supplied to cipher.init would change key handling without evidence th` — 1 run(s)
- `plan:changing cryptomanager to generate and use a new key at encryption would alter the persisted key handling that the adjud` — 1 run(s)
- `plan:changing usersettingsserializer alone cannot establish the producer of the key passed to cipher.init. a coordinated key` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Replays | Minutes | Hung | Failed |
|---|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0 | 0.5 | 0 | 0 |
| evidence_extraction | 2 | 0 | 0 | 1.8 | 0 | 0 |
| external_research | 1 | 0 | 0 | 0.0 | 0 | 0 |
| external_research.research | 1 | 0 | 0 | 0.7 | 0 | 0 |
| external_research.synthesis | 1 | 0 | 0 | 0.3 | 0 | 0 |
| patch_planning | 1 | 0 | 0 | 0.4 | 0 | 0 |
| patch_planning.correction | 1 | 0 | 0 | 0.6 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
