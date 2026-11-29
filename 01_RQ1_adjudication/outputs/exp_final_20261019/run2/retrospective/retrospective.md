# Retrospective: run2

## Funnel

| Stage | Findings |
|---|---|
| analysed | 34 |
| cause_confirmed | 30 |
| generation_supported | 18 |
| plan_valid | 18 |
| generated | 15 |
| build_passed | 10 |
| published | 0 |

## Coverage

Denominator: 34 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 17 | 50% |
| abstentions | 13 | 38% |
| published | 0 | 0% |

Actions taken: `abstain` 13, `classify_no_change` 4, `repair_for_review` 17

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **app.michaelwuensch.bitbanana_79.apk/encodePbkdf2** ended at `validated`
- **app.michaelwuensch.bitbanana_79.apk/encodePbkdf2** ended at `build`
  - `build:unreported exception ioexception must be caught or declared to be thrown` — open `application_results/build_validation/744531f6d880/production/logs/projects/8e68a5fbec.log`
    > unreported exception IOException; must be caught or declared to be thrown
- **com.beemdevelopment.aegis_81.apk/createCipher** ended at `adjudication`
  - `adjudication:no_safe_fix` — open `error_solutions/evidence_reviews/com.beemdevelopment.aegis_81.apk/31_createCipher_evidence.json`
    > The reported unsatisfied constraint matches the rule's documented false-positive shape: the reviewed two-argument c1 constructor has an allowed 128-bit tag length, but the rule references offset and l
- **com.craxiom.networksurvey_114.apk/getOrCreateKey** ended at `validated`
- **com.gelakinetic.mtgfam_99.apk/fetch** ended at `adjudication`
  - `adjudication:the required compatible change target is unresolved: the packet identifies decryption of base<n> ciphertext with the fix` — open `error_solutions/v2_artifacts/com.gelakinetic.mtgfam_99.apk/23_fetch_adjudication.json`
    > The encryption producer and IV-bearing ciphertext representation that must be changed are not identified in the supplied source evidence.
  - `adjudication:the patch must preserve decryption of existing ciphertext and any service persisted-record or protocol format that suppl` — open `error_solutions/v2_artifacts/com.gelakinetic.mtgfam_99.apk/23_fetch_adjudication.json`
    > Changing the IV or ciphertext layout without the applicable compatibility contract can break existing encrypted values or an external counterpart.
- **com.gelakinetic.mtgfam_99.apk/fetch** ended at `validated`
- **com.ivanovsky.passnotes_11700.apk/createHttpClient** ended at `validated`
- **com.leekleak.trafficlight_38.apk/getSecretKey** ended at `validated`
- **com.nononsenseapps.feeder.play_4025.apk/trustAllCerts** ended at `validated`
- **com.password.monitor_102.apk/appModule$lambda$0$3** ended at `adjudication`
  - `adjudication:external digest protocol compatibility is unresolved: changing <id> changes the hexadecimal digest and hence the five-ch` — open `error_solutions/v2_artifacts/com.password.monitor_102.apk/5_appModule_lambda_0_3_adjudication.json`
    > The external endpoint's accepted digest algorithm, prefix encoding, and migration semantics are unknown. A Gradle build, unit tests, source predicate recheck, and androidTest compilation cannot establ
- **com.password.monitor_102.apk/invokeSuspend** ended at `adjudication`
  - `adjudication:a safe replacement cannot be written as a client-only patch until the external range api contract establishes an accepte` — open `error_solutions/v2_artifacts/com.password.monitor_102.apk/6_invokeSuspend_adjudication.json`
    > The digest-derived prefix is sent to an external endpoint and the locally retained suffix is compared with endpoint response data. The supplied evidence does not establish that a SHA-2-derived represe
- **com.sapuseven.untis_29198884.apk/getCacheFile** ended at `validated`
- **com.schwegelbin.openbible_46.apk/getChecksum** ended at `adjudication`
  - `adjudication:the expected translation.sha value is externally supplied but its algorithm encoding and coordinated migration contract` — open `error_solutions/v2_artifacts/com.schwegelbin.openbible_46.apk/8_getChecksum_adjudication.json`
    > The derived digest is compared against an externally produced expected value. A client-only SHA-256 substitution is not safe until the external producer's representation and migration path are establi
  - `adjudication:the external producer and its migration target are outside the supplied repository evidence so the coordinated change ca` — open `error_solutions/v2_artifacts/com.schwegelbin.openbible_46.apk/8_getChecksum_adjudication.json`
    > A safe fix requires an identified external producer-side artifact or contract change in addition to the known client source location.
- **com.vrem.wifianalyzer_71.apk/calculateGraphType** ended at `adjudication`
  - `adjudication:comparison_constant_provenance_missing` — open `error_solutions/v2_artifacts/com.vrem.wifianalyzer_71.apk/10_calculateGraphType_adjudication.json`
    > A compatible multi-file change cannot be written safely because the packet does not establish how TYPE1, TYPE2, and TYPE3 were derived, which package identities or build variants they classify, or the
- **com.vrem.wifianalyzer_71.apk/calculateChildType** ended at `adjudication`
  - `adjudication:no_safe_fix` — open `error_solutions/evidence_reviews/com.vrem.wifianalyzer_71.apk/9_calculateChildType_evidence.json`
    > The governed java.security.MessageDigest factory invocation uses the literal "MD5", which is outside MessageDigestSpec's required SHA-256/SHA-384/SHA-512 allow-list.
- **de.lukasneugebauer.nextcloudcookbook_62.apk/configureTrustAllCertificates** ended at `apply`
  - `apply:original_code_absent_from_base_branch` — open `application_results/execution_report.json`
    > ORIGINAL_CODE_ABSENT_FROM_BASE_BRANCH
- **de.stephanlindauer.criticalmaps_104.apk/SHA1** ended at `adjudication`
  - `adjudication:a <id> replacement changes the transmitted digest representation while backend cross-release and remote-storage <path> r` — open `error_solutions/v2_artifacts/de.stephanlindauer.criticalmaps_104.apk/11_SHA1_adjudication.json`
    > A safe edit cannot be authored under the supplied authorization because the transmitted values may be consumed or compared outside the reviewed client.
- **eu.faircode.email_2322.apk/getFingerprint** ended at `adjudication`
  - `adjudication:the sha<n>-producing source expression and the resolved <path> of the reviewed two-argument method are not established` — open `error_solutions/v2_artifacts/eu.faircode.email_2322.apk/12_getFingerprint_adjudication.json`
    > The reported method accepts its algorithm as a parameter; the packet establishes SHA1 only at runtime and does not identify the caller or expression that supplies it.
  - `adjudication:the digest-derived certificate fingerprint may have an external persisted cross-release protocol identity or security co` — open `error_solutions/v2_artifacts/eu.faircode.email_2322.apk/12_getFingerprint_adjudication.json`
    > Replacing SHA1 can change the fingerprint bytes and textual representation. The bounded consumer inventory does not establish that every consumer recomputes the same value in-process.
- **github.paroj.dsub2000_217.apk/md5Hex** ended at `adjudication`
  - `adjudication:persisted image-file names are derived from md<n>hex output changing md<n> changes those names and the packet does not e` — open `error_solutions/v2_artifacts/github.paroj.dsub2000_217.apk/13_md5Hex_adjudication.json`
    > The output is used in persistent file names, while cross-release compatibility and migration behavior are not established.
  - `adjudication:the md<n>hex-derived rest t query parameter may be subject to an external md<n>-compatible server contract. a patch must` — open `error_solutions/v2_artifacts/github.paroj.dsub2000_217.apk/13_md5Hex_adjudication.json`
    > The server-side semantics and accepted algorithm/output format for the REST token remain unresolved.
- **github.paroj.dsub2000_217.apk/<init>** ended at `validated`
- **io.treehouses.remote_6098.apk/encrypt** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/io.treehouses.remote_6098.apk/32_encrypt_adjudication.json`
    > No source-level cause is confirmed: the governed IvParameterSpec(iv) call is present, but the supplied evidence cannot determine whether its digest-derived IV violates randomized[iv] or the rule's unb
  - `adjudication:the source does not establish that the digest-derived iv lacks randomized iv nor does it establish how the rule's unboun` — open `error_solutions/v2_artifacts/io.treehouses.remote_6098.apk/32_encrypt_adjudication.json`
    > Obtain authoritative predicate-provenance and c1 constraint semantics before selecting an edit. The absent detector message is not itself the blocker.
  - `adjudication:changing encryption to use a separately generated iv may require changing the salt-prefixed ciphertext representation an` — open `error_solutions/v2_artifacts/io.treehouses.remote_6098.apk/32_encrypt_adjudication.json`
    > A reviewer must establish the persisted/wire-format contract and require backward decryption compatibility or authorize a versioned migration.
- **io.treehouses.remote_6098.apk/encrypt** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/io.treehouses.remote_6098.apk/33_encrypt_adjudication.json`
    > No source-level violated SecretKeySpecSpec predicate is confirmed. The source establishes a valid governed c1-shaped call with AES and byte-array material, while the remaining length and provenance re
  - `adjudication:the reported generic unsatisfiedconstraint cannot be tied to a source-level failed rule condition. the aes allow-list an` — open `error_solutions/v2_artifacts/io.treehouses.remote_6098.apk/33_encrypt_adjudication.json`
    > An edit cannot be selected safely until authoritative rule/detector semantics establish whether the issue is c1 length evaluation, preparedKeyMaterial/randomized provenance, or another condition. The 
- **me.diamondforge.tokn_19.apk/getOrCreateKey** ended at `validated`
- **net.gaast.giggity_769.apk/hashCode** ended at `apply`
  - `apply:original_code_absent_from_base_branch` — open `application_results/execution_report.json`
    > ORIGINAL_CODE_ABSENT_FROM_BASE_BRANCH
- **org.cry.otp_31.apk/<init>** ended at `build`
  - `build:original_finding_source_predicate_still_present` — open `application_results/build_validation/9da181fd6978/production/logs/projects/0760e6f426.log`
    > original_finding_source_predicate_still_present
- **org.cry.otp_31.apk/hmac_sha** ended at `generation`
  - `generation:semantic:protocol_mandated_algorithm` — open `error_solutions/coordinated_drafts/org.cry.otp_31.apk/17_hmac_sha/semantic_validation.json`
    > the code implements HOTP/TOTP (RFC 4226, RFC 6238), and the patch replaces HmacSHA1: codes must match the authenticator the account was enrolled with, which uses the algorithm recorded at enrolment (S
- **org.cry.otp_31.apk/hmac_sha** ended at `adjudication`
  - `adjudication:no_safe_fix` — open `error_solutions/evidence_reviews/org.cry.otp_31.apk/18_hmac_sha_evidence.json`
    > Matched documented false-positive shape: a valid SecretKeySpec API-boundary construction uses the RAW key-format label, which lies outside the rule's narrow keyAlgorithm allow-list. The source-level c
- **org.fedorahosted.freeotp_48.apk/decrypt** ended at `adjudication`
  - `adjudication:no application-source edit is justified for the reported constraint: forcing an allow-listed name would require a <path>` — open `error_solutions/v2_artifacts/org.fedorahosted.freeotp_48.apk/19_decrypt_adjudication.json`
    > The reported condition is a documented CrySL allow-list/API-name mismatch, not a confirmed application defect. A patch must not replace `GCM` merely to satisfy the obsolete list.
- **org.fedorahosted.freeotp_48.apk/encrypt** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/org.fedorahosted.freeotp_48.apk/20_encrypt_adjudication.json`
    > The reported governed Cipher.init receives the caller-supplied key parameter, but the supplied evidence does not establish an accepted CrySL key-origin predicate for every production value reaching th
  - `adjudication:the supplied source and rendered report establish an unproven crysl predicate but do not establish whether the actual ke` — open `error_solutions/v2_artifacts/org.fedorahosted.freeotp_48.apk/20_encrypt_adjudication.json`
    > Before writing a change, obtain the installed predicate-producer definitions and provenance trace for the AndroidKeyStore, SecretKeyFactory, and production callers. The reviewer must distinguish a rea
- **org.quantumbadger.redreader_117.apk/sha1** ended at `generation`
  - `generation:semantic:stored_derived_value_changed` — open `error_solutions/coordinated_drafts/org.quantumbadger.redreader_117.apk/21_sha1/semantic_validation.json`
    > the patch changes MessageDigest.getInstance("SHA-1"), and the value it derives is stored (src/main/java/org/quantumbadger/redreader/reddit/RedditSubredditManager.java:100: return General.sha1(user.use
- **org.quantumbadger.redreader_117.apk/parseConfig** ended at `adjudication`
  - `adjudication:the packet does not contain the configuration ciphertext producer or format definition needed to write a correct decrypt` — open `error_solutions/v2_artifacts/org.quantumbadger.redreader_117.apk/28_parseConfig_adjudication.json`
    > Replacing the fixed IV locally with random material would make decryption incompatible with ciphertext encrypted under the existing parameters. Without the producer/format source, no safe source chang
  - `adjudication:the configuration record compatibility contract is unresolved. a remediation must preserve the ability to decrypt existi` — open `error_solutions/v2_artifacts/org.quantumbadger.redreader_117.apk/28_parseConfig_adjudication.json`
    > A reviewer must verify whether records use a fixed legacy IV, embed an IV, derive it through another convention, or are governed by an external producer before approving any format or migration change
- **org.quantumbadger.redreader_117.apk/parseConfig** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/org.quantumbadger.redreader_117.apk/29_parseConfig_adjudication.json`
    > No source-level cause for the reported UnsatisfiedConstraint is confirmed. The source establishes that b1 reaches the governed AES SecretKeySpec constructor through appIds(context), but the rule-requi
  - `adjudication:required-provenance predicate and diagnostic attribution are unresolved: the rule names <path> but supplies neither thei` — open `error_solutions/v2_artifacts/org.quantumbadger.redreader_117.apk/29_parseConfig_adjudication.json`
    > The reported required predicate is not source-established as satisfied or violated, and the diagnostic text cannot be treated as a substitute for missing rule-engine semantics.
  - `adjudication:changing the current b<n> bytes risks breaking compatibility with configuration records that are processed using the exi` — open `error_solutions/v2_artifacts/org.quantumbadger.redreader_117.apk/29_parseConfig_adjudication.json`
    > The packet establishes the current constructor input path but not the persisted or external contract governing records encrypted for that path.
- **rocks.poopjournal.metadataremover_20020.apk/<clinit>** ended at `build`
  - `build:production_failure_reproduces_on_base_commit` — open `application_results/build_validation/40d39da41dec/production/logs/projects/be04b4d231-3.log`
    > production_failure_reproduces_on_base_commit
- **systems.sieber.droid_scep_7.apk/CertReq** ended at `validated`

## New failure signatures

- `adjudication:a <id> replacement changes the transmitted digest representation while backend cross-release and remote-storage <path> r` — 1 run(s)
- `adjudication:a safe replacement cannot be written as a client-only patch until the external range api contract establishes an accepte` — 1 run(s)
- `adjudication:changing encryption to use a separately generated iv may require changing the salt-prefixed ciphertext representation an` — 1 run(s)
- `adjudication:changing the current b<n> bytes risks breaking compatibility with configuration records that are processed using the exi` — 1 run(s)
- `adjudication:comparison_constant_provenance_missing` — 1 run(s)
- `adjudication:external digest protocol compatibility is unresolved: changing <id> changes the hexadecimal digest and hence the five-ch` — 1 run(s)
- `adjudication:no application-source edit is justified for the reported constraint: forcing an allow-listed name would require a <path>` — 1 run(s)
- `adjudication:persisted image-file names are derived from md<n>hex output changing md<n> changes those names and the packet does not e` — 1 run(s)
- `adjudication:required-provenance predicate and diagnostic attribution are unresolved: the rule names <path> but supplies neither thei` — 1 run(s)
- `adjudication:the configuration record compatibility contract is unresolved. a remediation must preserve the ability to decrypt existi` — 1 run(s)
- `adjudication:the digest-derived certificate fingerprint may have an external persisted cross-release protocol identity or security co` — 1 run(s)
- `adjudication:the expected translation.sha value is externally supplied but its algorithm encoding and coordinated migration contract` — 1 run(s)
- `adjudication:the external producer and its migration target are outside the supplied repository evidence so the coordinated change ca` — 1 run(s)
- `adjudication:the md<n>hex-derived rest t query parameter may be subject to an external md<n>-compatible server contract. a patch must` — 1 run(s)
- `adjudication:the packet does not contain the configuration ciphertext producer or format definition needed to write a correct decrypt` — 1 run(s)
- `adjudication:the patch must preserve decryption of existing ciphertext and any service persisted-record or protocol format that suppl` — 1 run(s)
- `adjudication:the reported generic unsatisfiedconstraint cannot be tied to a source-level failed rule condition. the aes allow-list an` — 1 run(s)
- `adjudication:the required compatible change target is unresolved: the packet identifies decryption of base<n> ciphertext with the fix` — 1 run(s)
- `adjudication:the sha<n>-producing source expression and the resolved <path> of the reviewed two-argument method are not established` — 1 run(s)
- `adjudication:the source does not establish that the digest-derived iv lacks randomized iv nor does it establish how the rule's unboun` — 1 run(s)
- `adjudication:the supplied source and rendered report establish an unproven crysl predicate but do not establish whether the actual ke` — 1 run(s)
- `build:unreported exception ioexception must be caught or declared to be thrown` — 1 run(s)
- `generation:semantic:protocol_mandated_algorithm` — 1 run(s)

## Recurring across runs

- `adjudication:cause_unknown` — 25 run(s)
- `adjudication:no_safe_fix` — 11 run(s)
- `build:production_failure_reproduces_on_base_commit` — 8 run(s)
- `apply:original_code_absent_from_base_branch` — 5 run(s)
- `build:original_finding_source_predicate_still_present` — 4 run(s)
- `generation:semantic:stored_derived_value_changed` — 3 run(s)

## Reappeared after being absent

- `adjudication:no_safe_fix` — 11 run(s)
- `apply:original_code_absent_from_base_branch` — 5 run(s)
- `build:production_failure_reproduces_on_base_commit` — 8 run(s)

## No longer seen when the same finding ran again

- app.michaelwuensch.bitbanana_79.apk/encodePbkdf2: `crashed:typeerror: object of type datetime is not json serializable` (last in run; now ends at `validated`)
- app.michaelwuensch.bitbanana_79.apk/encodePbkdf2: `crashed:typeerror: object of type datetime is not json serializable` (last in run; now ends at `build`)
- com.beemdevelopment.aegis_81.apk/createCipher: `adjudication:cause_inferred` (last in run; now ends at `adjudication`)
- com.beemdevelopment.aegis_81.apk/createCipher: `adjudication:no_source_defect` (last in run; now ends at `adjudication`)
- com.craxiom.networksurvey_114.apk/getOrCreateKey: `crashed:sslerror: httpsconnectionpool host=<x> port=<n> : max retries exceeded with url: <path> caused by sslerror ssleoferror <` (last in subset_openai; now ends at `validated`)
- com.gelakinetic.mtgfam_99.apk/fetch: `adjudication:cause_unknown` (last in subset_openai; now ends at `adjudication`)
- com.gelakinetic.mtgfam_99.apk/fetch: `adjudication:the available source does not establish whether the resource-derived bytes lack the required randomized provenance or in` (last in subset_openai; now ends at `adjudication`)
- com.gelakinetic.mtgfam_99.apk/fetch: `adjudication:cause_unknown` (last in subset_openai; now ends at `validated`)
- com.gelakinetic.mtgfam_99.apk/fetch: `adjudication:the reported required-provenance violation is not source-established: the governing rule does not define preparedkeymate` (last in subset_openai; now ends at `validated`)
- com.ivanovsky.passnotes_11700.apk/createHttpClient: `crashed:typeerror: object of type datetime is not json serializable` (last in run; now ends at `validated`)
- com.nononsenseapps.feeder.play_4025.apk/trustAllCerts: `crashed:typeerror: object of type datetime is not json serializable` (last in run; now ends at `validated`)
- com.password.monitor_102.apk/appModule$lambda$0$3: `crashed:typeerror: object of type datetime is not json serializable` (last in run; now ends at `adjudication`)
- com.password.monitor_102.apk/invokeSuspend: `crashed:typeerror: object of type datetime is not json serializable` (last in run; now ends at `adjudication`)
- com.sapuseven.untis_29198884.apk/getCacheFile: `crashed:typeerror: object of type datetime is not json serializable` (last in run; now ends at `validated`)
- com.schwegelbin.openbible_46.apk/getChecksum: `crashed:typeerror: object of type datetime is not json serializable` (last in run; now ends at `adjudication`)
- com.vrem.wifianalyzer_71.apk/calculateGraphType: `crashed:typeerror: object of type datetime is not json serializable` (last in run; now ends at `adjudication`)
- com.vrem.wifianalyzer_71.apk/calculateChildType: `crashed:typeerror: object of type datetime is not json serializable` (last in run; now ends at `adjudication`)
- de.lukasneugebauer.nextcloudcookbook_62.apk/configureTrustAllCertificates: `crashed:typeerror: object of type datetime is not json serializable` (last in run; now ends at `apply`)
- de.stephanlindauer.criticalmaps_104.apk/SHA1: `adjudication:transmitted_digest_forbidden_by_case_policy` (last in run; now ends at `adjudication`)
- eu.faircode.email_2322.apk/getFingerprint: `adjudication:algorithm-selection-source` (last in subset_openai; now ends at `adjudication`)
- eu.faircode.email_2322.apk/getFingerprint: `adjudication:caller-binding` (last in subset_openai; now ends at `adjudication`)
- github.paroj.dsub2000_217.apk/md5Hex: `crashed:typeerror: object of type datetime is not json serializable` (last in run; now ends at `adjudication`)
- github.paroj.dsub2000_217.apk/<init>: `crashed:typeerror: object of type datetime is not json serializable` (last in run; now ends at `validated`)
- io.treehouses.remote_6098.apk/encrypt: `adjudication:cause_inferred` (last in run; now ends at `adjudication`)
- io.treehouses.remote_6098.apk/encrypt: `adjudication:false_positive_shape_matched` (last in run; now ends at `adjudication`)
- io.treehouses.remote_6098.apk/encrypt: `crashed:typeerror: object of type datetime is not json serializable` (last in run; now ends at `adjudication`)
- net.gaast.giggity_769.apk/hashCode: `crashed:typeerror: object of type datetime is not json serializable` (last in run; now ends at `apply`)
- org.cry.otp_31.apk/<init>: `crashed:typeerror: object of type datetime is not json serializable` (last in run; now ends at `build`)
- org.cry.otp_31.apk/hmac_sha: `build:original_finding_source_predicate_still_present` (last in subset_openai; now ends at `generation`)
- org.cry.otp_31.apk/hmac_sha: `crashed:typeerror: object of type datetime is not json serializable` (last in run; now ends at `adjudication`)
- org.fedorahosted.freeotp_48.apk/decrypt: `adjudication:cause_unknown` (last in subset_openai; now ends at `adjudication`)
- org.fedorahosted.freeotp_48.apk/decrypt: `adjudication:the reported constraint matches the rule’s documented false-positive shape: a jca-standard algorithmparameters name gcm` (last in subset_openai; now ends at `adjudication`)
- org.fedorahosted.freeotp_48.apk/encrypt: `adjudication:key_origin_predicate_unestablished` (last in run; now ends at `adjudication`)
- org.quantumbadger.redreader_117.apk/sha1: `generation:semantic:rename_target_already_declared` (last in subset_openai; now ends at `generation`)
- org.quantumbadger.redreader_117.apk/sha1: `generation:semantic:unnecessary_public_api_expansion` (last in subset_openai; now ends at `generation`)
- org.quantumbadger.redreader_117.apk/parseConfig: `adjudication:changing the decryption iv risks breaking the external or persisted ciphertext contract. the reviewer must determine whe` (last in subset_openai; now ends at `adjudication`)
- org.quantumbadger.redreader_117.apk/parseConfig: `adjudication:the remediation target is unresolved: the packet identifies the decrypt-side consumer but no writable encryption produce` (last in subset_openai; now ends at `adjudication`)
- org.quantumbadger.redreader_117.apk/parseConfig: `crashed:typeerror: object of type datetime is not json serializable` (last in run; now ends at `adjudication`)
- rocks.poopjournal.metadataremover_20020.apk/<clinit>: `crashed:typeerror: object of type datetime is not json serializable` (last in run; now ends at `build`)
- systems.sieber.droid_scep_7.apk/CertReq: `generation:semantic:rejects_caller_supplied_value` (last in subset_openai; now ends at `validated`)

## Verdict changed since an earlier run

- com.craxiom.networksurvey_114.apk/getOrCreateKey: abstained (`adjudication`, run) → proposed (`validated`); the model was given identical evidence, so the flip is model variance.
- com.gelakinetic.mtgfam_99.apk/fetch: abstained (`adjudication`, subset_openai) → proposed (`validated`); the model was given identical evidence, so the flip is model variance.
- com.password.monitor_102.apk/appModule$lambda$0$3: proposed (`validated`, run_20261011_134205) → abstained (`adjudication`); the model was given identical evidence, so the flip is model variance.
- com.schwegelbin.openbible_46.apk/getChecksum: proposed (`generated`, run_20261010_200449) → abstained (`adjudication`); the model was given identical evidence, so the flip is model variance.
- com.vrem.wifianalyzer_71.apk/calculateGraphType: proposed (`validated`, run_20261010_200449) → abstained (`adjudication`); the model was given identical evidence, so the flip is model variance.
- com.vrem.wifianalyzer_71.apk/calculateChildType: proposed (`apply`, run_20261010_200449) → abstained (`adjudication`); the model was given identical evidence, so the flip is model variance.

## Stage history of findings run before

- app.michaelwuensch.bitbanana_79.apk/encodePbkdf2: apply → build → validated → apply → crashed → validated
- app.michaelwuensch.bitbanana_79.apk/encodePbkdf2: apply → crashed → validated → crashed → build
- com.beemdevelopment.aegis_81.apk/createCipher: adjudication → adjudication → adjudication → adjudication → adjudication
- com.craxiom.networksurvey_114.apk/getOrCreateKey: validated → adjudication → adjudication → adjudication → crashed → validated
- com.gelakinetic.mtgfam_99.apk/fetch: adjudication → adjudication → adjudication → adjudication → adjudication → adjudication
- com.gelakinetic.mtgfam_99.apk/fetch: adjudication → adjudication → validated → crashed → adjudication → validated
- com.ivanovsky.passnotes_11700.apk/createHttpClient: adjudication → build → validated → crashed → validated
- com.leekleak.trafficlight_38.apk/getSecretKey: apply → adjudication → adjudication → adjudication → validated → validated
- com.nononsenseapps.feeder.play_4025.apk/trustAllCerts: validated → validated → validated → crashed → validated
- com.password.monitor_102.apk/appModule$lambda$0$3: not_analyzable → adjudication → validated → not_analyzable → crashed → adjudication
- com.password.monitor_102.apk/invokeSuspend: adjudication → adjudication → adjudication → crashed → adjudication
- com.sapuseven.untis_29198884.apk/getCacheFile: build → validated → validated → generated → crashed → validated
- com.schwegelbin.openbible_46.apk/getChecksum: adjudication → adjudication → adjudication → generated → crashed → adjudication
- com.vrem.wifianalyzer_71.apk/calculateGraphType: adjudication → apply → validated → crashed → adjudication
- com.vrem.wifianalyzer_71.apk/calculateChildType: build → build → generation → apply → crashed → adjudication
- de.lukasneugebauer.nextcloudcookbook_62.apk/configureTrustAllCertificates: apply → generation → apply → apply → crashed → apply
- de.stephanlindauer.criticalmaps_104.apk/SHA1: adjudication → adjudication → adjudication → adjudication → adjudication
- eu.faircode.email_2322.apk/getFingerprint: adjudication → build → build → adjudication → adjudication → adjudication
- github.paroj.dsub2000_217.apk/md5Hex: adjudication → adjudication → adjudication → crashed → adjudication
- github.paroj.dsub2000_217.apk/<init>: generation → apply → validated → apply → crashed → validated
- io.treehouses.remote_6098.apk/encrypt: adjudication → adjudication → adjudication → adjudication → adjudication
- io.treehouses.remote_6098.apk/encrypt: adjudication → adjudication → adjudication → crashed → adjudication
- me.diamondforge.tokn_19.apk/getOrCreateKey: build → adjudication → adjudication → adjudication → validated → validated
- net.gaast.giggity_769.apk/hashCode: adjudication → adjudication → apply → apply → crashed → apply
- org.cry.otp_31.apk/<init>: generation → analysis → build → crashed → build
- org.cry.otp_31.apk/hmac_sha: adjudication → adjudication → build → adjudication → build → generation
- org.cry.otp_31.apk/hmac_sha: adjudication → validated → adjudication → crashed → adjudication
- org.fedorahosted.freeotp_48.apk/decrypt: adjudication → adjudication → adjudication → adjudication → adjudication → adjudication
- org.fedorahosted.freeotp_48.apk/encrypt: adjudication → adjudication → adjudication → adjudication → adjudication
- org.quantumbadger.redreader_117.apk/sha1: adjudication → adjudication → adjudication → adjudication → generation → generation
- org.quantumbadger.redreader_117.apk/parseConfig: adjudication → adjudication → adjudication → adjudication → adjudication → adjudication
- org.quantumbadger.redreader_117.apk/parseConfig: adjudication → adjudication → adjudication → crashed → adjudication
- rocks.poopjournal.metadataremover_20020.apk/<clinit>: adjudication → build → build → crashed → build
- systems.sieber.droid_scep_7.apk/CertReq: adjudication → validated → adjudication → adjudication → generation → validated

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 34 | 0 | 28.2 | 0 | 0 |
| adjudication.correction | 8 | 0 | 4.1 | 0 | 0 |
| code_generation.coordinated_file | 43 | 0 | 18.4 | 0 | 0 |
| code_generation.coordinated_file.shape_retry | 5 | 0 | 2.9 | 0 | 0 |
| evidence_extraction | 38 | 0 | 36.0 | 0 | 0 |
| external_research.research | 68 | 15 | 37.4 | 0 | 0 |
| external_research.synthesis | 68 | 15 | 16.7 | 0 | 0 |
| issue_presentation | 12 | 0 | 1.7 | 0 | 0 |
| patch_planning | 18 | 0 | 10.3 | 0 | 0 |
| patch_planning.correction | 4 | 0 | 2.0 | 0 | 0 |
| pr_generation.maintainer_summary | 15 | 0 | 2.2 | 0 | 0 |
| solutions.base_port | 5 | 0 | 1.6 | 0 | 0 |
| validation_fix.compiler_repair | 2 | 0 | 1.1 | 0 | 0 |

## Verified knowledge recorded for later runs

- com.gelakinetic.mtgfam_99.apk: import org.junit.Test
- com.gelakinetic.mtgfam_99.apk: import static org.junit.Assert.assertEquals
- com.gelakinetic.mtgfam_99.apk: import static org.junit.Assert.fail

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
