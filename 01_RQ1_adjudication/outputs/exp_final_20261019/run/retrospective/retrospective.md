# Retrospective: run

## Funnel

| Stage | Findings |
|---|---|
| analysed | 14 |
| cause_confirmed | 9 |
| generation_supported | 0 |
| plan_valid | 0 |
| generated | 0 |
| build_passed | 0 |
| published | 0 |

## Coverage

Denominator: 34 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 0 | 0% |
| abstentions | 12 | 35% |
| published | 0 | 0% |

Actions taken: `abstain` 12, `classify_no_change` 2, `invalid` 20

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **com.beemdevelopment.aegis_81.apk/createCipher** ended at `adjudication`
  - `adjudication:cause_inferred` — open `error_solutions/v2_artifacts/com.beemdevelopment.aegis_81.apk/31_createCipher_adjudication.json`
    > The report matches a documented known false-positive shape: a runtime IV buffer whose provenance the detector cannot establish (randomized[src]). The tag length is 16*8 = 128 bits, inside the allowed 
  - `adjudication:no_source_defect` — open `error_solutions/v2_artifacts/com.beemdevelopment.aegis_81.apk/31_createCipher_adjudication.json`
    > The reported randomized[src] predicate is not shown to be violated. The decryption nonce is a stored IV that the provider generated at encryption, which matches the rule's known false-positive shape. 
- **com.craxiom.networksurvey_114.apk/getOrCreateKey** ended at `adjudication`
  - `adjudication:no_safe_fix` — open `error_solutions/evidence_reviews/com.craxiom.networksurvey_114.apk/3_getOrCreateKey_evidence.json`
    > The reported order violation is the documented Android read idiom: getOrCreateKey calls keyStore.getEntry(KEY_ALIAS, null) and reads SecretKeyEntry.secretKey instead of KeyStore.getKey. Get and Load o
- **com.gelakinetic.mtgfam_99.apk/fetch** ended at `adjudication`
  - `adjudication:known_false_positive_shape` — open `error_solutions/v2_artifacts/com.gelakinetic.mtgfam_99.apk/23_fetch_adjudication.json`
    > The reported randomized[iv] condition matches the rule's documented decryption-IV false-positive shape. Replacing the IV with a random one would break decryption of the embedded ciphertext, so no edit
- **com.leekleak.trafficlight_38.apk/getSecretKey** ended at `adjudication`
  - `adjudication:no_safe_fix` — open `error_solutions/evidence_reviews/com.leekleak.trafficlight_38.apk/4_getSecretKey_evidence.json`
    > Matches the rule's documented false-positive shape for Android reads: getSecretKey reads the key with keyStore.getEntry(alias, null) and SecretKeyEntry.secretKey instead of getKey(alias, password). Th
- **de.stephanlindauer.criticalmaps_104.apk/SHA1** ended at `adjudication`
  - `adjudication:transmitted_digest_forbidden_by_case_policy` — open `error_solutions/v2_artifacts/de.stephanlindauer.criticalmaps_104.apk/11_SHA1_adjudication.json`
    > The case policy authorizes a change only for an in-process digest. Here the digest is sent to the backend: the 'device' token in the PUT to LOCATION_PUT and the 'identifier' in the POST to CHAT_POST. 
- **eu.faircode.email_2322.apk/getFingerprint** ended at `adjudication`
  - `adjudication:cause_inferred` — open `error_solutions/v2_artifacts/eu.faircode.email_2322.apk/12_getFingerprint_adjudication.json`
    > getFingerprint(Context) passes the literal "SHA1" to getFingerprint(context, String), whose MessageDigest.getInstance(hash) at Helper.java:3307 is reported. "SHA1" is outside the allow-list {SHA-256, 
- **io.treehouses.remote_6098.apk/encrypt** ended at `adjudication`
  - `adjudication:cause_inferred` — open `error_solutions/v2_artifacts/io.treehouses.remote_6098.apk/32_encrypt_adjudication.json`
    > Matches the rule's known false-positive shape: an IV whose bytes are sliced from a transformed value (System.arraycopy from an iterated SHA-256 digest of the password and a SecureRandom-filled salt) m
  - `adjudication:false_positive_shape_matched` — open `error_solutions/v2_artifacts/io.treehouses.remote_6098.apk/32_encrypt_adjudication.json`
    > The reported randomized[iv] condition matches the documented false-positive shape for sliced or transformed IV bytes. The source does not establish a violation, so there is nothing to repair.
- **me.diamondforge.tokn_19.apk/getOrCreateKey** ended at `adjudication`
  - `adjudication:no_safe_fix` — open `error_solutions/evidence_reviews/me.diamondforge.tokn_19.apk/14_getOrCreateKey_evidence.json`
    > Matches the rule's known false-positive shape: getOrCreateKey reads a secret key with KeyStore.getEntry(alias, null) cast to SecretKeyEntry and then .secretKey, never calling getKey. The rule's read b
- **org.cry.otp_31.apk/hmac_sha** ended at `adjudication`
  - `adjudication:known_false_positive_shape` — open `error_solutions/v2_artifacts/org.cry.otp_31.apk/17_hmac_sha_adjudication.json`
    > The report matches the rule's documented policy-only HmacSHA1 false-positive shape. The code does what RFC 4226/6238 TOTP interoperability requires and the source holds no defect to repair, so no edit
- **org.fedorahosted.freeotp_48.apk/decrypt** ended at `adjudication`
  - `adjudication:known_false_positive_shape` — open `error_solutions/v2_artifacts/org.fedorahosted.freeotp_48.apk/19_decrypt_adjudication.json`
    > The reported violation matches the rule's documented false-positive shape: a JCA-standard AlgorithmParameters name (GCM) omitted from the CrySL allow-list. The source does not fix the argument value, 
- **org.fedorahosted.freeotp_48.apk/encrypt** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/org.fedorahosted.freeotp_48.apk/20_encrypt_adjudication.json`
    > No source-level cause is established. The key given to Cipher.init in encrypt is a SecretKey method parameter, and the rule requires generatedKey[key, alg(transformation)] || generatedPubkey[key] || g
  - `adjudication:key_origin_predicate_unestablished` — open `error_solutions/v2_artifacts/org.fedorahosted.freeotp_48.apk/20_encrypt_adjudication.json`
    > The source does not show that the key reaching Cipher.init lacks an admitted key-origin predicate. All non-test callers obtain keys from legitimate JCA or Keystore sources, and no hardcoded key materi
- **org.quantumbadger.redreader_117.apk/sha1** ended at `adjudication`
  - `adjudication:policy_forbids_change_to_persisted_filename_digest` — open `error_solutions/v2_artifacts/org.quantumbadger.redreader_117.apk/21_sha1_adjudication.json`
    > The only caller, RedditSubredditManager.getDbFilename, uses the SHA-1 hex as part of the RawObjectDB database filename. That is persisted data keyed by the digest. The case policy's authorization cond
- **org.quantumbadger.redreader_117.apk/parseConfig** ended at `adjudication`
  - `adjudication:config_blob_producer_not_in_packet` — open `error_solutions/v2_artifacts/org.quantumbadger.redreader_117.apk/28_parseConfig_adjudication.json`
    > The code decrypts a config blob in DECRYPT_MODE, so the zero IV must equal the IV the blob's producer used. The encryption side and the blob format are not in the packet. Replacing the IV with a rando
- **systems.sieber.droid_scep_7.apk/CertReq** ended at `adjudication`
  - `adjudication:cause_inferred` — open `error_solutions/v2_artifacts/systems.sieber.droid_scep_7.apk/22_CertReq_adjudication.json`
    > CertReq passes the unvalidated int parameter isKeyLen to KeyPairGenerator.initialize(int) for RSA, so nothing in the source limits it to the rule's {4096, 3072}. Callers supply the value at run time, 
  - `adjudication:key_size_value_unresolved` — open `error_solutions/v2_artifacts/systems.sieber.droid_scep_7.apk/22_CertReq_adjudication.json`
    > The values reaching initialize are not in the packet: the spinner entries for spinnerKeySize, the default_rsa_len resource and the rsa-key-length restriction schema. Without them the source does not s
- **com.sapuseven.untis_29198884.apk/getCacheFile** ended at `crashed`
  - `crashed:typeerror: object of type datetime is not json serializable` — open `error_solutions/solutions_tracking.json`
    > TypeError: Object of type datetime is not JSON serializable
- **com.schwegelbin.openbible_46.apk/getChecksum** ended at `crashed`
  - `crashed:typeerror: object of type datetime is not json serializable` — open `error_solutions/solutions_tracking.json`
    > TypeError: Object of type datetime is not JSON serializable
- **com.password.monitor_102.apk/appModule$lambda$0$3** ended at `crashed`
  - `crashed:typeerror: object of type datetime is not json serializable` — open `error_solutions/solutions_tracking.json`
    > TypeError: Object of type datetime is not JSON serializable
- **com.password.monitor_102.apk/invokeSuspend** ended at `crashed`
  - `crashed:typeerror: object of type datetime is not json serializable` — open `error_solutions/solutions_tracking.json`
    > TypeError: Object of type datetime is not JSON serializable
- **com.vrem.wifianalyzer_71.apk/calculateChildType** ended at `crashed`
  - `crashed:typeerror: object of type datetime is not json serializable` — open `error_solutions/solutions_tracking.json`
    > TypeError: Object of type datetime is not JSON serializable
- **com.vrem.wifianalyzer_71.apk/calculateGraphType** ended at `crashed`
  - `crashed:typeerror: object of type datetime is not json serializable` — open `error_solutions/solutions_tracking.json`
    > TypeError: Object of type datetime is not JSON serializable
- **net.gaast.giggity_769.apk/hashCode** ended at `crashed`
  - `crashed:typeerror: object of type datetime is not json serializable` — open `error_solutions/solutions_tracking.json`
    > TypeError: Object of type datetime is not JSON serializable
- **org.cry.otp_31.apk/<init>** ended at `crashed`
  - `crashed:typeerror: object of type datetime is not json serializable` — open `error_solutions/solutions_tracking.json`
    > TypeError: Object of type datetime is not JSON serializable
- **github.paroj.dsub2000_217.apk/md5Hex** ended at `crashed`
  - `crashed:typeerror: object of type datetime is not json serializable` — open `error_solutions/solutions_tracking.json`
    > TypeError: Object of type datetime is not JSON serializable
- **app.michaelwuensch.bitbanana_79.apk/encodePbkdf2** ended at `crashed`
  - `crashed:typeerror: object of type datetime is not json serializable` — open `error_solutions/solutions_tracking.json`
    > TypeError: Object of type datetime is not JSON serializable
- **com.ivanovsky.passnotes_11700.apk/createHttpClient** ended at `crashed`
  - `crashed:typeerror: object of type datetime is not json serializable` — open `error_solutions/solutions_tracking.json`
    > TypeError: Object of type datetime is not JSON serializable
- **de.lukasneugebauer.nextcloudcookbook_62.apk/configureTrustAllCertificates** ended at `crashed`
  - `crashed:typeerror: object of type datetime is not json serializable` — open `error_solutions/solutions_tracking.json`
    > TypeError: Object of type datetime is not JSON serializable
- **github.paroj.dsub2000_217.apk/<init>** ended at `crashed`
  - `crashed:typeerror: object of type datetime is not json serializable` — open `error_solutions/solutions_tracking.json`
    > TypeError: Object of type datetime is not JSON serializable
- **com.nononsenseapps.feeder.play_4025.apk/trustAllCerts** ended at `crashed`
  - `crashed:typeerror: object of type datetime is not json serializable` — open `error_solutions/solutions_tracking.json`
    > TypeError: Object of type datetime is not JSON serializable
- **app.michaelwuensch.bitbanana_79.apk/encodePbkdf2** ended at `crashed`
  - `crashed:typeerror: object of type datetime is not json serializable` — open `error_solutions/solutions_tracking.json`
    > TypeError: Object of type datetime is not JSON serializable
- **com.gelakinetic.mtgfam_99.apk/fetch** ended at `crashed`
  - `crashed:typeerror: object of type datetime is not json serializable` — open `error_solutions/solutions_tracking.json`
    > TypeError: Object of type datetime is not JSON serializable
- **org.quantumbadger.redreader_117.apk/parseConfig** ended at `crashed`
  - `crashed:typeerror: object of type datetime is not json serializable` — open `error_solutions/solutions_tracking.json`
    > TypeError: Object of type datetime is not JSON serializable
- **org.cry.otp_31.apk/hmac_sha** ended at `crashed`
  - `crashed:typeerror: object of type datetime is not json serializable` — open `error_solutions/solutions_tracking.json`
    > TypeError: Object of type datetime is not JSON serializable
- **io.treehouses.remote_6098.apk/encrypt** ended at `crashed`
  - `crashed:typeerror: object of type datetime is not json serializable` — open `error_solutions/solutions_tracking.json`
    > TypeError: Object of type datetime is not JSON serializable
- **rocks.poopjournal.metadataremover_20020.apk/<clinit>** ended at `crashed`
  - `crashed:typeerror: object of type datetime is not json serializable` — open `error_solutions/solutions_tracking.json`
    > TypeError: Object of type datetime is not JSON serializable

## New failure signatures

- `adjudication:config_blob_producer_not_in_packet` — 1 run(s)
- `adjudication:false_positive_shape_matched` — 1 run(s)
- `adjudication:key_origin_predicate_unestablished` — 1 run(s)
- `adjudication:key_size_value_unresolved` — 1 run(s)
- `adjudication:known_false_positive_shape` — 1 run(s)
- `adjudication:no_source_defect` — 1 run(s)
- `adjudication:policy_forbids_change_to_persisted_filename_digest` — 1 run(s)
- `adjudication:transmitted_digest_forbidden_by_case_policy` — 1 run(s)
- `crashed:typeerror: object of type datetime is not json serializable` — 1 run(s)
- `llm:call_failed:external_research.synthesis` — 1 run(s)

## Recurring across runs

- `adjudication:cause_unknown` — 23 run(s)
- `adjudication:no_safe_fix` — 11 run(s)
- `adjudication:cause_inferred` — 5 run(s)
- `llm:call_failed:external_research.research` — 2 run(s)

## Reappeared after being absent

- `adjudication:cause_inferred` — 5 run(s)
- `adjudication:cause_unknown` — 23 run(s)
- `adjudication:no_safe_fix` — 11 run(s)
- `llm:call_failed:external_research.research` — 2 run(s)

## No longer seen when the same finding ran again

- com.beemdevelopment.aegis_81.apk/createCipher: `adjudication:no source edit can safely repair this report because the reported c<n> constraint failure matches the rule's documented` (last in run_20261010_200449; now ends at `adjudication`)
- com.craxiom.networksurvey_114.apk/getOrCreateKey: `adjudication:the reported order and the separate factory-type constraint are both documented rule false-positive shapes for androidke` (last in run_20261010_200449; now ends at `adjudication`)
- com.gelakinetic.mtgfam_99.apk/fetch: `adjudication:<path> compatibility contract required for a safe decryption-side change` (last in run_20261010_200449; now ends at `adjudication`)
- de.stephanlindauer.criticalmaps_104.apk/SHA1: `adjudication:external digest-value compatibility is unresolved: the transmitted chat identifier and changing device token may be vali` (last in run_20261010_200449; now ends at `adjudication`)
- de.stephanlindauer.criticalmaps_104.apk/SHA1: `adjudication:the supplied authorization conditions fail because the examined usage is transmitted identifiers rather than an internal` (last in run_20261010_200449; now ends at `adjudication`)
- eu.faircode.email_2322.apk/getFingerprint: `build:production_failure_reproduces_on_base_commit` (last in run_20261010_200449; now ends at `adjudication`)
- io.treehouses.remote_6098.apk/encrypt: `adjudication:cause_unknown` (last in run_20261010_200449; now ends at `adjudication`)
- io.treehouses.remote_6098.apk/encrypt: `adjudication:the reported unsatisfiedconstraint cannot be attributed to a concrete violated c<n> requirement: c<n> binds only iv whil` (last in run_20261010_200449; now ends at `adjudication`)
- me.diamondforge.tokn_19.apk/getOrCreateKey: `adjudication:documented_rule_false_positive_no_safe_source_repair` (last in run_20261010_200449; now ends at `adjudication`)
- org.cry.otp_31.apk/hmac_sha: `build:original_finding_source_predicate_still_present` (last in run_20261010_200449; now ends at `adjudication`)
- org.fedorahosted.freeotp_48.apk/decrypt: `adjudication:no_safe_fix` (last in run_20261010_200449; now ends at `adjudication`)
- org.fedorahosted.freeotp_48.apk/encrypt: `adjudication:missing active crysl predicate-producer <path> prevents writing a source change known to satisfy the reported provenance` (last in run_20261010_200449; now ends at `adjudication`)
- org.quantumbadger.redreader_117.apk/sha1: `adjudication:persisted filename compatibility` (last in run_20261010_200449; now ends at `adjudication`)
- org.quantumbadger.redreader_117.apk/parseConfig: `adjudication:changing the decryption iv or configuration representation may invalidate persisted or externally supplied configuration` (last in run_20261010_200449; now ends at `adjudication`)
- org.quantumbadger.redreader_117.apk/parseConfig: `adjudication:the supplied source does not identify how the configuration ciphertext b<n> was produced or where its corresponding cbc` (last in run_20261010_200449; now ends at `adjudication`)
- systems.sieber.droid_scep_7.apk/CertReq: `adjudication:documented_detector_false_positive_shape` (last in run_20261010_200449; now ends at `adjudication`)
- com.sapuseven.untis_29198884.apk/getCacheFile: `apply:not_run` (last in run_20261010_200449; now ends at `crashed`)
- com.schwegelbin.openbible_46.apk/getChecksum: `apply:not_run` (last in run_20261010_200449; now ends at `crashed`)
- com.password.monitor_102.apk/appModule$lambda$0$3: `not_analyzable:the reported class is in the checkout at <path> but declares no method named appmodule$lambda$<n>$<n> extraction_status=` (last in run_20261010_200449; now ends at `crashed`)
- com.password.monitor_102.apk/invokeSuspend: `adjudication:changing the digest changes the prefix sent to apiservice and the suffix used to match its response the endpoint's requi` (last in run_20261010_200449; now ends at `crashed`)
- com.password.monitor_102.apk/invokeSuspend: `adjudication:the source packet does not identify the dependency-injection binding or messagedigest.getinstance call that selects <id>` (last in run_20261010_200449; now ends at `crashed`)
- com.vrem.wifianalyzer_71.apk/calculateChildType: `apply:<path>` (last in run_20261010_200449; now ends at `crashed`)
- net.gaast.giggity_769.apk/hashCode: `apply:original_code_absent_from_base_branch` (last in run_20261010_200449; now ends at `crashed`)
- org.cry.otp_31.apk/<init>: `build:gradle_return_code_<n>` (last in run_20261010_200449; now ends at `crashed`)
- github.paroj.dsub2000_217.apk/md5Hex: `adjudication:persisted jpeg-name compatibility` (last in run_20261010_200449; now ends at `crashed`)
- github.paroj.dsub2000_217.apk/md5Hex: `adjudication:rest token representation contract` (last in run_20261010_200449; now ends at `crashed`)
- app.michaelwuensch.bitbanana_79.apk/encodePbkdf2: `apply:<path>` (last in run_20261010_200449; now ends at `crashed`)
- de.lukasneugebauer.nextcloudcookbook_62.apk/configureTrustAllCertificates: `apply:original_code_absent_from_base_branch` (last in run_20261010_200449; now ends at `crashed`)
- github.paroj.dsub2000_217.apk/<init>: `apply:original_code_absent_from_base_branch` (last in run_20261010_200449; now ends at `crashed`)
- org.quantumbadger.redreader_117.apk/parseConfig: `adjudication:cause_unknown` (last in run_20261010_200449; now ends at `crashed`)
- org.quantumbadger.redreader_117.apk/parseConfig: `adjudication:the required provenance condition cannot be classified as satisfied or violated: the rule does not define preparedkeymat` (last in run_20261010_200449; now ends at `crashed`)
- org.cry.otp_31.apk/hmac_sha: `adjudication:documented_rule_false_positive` (last in run_20261010_200449; now ends at `crashed`)
- io.treehouses.remote_6098.apk/encrypt: `adjudication:cause_unknown` (last in run_20261010_200449; now ends at `crashed`)
- io.treehouses.remote_6098.apk/encrypt: `adjudication:the source and authoritative standalone rule do not identify which secretkeyspecspec constraint or required predicate ca` (last in run_20261010_200449; now ends at `crashed`)
- rocks.poopjournal.metadataremover_20020.apk/<clinit>: `build:production_failure_reproduces_on_base_commit` (last in run_20261010_200449; now ends at `crashed`)

## Verdict changed since an earlier run

- eu.faircode.email_2322.apk/getFingerprint: proposed (`build`, run_20261010_200449) → abstained (`adjudication`); the model was given identical evidence, so the flip is model variance.
- org.cry.otp_31.apk/hmac_sha: proposed (`build`, run_20261010_200449) → abstained (`adjudication`); the model was given identical evidence, so the flip is model variance.

## Stage history of findings run before

- com.beemdevelopment.aegis_81.apk/createCipher: adjudication → adjudication → adjudication → adjudication
- com.craxiom.networksurvey_114.apk/getOrCreateKey: validated → adjudication → adjudication → adjudication
- com.gelakinetic.mtgfam_99.apk/fetch: adjudication → adjudication → adjudication → adjudication
- com.leekleak.trafficlight_38.apk/getSecretKey: apply → adjudication → adjudication → adjudication
- de.stephanlindauer.criticalmaps_104.apk/SHA1: adjudication → adjudication → adjudication → adjudication
- eu.faircode.email_2322.apk/getFingerprint: adjudication → adjudication → build → build → adjudication
- io.treehouses.remote_6098.apk/encrypt: adjudication → adjudication → adjudication → adjudication
- me.diamondforge.tokn_19.apk/getOrCreateKey: build → adjudication → adjudication → adjudication
- org.cry.otp_31.apk/hmac_sha: adjudication → adjudication → build → adjudication
- org.fedorahosted.freeotp_48.apk/decrypt: adjudication → adjudication → adjudication → adjudication
- org.fedorahosted.freeotp_48.apk/encrypt: adjudication → adjudication → adjudication → adjudication
- org.quantumbadger.redreader_117.apk/sha1: adjudication → adjudication → adjudication → adjudication
- org.quantumbadger.redreader_117.apk/parseConfig: adjudication → adjudication → adjudication → adjudication
- systems.sieber.droid_scep_7.apk/CertReq: adjudication → validated → adjudication → adjudication
- com.sapuseven.untis_29198884.apk/getCacheFile: adjudication → build → validated → validated → generated → crashed
- com.schwegelbin.openbible_46.apk/getChecksum: adjudication → adjudication → adjudication → generated → crashed
- com.password.monitor_102.apk/appModule$lambda$0$3: not_analyzable → not_analyzable → adjudication → validated → not_analyzable → crashed
- com.password.monitor_102.apk/invokeSuspend: adjudication → adjudication → adjudication → crashed
- com.vrem.wifianalyzer_71.apk/calculateChildType: build → build → generation → apply → crashed
- com.vrem.wifianalyzer_71.apk/calculateGraphType: adjudication → apply → validated → crashed
- net.gaast.giggity_769.apk/hashCode: adjudication → adjudication → apply → apply → crashed
- org.cry.otp_31.apk/<init>: generation → analysis → build → crashed
- github.paroj.dsub2000_217.apk/md5Hex: adjudication → adjudication → adjudication → crashed
- app.michaelwuensch.bitbanana_79.apk/encodePbkdf2: apply → build → validated → apply → crashed
- com.ivanovsky.passnotes_11700.apk/createHttpClient: adjudication → build → validated → crashed
- de.lukasneugebauer.nextcloudcookbook_62.apk/configureTrustAllCertificates: apply → generation → apply → apply → crashed
- github.paroj.dsub2000_217.apk/<init>: generation → apply → validated → apply → crashed
- com.nononsenseapps.feeder.play_4025.apk/trustAllCerts: validated → validated → validated → crashed
- app.michaelwuensch.bitbanana_79.apk/encodePbkdf2: apply → crashed → validated → crashed
- com.gelakinetic.mtgfam_99.apk/fetch: adjudication → adjudication → validated → crashed
- org.quantumbadger.redreader_117.apk/parseConfig: adjudication → adjudication → adjudication → crashed
- org.cry.otp_31.apk/hmac_sha: adjudication → validated → adjudication → crashed
- io.treehouses.remote_6098.apk/encrypt: adjudication → adjudication → adjudication → crashed
- rocks.poopjournal.metadataremover_20020.apk/<clinit>: adjudication → build → build → crashed

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 14 | 0 | 3.2 | 0 | 0 |
| detector_rule_proposal | 3 | 0 | 0.5 | 0 | 0 |
| evidence_extraction | 14 | 0 | 6.7 | 0 | 0 |
| external_research.research | 49 | 15 | 0.0 | 0 | 34 |
| external_research.synthesis | 15 | 0 | 6.2 | 0 | 1 |
| issue_presentation | 9 | 0 | 0.9 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
