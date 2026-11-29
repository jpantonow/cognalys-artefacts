# Retrospective: r3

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
  - `plan:generating a new key for the reported cipher.init would replace the persisted key or require a new key-selection format` — open `error_solutions/v2_artifacts/com.yogeshpaliyal.keypass.debug_1442.apk/0_encrypt_patch_plan.json`
    > Generating a new key for the reported Cipher.init would replace the persisted key or require a new key-selection format; the adjudication prohibits both solely for this report. [C2, C3, C4]
  - `plan:generating another key while still passing the existing key to cipher.init does not provide an observed generator for th` — open `error_solutions/v2_artifacts/com.yogeshpaliyal.keypass.debug_1442.apk/0_encrypt_patch_plan.json`
    > Generating another key while still passing the existing key to Cipher.init does not provide an observed generator for the key actually passed. Generating only when the alias is absent is already the f
  - `plan:retrieving the existing entry through another accessor does not generate it and the packet identifies no admitted produc` — open `error_solutions/v2_artifacts/com.yogeshpaliyal.keypass.debug_1442.apk/0_encrypt_patch_plan.json`
    > Retrieving the existing entry through another accessor does not generate it, and the packet identifies no admitted producer for that retrieval. Reconstructing or wrapping its material would evade the 

## New failure signatures

- `plan:generating a new key for the reported cipher.init would replace the persisted key or require a new key-selection format` — 1 run(s)
- `plan:generating another key while still passing the existing key to cipher.init does not provide an observed generator for th` — 1 run(s)
- `plan:retrieving the existing entry through another accessor does not generate it and the packet identifies no admitted produc` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Replays | Minutes | Hung | Failed |
|---|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0 | 1.7 | 0 | 0 |
| evidence_extraction | 2 | 0 | 0 | 3.2 | 0 | 0 |
| external_research | 1 | 0 | 0 | 0.0 | 0 | 0 |
| external_research.research | 1 | 0 | 0 | 0.5 | 0 | 0 |
| external_research.synthesis | 1 | 0 | 0 | 0.4 | 0 | 0 |
| patch_planning | 1 | 0 | 0 | 0.6 | 0 | 0 |
| patch_planning.correction | 1 | 0 | 0 | 0.4 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
