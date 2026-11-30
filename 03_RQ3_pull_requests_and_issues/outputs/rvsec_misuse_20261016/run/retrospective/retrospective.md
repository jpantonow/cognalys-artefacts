# Retrospective: run

## Funnel

| Stage | Findings |
|---|---|
| analysed | 14 |
| cause_confirmed | 10 |
| generation_supported | 7 |
| plan_valid | 7 |
| generated | 1 |
| build_passed | 1 |
| published | 1 |

## Coverage

Denominator: 14 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 7 | 50% |
| abstentions | 7 | 50% |
| published | 1 | 7% |

Actions taken: `abstain` 7, `repair_for_review` 7

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **org.jimvixx.smsecure.debug_10400.apk/generateMacSecret** ended at `published`
- **org.jimvixx.smsecure.debug_10400.apk/generateMasterSecret** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/org.jimvixx.smsecure.debug_10400.apk/10_generateMasterSecret_adjudication.json`
    > No source-level cause exists to repair for the reported constraint: this is the rule's documented false-positive shape of a SecretKeySpec algorithm association outside its narrow allow-list. The sourc
  - `adjudication:no source-level defect is established for the reported constraint: the documented rule false-positive shape applies to t` — open `error_solutions/v2_artifacts/org.jimvixx.smsecure.debug_10400.apk/10_generateMasterSecret_adjudication.json`
    > No repair can be written from the reported rule violation alone; a replacement algorithm and its required behavior are not established as a repository defect.
- **org.jimvixx.smsecure.debug_10400.apk/getMac** ended at `generation`
  - `generation:semantic:stored_derived_value_changed` — open `error_solutions/coordinated_drafts/org.jimvixx.smsecure.debug_10400.apk/11_getMac/semantic_validation.json`
    > the patch changes Mac.getInstance("HmacSHA1"), and the value it derives is stored (app/src/main/java/org/jimvixx/smsecure/crypto/IdentityKeyUtil.java:130: preferencesEditor.putString(key, value);); a 
- **org.jimvixx.smsecure.debug_10400.apk/getMacBody** ended at `adjudication`
  - `adjudication:reported-order-cause-not-actionable` — open `error_solutions/v2_artifacts/org.jimvixx.smsecure.debug_10400.apk/12_getMacBody_adjudication.json`
    > No source-level nonconforming order sequence is established for the reported `getMacBody` finalization. The established direct path conforms to `Get, Init, FinalWU`; the remaining question concerns un
- **org.jimvixx.smsecure.debug_10400.apk/<init>** ended at `analysis`
  - `analysis:proposed_fix_requires_review` — open `error_solutions/evidence_reviews/org.jimvixx.smsecure.debug_10400.apk/13__init__evidence.json`
- **org.jimvixx.smsecure.debug_10400.apk/generateIterationCount** ended at `generation`
  - `generation:semantic:rejects_caller_supplied_value` — open `error_solutions/coordinated_drafts/org.jimvixx.smsecure.debug_10400.apk/1_generateIterationCount/semantic_validation.json`
    > the patch makes the method reject values its callers may already pass -- a user setting, a stored record or a protocol field -- so existing users stop working: iterations: if (iterations < 10000) -> t
  - `generation:semantic:stored_derived_value_changed` — open `error_solutions/coordinated_drafts/org.jimvixx.smsecure.debug_10400.apk/1_generateIterationCount/semantic_validation.json`
    > the patch changes PBEKeySpec(passphrase.toCharArray(),salt,BENCHMARK_ITERATION_COUNT), and the value it derives is stored (app/src/main/java/org/jimvixx/smsecure/crypto/IdentityKeyUtil.java:130: prefe
  - `generation:semantic:stored_derived_value_changed` — open `error_solutions/coordinated_drafts/org.jimvixx.smsecure.debug_10400.apk/1_generateIterationCount/semantic_validation.json`
    > the patch changes PBEKeySpec(passphrase.toCharArray(),salt,iterations), and the value it derives is stored (app/src/main/java/org/jimvixx/smsecure/crypto/IdentityKeyUtil.java:130: preferencesEditor.pu
- **org.jimvixx.smsecure.debug_10400.apk/generateIterationCount** ended at `generation`
  - `generation:semantic:stored_derived_value_changed` — open `error_solutions/coordinated_drafts/org.jimvixx.smsecure.debug_10400.apk/2_generateIterationCount/semantic_validation.json`
    > the patch changes SecretKeyFactory.getInstance("PBEWITHSHA1AND128BITAES-CBC-BC"), and the value it derives is stored (app/src/main/java/org/jimvixx/smsecure/crypto/IdentityKeyUtil.java:130: preference
  - `generation:semantic:constant_key_material_kept` — open `error_solutions/coordinated_drafts/org.jimvixx.smsecure.debug_10400.apk/2_generateIterationCount/semantic_validation.json`
    > the key material still comes from BENCHMARK_ITERATION_COUNT, the constant this finding reports; the patch moves or wraps it but adds no other source of key material, so the key is as fixed and as publ
- **org.jimvixx.smsecure.debug_10400.apk/getKeyFromPassphrase** ended at `generation`
  - `generation:semantic:constant_key_material_kept` — open `error_solutions/coordinated_drafts/org.jimvixx.smsecure.debug_10400.apk/3_getKeyFromPassphrase/semantic_validation.json`
    > the key material still comes from BENCHMARK_ITERATION_COUNT, the constant this finding reports; the patch moves or wraps it but adds no other source of key material, so the key is as fixed and as publ
- **org.jimvixx.smsecure.debug_10400.apk/getKeyFromPassphrase** ended at `generation`
  - `generation:semantic:existing_test_expectations_rewritten` — open `error_solutions/coordinated_drafts/org.jimvixx.smsecure.debug_10400.apk/4_getKeyFromPassphrase/semantic_validation.json`
    > the patch removes or changes what an existing test expects (1 line(s), e.g. 'assertEquals("restored message", new MasterCipher('); those values are a contract the project already pins, so the change a
  - `generation:semantic:constant_key_material_kept` — open `error_solutions/coordinated_drafts/org.jimvixx.smsecure.debug_10400.apk/4_getKeyFromPassphrase/semantic_validation.json`
    > the key material still comes from "HmacSHA1", the constant this finding reports; the patch moves or wraps it but adds no other source of key material, so the key is as fixed and as public as before. D
- **org.jimvixx.smsecure.debug_10400.apk/getCipherFromPassphrase** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/org.jimvixx.smsecure.debug_10400.apk/5_getCipherFromPassphrase_adjudication.json`
    > No source-level cause is confirmed: the key derived by SecretKeyFactory.generateSecret is passed to Cipher.init, but whether it lacks CipherSpec's required key-provenance predicate is unresolved.
  - `adjudication:required-key-provenance cause is unconfirmed` — open `error_solutions/v2_artifacts/org.jimvixx.smsecure.debug_10400.apk/5_getCipherFromPassphrase_adjudication.json`
    > CipherSpec requires a provenance predicate for the key passed to Cipher.init, but the supplied source and rule evidence do not establish whether the SecretKeyFactory result carries, or fails to carry,
- **org.jimvixx.smsecure.debug_10400.apk/encryptWithPassphrase** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/org.jimvixx.smsecure.debug_10400.apk/6_encryptWithPassphrase_adjudication.json`
    > No source-level cause for the reported order violation exists in the reviewed path: the tracked javax.crypto.Cipher follows Get → Init → FINWOU (input-bearing doFinal), which CipherSpec permits. The r
  - `adjudication:no_source_level_order_defect_to_repair` — open `error_solutions/v2_artifacts/org.jimvixx.smsecure.debug_10400.apk/6_encryptWithPassphrase_adjudication.json`
    > The asserted order defect is contradicted by the established source lifecycle: javax.crypto.Cipher is created, initialized, then finalized with the permitted input-bearing one-shot doFinal form. Chang
- **org.jimvixx.smsecure.debug_10400.apk/getMacForPassphrase** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/org.jimvixx.smsecure.debug_10400.apk/7_getMacForPassphrase_adjudication.json`
    > Matched documented false-positive shape: a SecretKeySpec construction uses the standard HmacSHA1 Mac algorithm outside the rule's narrow four-value allow-list; no source-level cause exists to repair f
  - `adjudication:the reported constraint matches the rule<x>s intentionally narrow allow-list. there is no source-level defect to repair` — open `error_solutions/v2_artifacts/org.jimvixx.smsecure.debug_10400.apk/7_getMacForPassphrase_adjudication.json`
    > No behavior-preserving source edit can be generated from this finding because the governing rule itself records this shape as an overrestriction rather than an application defect.
- **org.jimvixx.smsecure.debug_10400.apk/getMacForPassphrase** ended at `adjudication`
  - `adjudication:no_safe_fix` — open `error_solutions/evidence_reviews/org.jimvixx.smsecure.debug_10400.apk/8_getMacForPassphrase_evidence.json`
    > The reported literal HmacSHA1 use matches MacSpec's documented known-false-positive shape: a policy-only HmacSHA1 exclusion whose validity depends on a governing security policy not established for th
- **org.jimvixx.smsecure.debug_10400.apk/macWithPassphrase** ended at `adjudication`
  - `adjudication:no_safe_fix` — open `error_solutions/evidence_reviews/org.jimvixx.smsecure.debug_10400.apk/9_macWithPassphrase_evidence.json`
    > The reported order violation is a documented interprocedural-lifecycle false-positive shape: the reviewed source establishes the permitted Get, Init, FinalWU lifecycle across getMacForPassphrase and m

## New failure signatures

- `adjudication:no source-level defect is established for the reported constraint: the documented rule false-positive shape applies to t` — 1 run(s)
- `adjudication:no_source_level_order_defect_to_repair` — 1 run(s)
- `adjudication:reported-order-cause-not-actionable` — 1 run(s)
- `adjudication:required-key-provenance cause is unconfirmed` — 1 run(s)
- `adjudication:the reported constraint matches the rule<x>s intentionally narrow allow-list. there is no source-level defect to repair` — 1 run(s)
- `generation:semantic:constant_key_material_kept` — 1 run(s)
- `generation:semantic:existing_test_expectations_rewritten` — 1 run(s)
- `generation:semantic:rejects_caller_supplied_value` — 1 run(s)
- `generation:semantic:stored_derived_value_changed` — 1 run(s)

## Recurring across runs

- `adjudication:cause_unknown` — 23 run(s)
- `adjudication:no_safe_fix` — 8 run(s)
- `analysis:proposed_fix_requires_review` — 5 run(s)

## Reappeared after being absent

- `adjudication:no_safe_fix` — 8 run(s)
- `analysis:proposed_fix_requires_review` — 5 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 14 | 0 | 10.9 | 0 | 0 |
| adjudication.correction | 2 | 0 | 0.9 | 0 | 0 |
| code_generation.coordinated_file | 23 | 0 | 13.6 | 0 | 0 |
| code_generation.coordinated_file.shape_retry | 2 | 0 | 1.8 | 0 | 0 |
| evidence_extraction | 14 | 0 | 12.5 | 0 | 0 |
| external_research.research | 14 | 0 | 17.4 | 0 | 0 |
| external_research.synthesis | 14 | 0 | 8.6 | 0 | 0 |
| issue_presentation | 3 | 0 | 0.3 | 0 | 0 |
| patch_planning | 7 | 0 | 3.4 | 0 | 0 |
| pr_generation.maintainer_summary | 2 | 0 | 0.2 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
