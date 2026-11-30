# Retrospective: run

## Funnel

| Stage | Findings |
|---|---|
| analysed | 5 |
| cause_confirmed | 3 |
| generation_supported | 3 |
| plan_valid | 3 |
| generated | 2 |
| build_passed | 2 |
| published | 0 |

## Coverage

Denominator: 5 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 3 | 60% |
| abstentions | 2 | 40% |
| published | 0 | 0% |

Actions taken: `abstain` 2, `repair_for_review` 3

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **com.vitorpamplona.amethyst.debug_464.apk/decrypt** ended at `validated`
- **com.vitorpamplona.amethyst.debug_464.apk/decrypt** ended at `validated`
- **com.vitorpamplona.amethyst.debug_464.apk/encrypt** ended at `generation`
  - `generation:semantic:constant_key_material_kept` — open `error_solutions/coordinated_drafts/com.vitorpamplona.amethyst.debug_464.apk/2_encrypt/semantic_validation.json`
    > the key material still comes from GCM_TAG_LENGTH_BITS, the constant this finding reports; the patch moves or wraps it but adds no other source of key material, so the key is as fixed and as public as 
- **com.vitorpamplona.amethyst.debug_464.apk/<init>** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/com.vitorpamplona.amethyst.debug_464.apk/3__init__adjudication.json`
    > The wrapper definitely passes caller-provided bytes through FixedKey to a resolved javax.crypto.Mac.init call, but no supplied source establishes whether those bytes satisfy generatedKey[key,_]. The j
- **com.vitorpamplona.amethyst.debug_464.apk/doFinal** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/com.vitorpamplona.amethyst.debug_464.apk/5_doFinal_adjudication.json`
    > No source-level MacSpec order cause is established in the reviewed target: its doFinal, update, and init methods belong to the native MacInstance wrapper and delegate to HMac, while MacSpec governs ja
  - `adjudication:the source required to identify a repair target is absent: the runtime report names macinstance.jvmandroid.kt:<n> while` — open `error_solutions/v2_artifacts/com.vitorpamplona.amethyst.debug_464.apk/5_doFinal_adjudication.json`
    > A patch cannot safely be written against the native wrapper as a remedy for a JVM javax.crypto.Mac rule finding. The missing JVM/Android implementation and its receiver resolution are necessary to sel

## New failure signatures

- `adjudication:the source required to identify a repair target is absent: the runtime report names macinstance.jvmandroid.kt:<n> while` — 1 run(s)
- `generation:semantic:constant_key_material_kept` — 1 run(s)

## Recurring across runs

- `adjudication:cause_unknown` — 25 run(s)

## Reappeared after being absent

- `adjudication:cause_unknown` — 25 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 6 | 0 | 4.3 | 0 | 0 |
| adjudication.correction | 1 | 0 | 0.4 | 0 | 0 |
| code_generation.behavior_review | 2 | 0 | 0.5 | 0 | 0 |
| code_generation.coordinated_file | 13 | 0 | 4.7 | 0 | 0 |
| evidence_extraction | 12 | 0 | 10.2 | 0 | 0 |
| external_research.research | 12 | 4 | 4.6 | 0 | 0 |
| external_research.synthesis | 12 | 4 | 3.1 | 0 | 0 |
| patch_planning | 4 | 0 | 1.3 | 0 | 0 |
| patch_planning.correction | 2 | 0 | 1.1 | 0 | 0 |
| pr_generation.maintainer_summary | 2 | 0 | 0.3 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
