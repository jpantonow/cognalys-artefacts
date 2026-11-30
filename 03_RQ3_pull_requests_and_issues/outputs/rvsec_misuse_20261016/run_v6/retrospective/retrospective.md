# Retrospective: run_v6

## Funnel

| Stage | Findings |
|---|---|
| analysed | 4 |
| cause_confirmed | 4 |
| generation_supported | 4 |
| plan_valid | 3 |
| generated | 0 |
| build_passed | 0 |
| published | 0 |

## Coverage

Denominator: 4 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 3 | 75% |
| abstentions | 1 | 25% |
| published | 0 | 0% |

Actions taken: `abstain` 1, `repair_for_review` 3

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **org.jimvixx.smsecure.debug_10400.apk/generateIterationCount** ended at `generation`
  - `generation:semantic:stored_derived_value_changed` — open `error_solutions/coordinated_drafts/org.jimvixx.smsecure.debug_10400.apk/0_generateIterationCount/semantic_validation.json`
    > the patch changes PBEKeySpec(passphrase.toCharArray(),salt,BENCHMARK_ITERATION_COUNT), and the value it derives is stored (app/src/main/java/org/jimvixx/smsecure/crypto/IdentityKeyUtil.java:130: prefe
- **org.jimvixx.smsecure.debug_10400.apk/getCipherFromPassphrase** ended at `plan`
  - `plan:no concrete producer edit can be selected: the adjudication requires the failed producer condition to be established bef` — open `error_solutions/v2_artifacts/org.jimvixx.smsecure.debug_10400.apk/2_getCipherFromPassphrase_patch_plan.json`
    > No concrete producer edit can be selected: the adjudication requires the failed producer condition to be established before selecting a change, but neither the runtime report nor the supplied rule evi
  - `plan:a replacement cipher or key derivation would require proving compatibility with existing ciphertext an unauthorized beha` — open `error_solutions/v2_artifacts/org.jimvixx.smsecure.debug_10400.apk/2_getCipherFromPassphrase_patch_plan.json`
    > A replacement cipher or key derivation would require proving compatibility with existing ciphertext; an unauthorized behavior-changing migration cannot be used instead [C2, C3, C4].
  - `plan:the three-argument pbekeyspec in generateiterationcount is a separately reported benchmark call not an established produ` — open `error_solutions/v2_artifacts/org.jimvixx.smsecure.debug_10400.apk/2_getCipherFromPassphrase_patch_plan.json`
    > The three-argument PBEKeySpec in generateIterationCount is a separately reported benchmark call, not an established producer of the key supplied to the reported Cipher.init. Editing it alone would not
- **org.jimvixx.smsecure.debug_10400.apk/getMac** ended at `generation`
  - `generation:semantic:reported_value_untouched` — open `error_solutions/coordinated_drafts/org.jimvixx.smsecure.debug_10400.apk/3_getMac/semantic_validation.json`
    > the reported call at MasterCipher.java:191 is unchanged and still receives the reported value HmacSHA1, so the finding is not fixed. Change the value or where it comes from, or decide that no safe fix
- **org.jimvixx.smsecure.debug_10400.apk/getMacBody** ended at `generation`
  - `generation:semantic:stored_derived_value_changed` — open `error_solutions/coordinated_drafts/org.jimvixx.smsecure.debug_10400.apk/4_getMacBody/semantic_validation.json`
    > the patch changes Mac.getInstance("HmacSHA1"), and the value it derives is stored (app/src/main/java/org/jimvixx/smsecure/crypto/IdentityKeyUtil.java:130: preferencesEditor.putString(key, value);); a 
  - `generation:semantic:stored_derived_value_changed` — open `error_solutions/coordinated_drafts/org.jimvixx.smsecure.debug_10400.apk/4_getMacBody/semantic_validation.json`
    > the patch changes Mac.getInstance("HmacSHA1"), and the value it derives is stored (app/src/main/java/org/jimvixx/smsecure/crypto/IdentityKeyUtil.java:130: preferencesEditor.putString(key, value);); a 
  - `generation:semantic:value_still_configures_other_api` — open `error_solutions/coordinated_drafts/org.jimvixx.smsecure.debug_10400.apk/4_getMacBody/semantic_validation.json`
    > the patch gives Mac.getInstance "HmacSHA256" instead of "HmacSHA1", but SecretKeySpec is still given "HmacSHA1" (app/src/main/java/org/jimvixx/smsecure/crypto/AsymmetricMasterCipher.java). Both sides 

## New failure signatures

- `generation:semantic:reported_value_untouched` — 1 run(s)
- `generation:semantic:value_still_configures_other_api` — 1 run(s)
- `plan:a replacement cipher or key derivation would require proving compatibility with existing ciphertext an unauthorized beha` — 1 run(s)
- `plan:no concrete producer edit can be selected: the adjudication requires the failed producer condition to be established bef` — 1 run(s)
- `plan:the three-argument pbekeyspec in generateiterationcount is a separately reported benchmark call not an established produ` — 1 run(s)

## Recurring across runs

- `generation:semantic:stored_derived_value_changed` — 7 run(s)

## Reappeared after being absent

- `generation:semantic:stored_derived_value_changed` — 7 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 5 | 1 | 3.7 | 0 | 0 |
| code_generation.behavior_review | 1 | 0 | 0.7 | 0 | 0 |
| code_generation.coordinated_file | 21 | 0 | 31.1 | 0 | 0 |
| code_generation.coordinated_file.shape_retry | 3 | 0 | 4.3 | 0 | 0 |
| evidence_extraction | 9 | 2 | 6.3 | 0 | 0 |
| external_research.research | 10 | 2 | 4.7 | 0 | 0 |
| external_research.synthesis | 10 | 2 | 3.4 | 0 | 0 |
| patch_planning | 5 | 0 | 4.3 | 0 | 0 |
| patch_planning.correction | 4 | 0 | 5.5 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
