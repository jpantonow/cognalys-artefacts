# Retrospective: r1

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
  - `plan:no supported edit can be selected without changing the adjudicated constraints. in cryptomanager.encrypt the reported ci` — open `error_solutions/v2_artifacts/com.yogeshpaliyal.keypass.debug_1442.apk/0_encrypt_patch_plan.json`
    > No supported edit can be selected without changing the adjudicated constraints. In CryptoManager.encrypt, the reported Cipher.init must receive a key whose admitted producer was observed, while the ex
  - `plan:generating a key under the existing alias risks replacing the key needed for old settings. generating a separate encrypt` — open `error_solutions/v2_artifacts/com.yogeshpaliyal.keypass.debug_1442.apk/0_encrypt_patch_plan.json`
    > Generating a key under the existing alias risks replacing the key needed for old settings. Generating a separate encryption key would require a new way to persist or recover it and thus a stored-forma
  - `plan:passing createkey’s result directly on first creation does not establish a producer for an already stored entry and the` — open `error_solutions/v2_artifacts/com.yogeshpaliyal.keypass.debug_1442.apk/0_encrypt_patch_plan.json`
    > Passing createKey’s result directly on first creation does not establish a producer for an already stored entry, and the evidence does not establish that it would change the reported call’s object or 

## New failure signatures

- `plan:generating a key under the existing alias risks replacing the key needed for old settings. generating a separate encrypt` — 1 run(s)
- `plan:no supported edit can be selected without changing the adjudicated constraints. in cryptomanager.encrypt the reported ci` — 1 run(s)
- `plan:passing createkey’s result directly on first creation does not establish a producer for an already stored entry and the` — 1 run(s)

## Model calls

| Stage | Calls | Cache hits | Replays | Minutes | Hung | Failed |
|---|---|---|---|---|---|---|
| adjudication | 1 | 0 | 0 | 0.6 | 0 | 0 |
| evidence_extraction | 2 | 0 | 0 | 1.8 | 0 | 0 |
| external_research | 1 | 0 | 0 | 0.0 | 0 | 0 |
| external_research.research | 1 | 0 | 0 | 0.4 | 0 | 0 |
| external_research.synthesis | 1 | 0 | 0 | 0.2 | 0 | 0 |
| patch_planning | 1 | 0 | 0 | 0.6 | 0 | 0 |
| patch_planning.correction | 1 | 0 | 0 | 0.9 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
