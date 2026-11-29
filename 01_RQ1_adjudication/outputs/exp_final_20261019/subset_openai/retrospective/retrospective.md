# Retrospective: subset_openai

## Funnel

| Stage | Findings |
|---|---|
| analysed | 10 |
| cause_confirmed | 7 |
| generation_supported | 5 |
| plan_valid | 5 |
| generated | 3 |
| build_passed | 2 |
| published | 0 |

## Coverage

Denominator: 11 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 5 | 45% |
| abstentions | 5 | 45% |
| published | 0 | 0% |

Actions taken: `abstain` 5, `invalid` 1, `repair_for_review` 5

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **com.gelakinetic.mtgfam_99.apk/fetch** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/com.gelakinetic.mtgfam_99.apk/8_fetch_adjudication.json`
    > No source-confirmed cause for the reported required-predicate violation: the reviewed method passes resource-derived `sk.getEncoded()` bytes to the governed constructor, but the available evidence doe
  - `adjudication:the available source does not establish whether the resource-derived bytes lack the required randomized provenance or in` — open `error_solutions/v2_artifacts/com.gelakinetic.mtgfam_99.apk/8_fetch_adjudication.json`
    > The required `randomized[iv]` predicate cannot be confirmed violated from the bounded source: the byte flow begins at an unavailable resource value and the verified rule does not define provenance rec
- **com.gelakinetic.mtgfam_99.apk/fetch** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/com.gelakinetic.mtgfam_99.apk/9_fetch_adjudication.json`
    > No source-level cause has been established for the reported required-provenance condition: the reviewed source constructs the governed SecretKeySpec, but the rule does not define the provenance predic
  - `adjudication:the reported required-provenance violation is not source-established: the governing rule does not define preparedkeymate` — open `error_solutions/v2_artifacts/com.gelakinetic.mtgfam_99.apk/9_fetch_adjudication.json`
    > No safe edit can be selected until the detector semantics establish which source facts satisfy or violate the reported provenance requirement.
- **com.leekleak.trafficlight_38.apk/getSecretKey** ended at `validated`
- **eu.faircode.email_2322.apk/getFingerprint** ended at `adjudication`
  - `adjudication:algorithm-selection-source` — open `error_solutions/v2_artifacts/eu.faircode.email_2322.apk/2_getFingerprint_adjudication.json`
    > The reviewed method passes its `hash` parameter to the governed factory, but the packet establishes only that SHA1 reached that parameter in observed runs. It does not provide the declaration, feasibl
  - `adjudication:caller-binding` — open `error_solutions/v2_artifacts/eu.faircode.email_2322.apk/2_getFingerprint_adjudication.json`
    > The supplied one-argument caller does not bind conclusively to the supplied two-argument target. The appropriate source file(s) for an algorithm-selection edit cannot be determined from the packet.
- **me.diamondforge.tokn_19.apk/getOrCreateKey** ended at `validated`
- **org.cry.otp_31.apk/hmac_sha** ended at `build`
  - `build:original_finding_source_predicate_still_present` — open `application_results/build_validation/4187ba41bc5c/production/logs/projects/fecf588f20.log`
    > original_finding_source_predicate_still_present
- **org.fedorahosted.freeotp_48.apk/decrypt** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/org.fedorahosted.freeotp_48.apk/5_decrypt_adjudication.json`
    > Matched documented false-positive shape: the rule constrains AlgorithmParameters.getInstance to a legacy fixed allow-list that excludes the standard GCM name used at the governed call; consequently, n
  - `adjudication:the reported constraint matches the rule’s documented false-positive shape: a jca-standard algorithmparameters name gcm` — open `error_solutions/v2_artifacts/org.fedorahosted.freeotp_48.apk/5_decrypt_adjudication.json`
    > There is no confirmed repository defect to repair for the reported allow-list condition.
- **org.quantumbadger.redreader_117.apk/parseConfig** ended at `adjudication`
  - `adjudication:the remediation target is unresolved: the packet identifies the decrypt-side consumer but no writable encryption produce` — open `error_solutions/v2_artifacts/org.quantumbadger.redreader_117.apk/10_parseConfig_adjudication.json`
    > Identify the ciphertext/configuration producer or the record field that carries the encryption IV before generating a behavior-preserving change.
  - `adjudication:changing the decryption iv risks breaking the external or persisted ciphertext contract. the reviewer must determine whe` — open `error_solutions/v2_artifacts/org.quantumbadger.redreader_117.apk/10_parseConfig_adjudication.json`
    > Any remediation must preserve decryption of existing configuration data and use the same IV parameters as the corresponding encryption operation.
- **org.quantumbadger.redreader_117.apk/sha1** ended at `generation`
  - `generation:semantic:rename_target_already_declared` — open `error_solutions/coordinated_drafts/org.quantumbadger.redreader_117.apk/6_sha1/semantic_validation.json`
    > sha256 is already declared in src/main/java/org/quantumbadger/redreader/common/General.kt
  - `generation:semantic:stored_derived_value_changed` — open `error_solutions/coordinated_drafts/org.quantumbadger.redreader_117.apk/6_sha1/semantic_validation.json`
    > the patch changes MessageDigest.getInstance("SHA-1"), and the value it derives is stored (src/main/java/org/quantumbadger/redreader/reddit/RedditSubredditManager.java:100: return General.sha1(user.use
  - `generation:semantic:unnecessary_public_api_expansion` — open `error_solutions/coordinated_drafts/org.quantumbadger.redreader_117.apk/6_sha1/semantic_validation.json`
    > sha256
- **systems.sieber.droid_scep_7.apk/CertReq** ended at `generation`
  - `generation:semantic:rejects_caller_supplied_value` — open `error_solutions/coordinated_drafts/systems.sieber.droid_scep_7.apk/7_CertReq/semantic_validation.json`
    > the patch makes the method reject values its callers may already pass -- a user setting, a stored record or a protocol field -- so existing users stop working: isKeyLen: if (isKeyLen != 3072 && isKeyL
- **com.craxiom.networksurvey_114.apk/getOrCreateKey** ended at `crashed`
  - `crashed:sslerror: httpsconnectionpool host=<x> port=<n> : max retries exceeded with url: <path> caused by sslerror ssleoferror <` — open `error_solutions/solutions_tracking.json`
    > SSLError: HTTPSConnectionPool(host='api.openai.com', port=443): Max retries exceeded with url: /v1/responses (Caused by SSLError(SSLEOFError(8, '[SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in vio

## New failure signatures

- `adjudication:algorithm-selection-source` — 1 run(s)
- `adjudication:caller-binding` — 1 run(s)
- `adjudication:changing the decryption iv risks breaking the external or persisted ciphertext contract. the reviewer must determine whe` — 1 run(s)
- `adjudication:the available source does not establish whether the resource-derived bytes lack the required randomized provenance or in` — 1 run(s)
- `adjudication:the remediation target is unresolved: the packet identifies the decrypt-side consumer but no writable encryption produce` — 1 run(s)
- `adjudication:the reported constraint matches the rule’s documented false-positive shape: a jca-standard algorithmparameters name gcm` — 1 run(s)
- `adjudication:the reported required-provenance violation is not source-established: the governing rule does not define preparedkeymate` — 1 run(s)
- `crashed:sslerror: httpsconnectionpool host=<x> port=<n> : max retries exceeded with url: <path> caused by sslerror ssleoferror <` — 1 run(s)
- `generation:semantic:rejects_caller_supplied_value` — 1 run(s)
- `generation:semantic:rename_target_already_declared` — 1 run(s)
- `generation:semantic:unnecessary_public_api_expansion` — 1 run(s)

## Recurring across runs

- `adjudication:cause_unknown` — 24 run(s)
- `build:original_finding_source_predicate_still_present` — 3 run(s)
- `llm:call_failed:external_research.research` — 3 run(s)
- `generation:semantic:stored_derived_value_changed` — 2 run(s)

## Reappeared after being absent

- `build:original_finding_source_predicate_still_present` — 3 run(s)
- `generation:semantic:stored_derived_value_changed` — 2 run(s)

## No longer seen when the same finding ran again

- com.gelakinetic.mtgfam_99.apk/fetch: `adjudication:known_false_positive_shape` (last in run; now ends at `adjudication`)
- com.gelakinetic.mtgfam_99.apk/fetch: `crashed:typeerror: object of type datetime is not json serializable` (last in run; now ends at `adjudication`)
- com.leekleak.trafficlight_38.apk/getSecretKey: `adjudication:no_safe_fix` (last in run; now ends at `validated`)
- eu.faircode.email_2322.apk/getFingerprint: `adjudication:cause_inferred` (last in run; now ends at `adjudication`)
- me.diamondforge.tokn_19.apk/getOrCreateKey: `adjudication:no_safe_fix` (last in run; now ends at `validated`)
- org.cry.otp_31.apk/hmac_sha: `adjudication:known_false_positive_shape` (last in run; now ends at `build`)
- org.fedorahosted.freeotp_48.apk/decrypt: `adjudication:known_false_positive_shape` (last in run; now ends at `adjudication`)
- org.quantumbadger.redreader_117.apk/parseConfig: `adjudication:config_blob_producer_not_in_packet` (last in run; now ends at `adjudication`)
- org.quantumbadger.redreader_117.apk/sha1: `adjudication:policy_forbids_change_to_persisted_filename_digest` (last in run; now ends at `generation`)
- systems.sieber.droid_scep_7.apk/CertReq: `adjudication:cause_inferred` (last in run; now ends at `generation`)
- systems.sieber.droid_scep_7.apk/CertReq: `adjudication:key_size_value_unresolved` (last in run; now ends at `generation`)
- com.craxiom.networksurvey_114.apk/getOrCreateKey: `adjudication:no_safe_fix` (last in run; now ends at `crashed`)

## Verdict changed since an earlier run

- com.gelakinetic.mtgfam_99.apk/fetch: proposed (`validated`, run_20261010_200449) → abstained (`adjudication`); the model was given identical evidence, so the flip is model variance.
- com.leekleak.trafficlight_38.apk/getSecretKey: abstained (`adjudication`, run) → proposed (`validated`); the model was given identical evidence, so the flip is model variance.
- me.diamondforge.tokn_19.apk/getOrCreateKey: abstained (`adjudication`, run) → proposed (`validated`); the model was given identical evidence, so the flip is model variance.
- org.cry.otp_31.apk/hmac_sha: abstained (`adjudication`, run) → proposed (`build`); the model was given identical evidence, so the flip is model variance.
- org.quantumbadger.redreader_117.apk/sha1: abstained (`adjudication`, run) → proposed (`generation`); the model was given identical evidence, so the flip is model variance.
- systems.sieber.droid_scep_7.apk/CertReq: abstained (`adjudication`, run) → proposed (`generation`); the model was given identical evidence, so the flip is model variance.

## Stage history of findings run before

- com.gelakinetic.mtgfam_99.apk/fetch: adjudication → adjudication → adjudication → adjudication → adjudication
- com.gelakinetic.mtgfam_99.apk/fetch: adjudication → adjudication → validated → crashed → adjudication
- com.leekleak.trafficlight_38.apk/getSecretKey: apply → adjudication → adjudication → adjudication → validated
- eu.faircode.email_2322.apk/getFingerprint: adjudication → adjudication → build → build → adjudication → adjudication
- me.diamondforge.tokn_19.apk/getOrCreateKey: build → adjudication → adjudication → adjudication → validated
- org.cry.otp_31.apk/hmac_sha: adjudication → adjudication → build → adjudication → build
- org.fedorahosted.freeotp_48.apk/decrypt: adjudication → adjudication → adjudication → adjudication → adjudication
- org.quantumbadger.redreader_117.apk/parseConfig: adjudication → adjudication → adjudication → adjudication → adjudication
- org.quantumbadger.redreader_117.apk/sha1: adjudication → adjudication → adjudication → adjudication → generation
- systems.sieber.droid_scep_7.apk/CertReq: adjudication → validated → adjudication → adjudication → generation
- com.craxiom.networksurvey_114.apk/getOrCreateKey: validated → adjudication → adjudication → adjudication → crashed

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 10 | 0 | 8.4 | 0 | 0 |
| code_generation.coordinated_file | 11 | 0 | 3.0 | 0 | 0 |
| code_generation.coordinated_file.shape_retry | 4 | 0 | 1.5 | 0 | 0 |
| detector_rule_proposal | 2 | 0 | 0.7 | 0 | 0 |
| evidence_extraction | 10 | 0 | 9.5 | 0 | 0 |
| external_research.research | 11 | 0 | 11.4 | 0 | 1 |
| external_research.synthesis | 10 | 0 | 5.9 | 0 | 0 |
| issue_presentation | 2 | 0 | 0.3 | 0 | 0 |
| patch_planning | 5 | 0 | 2.0 | 0 | 0 |
| patch_planning.correction | 1 | 0 | 0.7 | 0 | 0 |
| pr_generation.maintainer_summary | 3 | 0 | 0.4 | 0 | 0 |
| solutions.base_port | 1 | 0 | 0.1 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
