# Retrospective: run_20261010_200449

## Funnel

| Stage | Findings |
|---|---|
| analysed | 62 |
| cause_confirmed | 45 |
| generation_supported | 18 |
| plan_valid | 18 |
| generated | 17 |
| build_passed | 5 |
| published | 0 |

## Coverage

Denominator: 79 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 18 | 23% |
| abstentions | 41 | 52% |
| published | 0 | 0% |

Actions taken: `abstain` 41, `classify_no_change` 3, `invalid` 17, `repair_for_review` 18

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **org.openhab.habdroid_589.apk/compute** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/org.openhab.habdroid_589.apk/79_compute_adjudication.json`
    > No source-level cause for the reported AES/ECB/NoPadding constraint violation is established. The only observed implementation is unaligned cached Tink bytecode, and its transformation-selecting facto
  - `adjudication:the actual aes transformation underlying the reported unsafealgorithm constraint is not established. the supplied cached` — open `error_solutions/v2_artifacts/org.openhab.habdroid_589.apk/79_compute_adjudication.json`
    > The source/bytecode necessary to establish the reported constraint violation is absent, so no safe cryptographic or dependency edit can be written.
  - `adjudication:the reported third-party class is not mapped to a dependency artifact and exact version resolved by this project or incl` — open `error_solutions/v2_artifacts/org.openhab.habdroid_589.apk/79_compute_adjudication.json`
    > The target file, resolved artifact version, and direct-versus-transitive dependency path are undetermined; therefore an upgrade target cannot be selected safely.
- **org.openhab.habdroid_589.apk/generateSubKeys** ended at `adjudication`
  - `adjudication:the reported <path> transformation is not established for the cipher consumed by generatesubkeys because the factory imp` — open `error_solutions/v2_artifacts/org.openhab.habdroid_589.apk/80_generateSubKeys_adjudication.json`
    > A source-level dependency fix cannot be selected without the factory transformation or equivalent complete implementation evidence.
  - `adjudication:the cached tink-android:<n>.<n>.<n> class is not tied to the analyzed apk's resolved and packaged artifact <id>` — open `error_solutions/v2_artifacts/org.openhab.habdroid_589.apk/80_generateSubKeys_adjudication.json`
    > There is no established dependency version or dependency path to edit. The declared security-crypto dependency is not evidence that it resolves to this Tink artifact.
  - `adjudication:no authority identifies com.google.crypto.tink:tink-android version <n>.<n>.<n> or any apk-resolved version as defective` — open `error_solutions/v2_artifacts/org.openhab.habdroid_589.apk/80_generateSubKeys_adjudication.json`
    > The required dependency-fault determination is unavailable; the packet establishes a rule constraint but not an upstream Tink defect or a supported fixed version.
- **app.michaelwuensch.bitbanana_79.apk/encodePbkdf2** ended at `apply`
  - `apply:<path>` — open `application_results/execution_report.json`
    > ORIGINAL_CODE_NOT_FOUND:app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordEntryActivity.java
- **app.michaelwuensch.bitbanana_79.apk/encodePbkdf2** ended at `validated`
- **ua.com.radiokot.photoprism_67.apk/digest$okio** ended at `adjudication`
  - `adjudication:the application-selected and packaged okio <path> is unresolved so there is no established dependency declaration or sou` — open `error_solutions/v2_artifacts/ua.com.radiokot.photoprism_67.apk/89_digest_okio_adjudication.json`
    > The only examined implementation is cached com.squareup.okio:okio-jvm:3.6.0 bytecode. The supplied evidence does not establish that it is on the relevant application runtime classpath.
  - `adjudication:no application or vendored source for the reported third-party method is supplied from which a safe edit can be written` — open `error_solutions/v2_artifacts/ua.com.radiokot.photoprism_67.apk/89_digest_okio_adjudication.json`
    > CLM-001 establishes behavior in cached dependency bytecode, not an editable repository source file or a declared resolved dependency target.
- **com.flxrs.dankchat_40038.apk/digest$okio** ended at `adjudication`
  - `adjudication:no authoritative dependency remediation is established: the packet does not identify a supported okio version change or` — open `error_solutions/v2_artifacts/com.flxrs.dankchat_40038.apk/25_digest_okio_adjudication.json`
    > A dependency upgrade is supported only when an authoritative advisory, project release note, or fix commit identifies the affected version and a later non-defective version. The supplied evidence esta
  - `adjudication:the dependency target and editable declaration are unresolved` — open `error_solutions/v2_artifacts/com.flxrs.dankchat_40038.apk/25_digest_okio_adjudication.json`
    > The packet does not establish that the reviewed application resolves, packages, or executes cached com.squareup.okio:okio-jvm:3.9.1, nor where a project-declared version could be edited.
- **ch.rmy.android.http_shortcuts_1104060001.apk/setEnabledProtocols** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/ch.rmy.android.http_shortcuts_1104060001.apk/3_setEnabledProtocols_adjudication.json`
    > No source-level cause exists for the reported constraint violation: the rule observes a same-named setEnabledProtocols call under SPEC javax.net.ssl.SSLEngine, but the reviewed application statement i
  - `adjudication:the rule is an api receiver-type overmatch: its governed type is javax.net.ssl.sslengine while the attributed applicatio` — open `error_solutions/v2_artifacts/ch.rmy.android.http_shortcuts_1104060001.apk/3_setEnabledProtocols_adjudication.json`
    > No source-level cause exists for the reported SSLEngine finding because the matched same-named method belongs to a different API. A patch cannot safely be generated for this finding.
- **com.beemdevelopment.aegis_81.apk/createCipher** ended at `adjudication`
  - `adjudication:no source edit can safely repair this report because the reported c<n> constraint failure matches the rule's documented` — open `error_solutions/v2_artifacts/com.beemdevelopment.aegis_81.apk/101_createCipher_adjudication.json`
    > The packet confirms the constructor call and permitted tag length, but does not establish a source-level violation of the reported constraint. Altering the valid two-argument GCMParameterSpec construc
- **com.craxiom.networksurvey_114.apk/getOrCreateKey** ended at `adjudication`
  - `adjudication:the reported order and the separate factory-type constraint are both documented rule false-positive shapes for androidke` — open `error_solutions/v2_artifacts/com.craxiom.networksurvey_114.apk/17_getOrCreateKey_adjudication.json`
    > Do not generate a code change solely to satisfy the generic KeyStoreSpec automaton or whitelist. The documented rule exception establishes that this source is not a defect to repair.
- **com.tananaev.passportreader_22.apk/zzh** ended at `adjudication`
  - `adjudication:the target method body is absent so no repository source change can be written or checked for preserving the method's di` — open `error_solutions/v2_artifacts/com.tananaev.passportreader_22.apk/48_zzh_adjudication.json`
    > Provide source or decompiled bytecode for com.google.android.gms.measurement.internal.zzgi#zzh, including the digest input and output use.
  - `adjudication:the artifact effective version dependency path and provenance of the reported class are unresolved the apk may be from a` — open `error_solutions/v2_artifacts/com.tananaev.passportreader_22.apk/48_zzh_adjudication.json`
    > Resolve the graph for the analyzed variant and correlate the analyzed APK to the checkout before selecting a direct declaration or parent dependency to update.
  - `adjudication:no authoritative artifact-specific advisory release note or fix commit establishes that the unresolved version is defect` — open `error_solutions/v2_artifacts/com.tananaev.passportreader_22.apk/48_zzh_adjudication.json`
    > A dependency upgrade is unsupported until an authority identifies an affected version range and remediation for the actual owning artifact.
- **com.ds.avare_404.apk/zzQ** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/com.ds.avare_404.apk/21_zzQ_adjudication.json`
    > No source-level cause is established: the reviewed method content is absent, so the reported constraint predicate cannot be tied to a resolved `java.security.MessageDigest.getInstance` invocation or a
  - `adjudication:the reviewed <x> method body or bytecode is absent. the pipeline build unit tests androidtest compilation and source rec` — open `error_solutions/v2_artifacts/com.ds.avare_404.apk/21_zzQ_adjudication.json`
    > Source evidence required to confirm and edit the reported constraint violation is missing.
  - `adjudication:the exact resolved artifact and version supplying the reported class are undetermined and no authoritative artifact-spec` — open `error_solutions/v2_artifacts/com.ds.avare_404.apk/21_zzQ_adjudication.json`
    > The dependency coordinate and version to remediate are unresolved.
- **org.glpi.inventory.agent_39469.apk/hash** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/org.glpi.inventory.agent_39469.apk/76_hash_adjudication.json`
    > No source-level cause is established for the reported constraint: the packet does not identify the application-resolved CommonUtils implementation, confirm that its factory call binds to java.security
  - `adjudication:the reported constraint violation cannot be written from the packet: the actual resolved artifact its messagedigest rece` — open `error_solutions/v2_artifacts/org.glpi.inventory.agent_39469.apk/76_hash_adjudication.json`
    > Without version-matched source or bytecode, there is no established source-level SHA-1 constraint violation to repair.
  - `adjudication:no exact third-party <path> containing the reported commonutils class has been identified for the application` — open `error_solutions/v2_artifacts/org.glpi.inventory.agent_39469.apk/76_hash_adjudication.json`
    > The declared 19.1.0 coordinate and a cached 19.4.2 artifact do not determine which dependency artifact or version a change would target.
  - `adjudication:no authoritative firebase advisory release note or fix commit identifies this behavior as a defect in the resolved versi` — open `error_solutions/v2_artifacts/org.glpi.inventory.agent_39469.apk/76_hash_adjudication.json`
    > A dependency fix requires evidence that this library version is defective and that a later version remedies the reported behavior; no such source is supplied.
- **com.gelakinetic.mtgfam_99.apk/fetch** ended at `adjudication`
  - `adjudication:<path> compatibility contract required for a safe decryption-side change` — open `error_solutions/v2_artifacts/com.gelakinetic.mtgfam_99.apk/90_fetch_adjudication.json`
    > The only established use is decryption. Changing the IV derivation or generating a new IV would require the resulting IV to match the producer's ciphertext format and any stored or remote records. Tha
- **com.gelakinetic.mtgfam_99.apk/fetch** ended at `validated`
- **com.ivanovsky.passnotes_11700.apk/newMessageDigest** ended at `adjudication`
  - `adjudication:no authoritative jgit advisory release note or fix commit identifies a replacement <path> in which this third-party <id>` — open `error_solutions/v2_artifacts/com.ivanovsky.passnotes_11700.apk/28_newMessageDigest_adjudication.json`
    > A direct declaration alone identifies where a version expression is declared, but it does not justify selecting an arbitrary later JGit version as a security repair.
  - `adjudication:the evidence does not establish that the cached jgit artifact containing this method is the version effectively resolved` — open `error_solutions/v2_artifacts/com.ivanovsky.passnotes_11700.apk/28_newMessageDigest_adjudication.json`
    > Without effective-resolution or packaged-artifact evidence, the affected dependency artifact/version cannot be reliably targeted.
- **com.ivanovsky.passnotes_11700.apk/hash** ended at `adjudication`
  - `adjudication:no authoritative upstream advisory changelog or fix commit in the supplied evidence identifies a fixed jgit version for` — open `error_solutions/v2_artifacts/com.ivanovsky.passnotes_11700.apk/29_hash_adjudication.json`
    > The reported implementation is in cached third-party JGit, and a version declaration alone does not identify a later version that repairs the governed constraint.
  - `adjudication:the application artifact provenance and dependency path are unresolved. the packet does not establish that the cached jg` — open `error_solutions/v2_artifacts/com.ivanovsky.passnotes_11700.apk/29_hash_adjudication.json`
    > A dependency change cannot safely be written to a direct coordinate or parent dependency without resolved dependency provenance.
- **com.ivanovsky.passnotes_11700.apk/createHttpClient** ended at `validated`
- **com.leekleak.trafficlight_38.apk/getSecretKey** ended at `adjudication`
  - `adjudication:no_safe_fix` — open `error_solutions/evidence_reviews/com.leekleak.trafficlight_38.apk/30_getSecretKey_evidence.json`
    > The reported order condition is the documented false-positive shape: AndroidKeyStore is read through keyStore.getEntry(alias, null) followed by KeyStore.SecretKeyEntry.secretKey rather than keyStore.g
- **com.nononsenseapps.feeder.play_4025.apk/trustAllCerts** ended at `validated`
- **com.password.monitor_102.apk/invokeSuspend** ended at `adjudication`
  - `adjudication:the source packet does not identify the dependency-injection binding or messagedigest.getinstance call that selects <id>` — open `error_solutions/v2_artifacts/com.password.monitor_102.apk/33_invokeSuspend_adjudication.json`
    > A safe implementation target cannot be selected from the supplied source: HashUtils contains consumption of an injected value rather than the factory literal that the constraint governs.
  - `adjudication:changing the digest changes the prefix sent to apiservice and the suffix used to match its response the endpoint's requi` — open `error_solutions/v2_artifacts/com.password.monitor_102.apk/33_invokeSuspend_adjudication.json`
    > A client-only SHA-256 change can break the external request/response lookup protocol. A reviewer must obtain or approve a coordinated backend/API migration that preserves the lookup and comparison sem
- **com.sapuseven.untis_29198884.apk/getCacheFile** ended at `generated`
  - `apply:not_run` — open `error_solutions/com.sapuseven.untis_29198884.apk/34_getCacheFile_solution.json`
    > a solution was generated but no execution report entry records applying it
- **com.schwegelbin.openbible_46.apk/getChecksum** ended at `generated`
  - `apply:not_run` — open `error_solutions/com.schwegelbin.openbible_46.apk/36_getChecksum_solution.json`
    > a solution was generated but no execution report entry records applying it
- **com.smartpack.packagemanager_79.apk/getCertificateFingerprint** ended at `adjudication`
  - `adjudication:target implementation unavailable` — open `error_solutions/v2_artifacts/com.smartpack.packagemanager_79.apk/40_getCertificateFingerprint_adjudication.json`
    > The packet contains no source path, imports, or body for APKParser.getCertificateFingerprint. A source or dependency-JAR view is required to locate the actual factory call and write a bounded change.
  - `adjudication:owning dependency unresolved` — open `error_solutions/v2_artifacts/com.smartpack.packagemanager_79.apk/40_getCertificateFingerprint_adjudication.json`
    > aXML is directly declared, but its ownership of com.apk.axml.APKParser and the resolved supplying version are not established. The candidate must not be upgraded or otherwise edited as though ownershi
  - `adjudication:no authoritative dependency remediation` — open `error_solutions/v2_artifacts/com.smartpack.packagemanager_79.apk/40_getCertificateFingerprint_adjudication.json`
    > No advisory, project release note, or upstream fix commit establishes that the artifact actually supplying APKParser is defective at its resolved version and fixed by a later version. A dependency upg
- **com.tananaev.passportreader_22.apk/zzG** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/com.tananaev.passportreader_22.apk/42_zzG_adjudication.json`
    > No source-level cause for the reported constraint violation is established. The supplied evidence does not show a call resolved to java.security.MessageDigest.getInstance or an MD5 algorithm argument 
  - `adjudication:the reported method cannot be examined or patched because no target source path or method body is supplied the governed` — open `error_solutions/v2_artifacts/com.tananaev.passportreader_22.apk/42_zzG_adjudication.json`
    > A source-level or decompiled target artifact is required before a code change can be written from evidence.
  - `adjudication:the external class cannot be mapped to a resolved owning artifact and version and the analyzed apk does not match the re` — open `error_solutions/v2_artifacts/com.tananaev.passportreader_22.apk/42_zzG_adjudication.json`
    > Without the owning coordinate, resolved version, and APK/check-out alignment, there is no determined dependency declaration or artifact to change.
- **com.tananaev.passportreader_22.apk/zzj** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/com.tananaev.passportreader_22.apk/43_zzj_adjudication.json`
    > No source-level cause is confirmed: the reported zzj implementation is unavailable, so the evidence does not establish a java.security.MessageDigest.getInstance call or an MD5 argument in that method.
  - `adjudication:the unavailable zzj source or bytecode prevents writing or reviewing a source-level change and prevents determining whet` — open `error_solutions/v2_artifacts/com.tananaev.passportreader_22.apk/43_zzj_adjudication.json`
    > Obtain the third-party artifact source or bytecode for com.google.android.gms.ads.internal.util.client.zzf#zzj before generating an edit.
  - `adjudication:the owning artifact resolved version and direct-versus-transitive dependency path are unresolved so there is no determin` — open `error_solutions/v2_artifacts/com.tananaev.passportreader_22.apk/43_zzj_adjudication.json`
    > Resolve the dependency graph and map the reported class to one owning coordinate and version. Do not infer ownership from the flavor-specific version-catalog alias.
- **com.tananaev.passportreader_22.apk/getPackageCertificateHashBytes** ended at `adjudication`
  - `adjudication:the repository packet contains neither source nor a decompiled implementation for the reported third-party method so no` — open `error_solutions/v2_artifacts/com.tananaev.passportreader_22.apk/44_getPackageCertificateHashBytes_adjudication.json`
    > The reported method's imports, MessageDigest invocation, digest shape, and output handling are unavailable.
  - `adjudication:the external class cannot be mapped to one resolved owning artifact and version in the analyzed build and the repository` — open `error_solutions/v2_artifacts/com.tananaev.passportreader_22.apk/44_getPackageCertificateHashBytes_adjudication.json`
    > Without an owning artifact, selected version, and provenance, there is no identified dependency declaration or upstream version to change.
  - `adjudication:the digest output<x>s internal-recomputed-use authorization conditions fail` — open `error_solutions/v2_artifacts/com.tananaev.passportreader_22.apk/44_getPackageCertificateHashBytes_adjudication.json`
    > Any eventual upstream or dependency change must preserve any established digest-output representation and consumer contract; no such contract can be inferred from the absent method and consumer eviden
- **org.glpi.inventory.agent_39469.apk/zza** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/org.glpi.inventory.agent_39469.apk/73_zza_adjudication.json`
    > No source-level cause is established: the supplied target-method record has no source, so the reported SHA-1 constraint violation cannot be tied to a resolved java.security.MessageDigest.getInstance i
  - `adjudication:the reported method source or decompiled owning artifact is absent so no source-level edit can be written and the allege` — open `error_solutions/v2_artifacts/org.glpi.inventory.agent_39469.apk/73_zza_adjudication.json`
    > Obtain AndroidUtilsLight.zza source or decompiled bytecode sufficient to resolve the MessageDigest receiver, factory argument, and digest computation before proposing any repair.
  - `adjudication:the owning artifact resolved version and supported fixed release are unresolved the only named coordinate is not establi` — open `error_solutions/v2_artifacts/org.glpi.inventory.agent_39469.apk/73_zza_adjudication.json`
    > Resolve dependency metadata and the offline dependency graph to identify the artifact/version that contains AndroidUtilsLight. A version upgrade cannot safely be targeted until this is known.
- **com.tananaev.passportreader_22.apk/run** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/com.tananaev.passportreader_22.apk/46_run_adjudication.json`
    > No source-level cause is confirmed. The finding reports an MD5 constraint failure, but the reported third-party method's source, call binding, algorithm expression, and exact artifact/version are abse
  - `adjudication:the reported method body and imports are absent. no source-level messagedigest factory call receiver binding md<n> argum` — open `error_solutions/v2_artifacts/com.tananaev.passportreader_22.apk/46_run_adjudication.json`
    > The code change itself cannot be written from the packet, and the reported constraint violation cannot be independently confirmed.
  - `adjudication:the external class is not mapped to an exact owning artifact and resolved version and repository-to-apk provenance is co` — open `error_solutions/v2_artifacts/com.tananaev.passportreader_22.apk/46_run_adjudication.json`
    > There is no identified dependency declaration or upstream version to change; the ads alias does not establish that it supplies the analyzed class.
- **com.tananaev.passportreader_22.apk/zze** ended at `adjudication`
  - `adjudication:missing target implementation` — open `error_solutions/v2_artifacts/com.tananaev.passportreader_22.apk/47_zze_adjudication.json`
    > No source or bytecode body is supplied for zze, so an algorithm call, its return-value handling, and any source edit location cannot be written from this packet.
  - `adjudication:owning dependency and editable version unresolved` — open `error_solutions/v2_artifacts/com.tananaev.passportreader_22.apk/47_zze_adjudication.json`
    > The reported class has no established owning artifact, resolved version, or dependency path, and the analyzed APK does not establish provenance to this checkout. Therefore no dependency declaration or
  - `adjudication:no authority-supported dependency remediation` — open `error_solutions/v2_artifacts/com.tananaev.passportreader_22.apk/47_zze_adjudication.json`
    > No advisory, project release note, or fix commit identifies an affected version and a later fixed version for the unresolved owning artifact. A dependency upgrade is therefore unsupported rather than 
- **com.tananaev.passportreader_22.apk/zzO** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/com.tananaev.passportreader_22.apk/49_zzO_adjudication.json`
    > No source-level cause is established for the reported constraint violation: the packet does not establish that zzO invokes java.security.MessageDigest.getInstance, that its argument is MD5, or that th
  - `adjudication:the reported method's source or decompiled bytecode is absent so no governed messagedigest factory call md<n> argument r` — open `error_solutions/v2_artifacts/com.tananaev.passportreader_22.apk/49_zzO_adjudication.json`
    > A code or algorithm change cannot be written safely because the reported target implementation is not in the packet.
  - `adjudication:the artifact and resolved version that supply com.google.android.gms.measurement.internal.zzpp are unresolved while the` — open `error_solutions/v2_artifacts/com.tananaev.passportreader_22.apk/49_zzO_adjudication.json`
    > There is no determined dependency declaration to edit, nor a supported basis to distinguish a direct dependency change from a transitive-parent upgrade.
  - `adjudication:no supplied authoritative dependency advisory project changelog or fix commit establishes that the unresolved supplying` — open `error_solutions/v2_artifacts/com.tananaev.passportreader_22.apk/49_zzO_adjudication.json`
    > A dependency upgrade cannot be supported merely because a detector reported a violation inside an unresolved external library.
- **com.tananaev.passportreader_22.apk/zzb** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/com.tananaev.passportreader_22.apk/94_zzb_adjudication.json`
    > No source-level cause is established: the packet does not show a governed IvParameterSpec constructor in zzb or the provenance of an IV argument. The rule's required randomized[iv] predicate is known,
  - `adjudication:no reviewed source or bytecode establishes that zzb invokes a governed ivparameterspec constructor which overload it inv` — open `error_solutions/v2_artifacts/com.tananaev.passportreader_22.apk/94_zzb_adjudication.json`
    > The source-level predicate cannot be confirmed or repaired because the method body and call binding are absent.
  - `adjudication:the reported class has no established owning maven artifact resolved version or dependency path and the analyzed apk doe` — open `error_solutions/v2_artifacts/com.tananaev.passportreader_22.apk/94_zzb_adjudication.json`
    > There is no determined dependency declaration or artifact version that could safely be changed; an upgrade cannot be proposed from a lexical alias or package name.
  - `adjudication:no authority establishes that any identified dependency version is defective for this finding and that a later version r` — open `error_solutions/v2_artifacts/com.tananaev.passportreader_22.apk/94_zzb_adjudication.json`
    > The supplied rule establishes a requirement, not that this library implementation violates it or that a version upgrade remediates it.
- **com.tananaev.passportreader_22.apk/zzb** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/com.tananaev.passportreader_22.apk/95_zzb_adjudication.json`
    > No source-level cause is established: the supplied target evidence contains no zzb source or imports, so it cannot establish a governed SecretKeySpec construction or the reported key-material provenan
  - `adjudication:no source or decompiled implementation is available for com.google.android.gms.internal.ads.zzbbe#zzb so the governed se` — open `error_solutions/v2_artifacts/com.tananaev.passportreader_22.apk/95_zzb_adjudication.json`
    > A source edit cannot be written from the packet.
  - `adjudication:the resolved artifact and version owning com.google.android.gms.internal.ads.zzbbe are unknown therefore there is no det` — open `error_solutions/v2_artifacts/com.tananaev.passportreader_22.apk/95_zzb_adjudication.json`
    > The packet does not identify a safe dependency-edit target.
  - `adjudication:the repository checkout is not established as the apk revision that produced the report` — open `error_solutions/v2_artifacts/com.tananaev.passportreader_22.apk/95_zzb_adjudication.json`
    > A change to this checkout cannot be attributed to the reported artifact without resolving the revision mismatch.
- **com.vrem.wifianalyzer_71.apk/calculateChildType** ended at `apply`
  - `apply:<path>` — open `application_results/execution_report.json`
    > ORIGINAL_CODE_NOT_FOUND:app/src/test/kotlin/com/vrem/wifianalyzer/wifi/accesspoint/AccessPointsAdapterDataTest.kt
- **com.vrem.wifianalyzer_71.apk/calculateGraphType** ended at `validated`
- **de.lukasneugebauer.nextcloudcookbook_62.apk/configureTrustAllCertificates** ended at `apply`
  - `apply:original_code_absent_from_base_branch` — open `application_results/execution_report.json`
    > ORIGINAL_CODE_ABSENT_FROM_BASE_BRANCH
- **de.stephanlindauer.criticalmaps_104.apk/SHA1** ended at `adjudication`
  - `adjudication:external digest-value compatibility is unresolved: the transmitted chat identifier and changing device token may be vali` — open `error_solutions/v2_artifacts/de.stephanlindauer.criticalmaps_104.apk/55_SHA1_adjudication.json`
    > A SHA-256 replacement changes every transmitted value. The patch cannot establish that external consumers accept the new values or retain interoperability with existing values.
  - `adjudication:the supplied authorization conditions fail because the examined usage is transmitted identifiers rather than an internal` — open `error_solutions/v2_artifacts/de.stephanlindauer.criticalmaps_104.apk/55_SHA1_adjudication.json`
    > A maintainer must authorize and define a coordinated external-contract migration before a client change may alter these values.
- **eu.faircode.email_2322.apk/getFingerprint** ended at `build`
  - `build:production_failure_reproduces_on_base_commit` — open `application_results/build_validation/2aaa72c51c14/production/logs/projects/86784e6652.log`
    > production_failure_reproduces_on_base_commit
- **github.paroj.dsub2000_217.apk/md5Hex** ended at `adjudication`
  - `adjudication:persisted jpeg-name compatibility` — open `error_solutions/v2_artifacts/github.paroj.dsub2000_217.apk/60_md5Hex_adjudication.json`
    > A replacement changes names used for persisted artwork, avatar, and miscellaneous JPEG files. A safe change requires a compatibility decision on preserving legacy discovery, regeneration, or migration
  - `adjudication:rest token representation contract` — open `error_solutions/v2_artifacts/github.paroj.dsub2000_217.apk/60_md5Hex_adjudication.json`
    > The same method produces the value sent as REST query parameter `t`, while the server's accepted or required digest representation is unestablished. A client-only replacement could break that external
- **github.paroj.dsub2000_217.apk/<init>** ended at `apply`
  - `apply:original_code_absent_from_base_branch` — open `application_results/execution_report.json`
    > ORIGINAL_CODE_ABSENT_FROM_BASE_BRANCH
- **io.treehouses.remote_6098.apk/encrypt** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/io.treehouses.remote_6098.apk/107_encrypt_adjudication.json`
    > Unknown: the source confirms the c1 IvParameterSpec(iv) event, but no concrete c1 constraint failure or unsatisfied randomized[iv] predicate is established. The reported UnsatisfiedConstraint cannot b
  - `adjudication:the reported unsatisfiedconstraint cannot be attributed to a concrete violated c<n> requirement: c<n> binds only iv whil` — open `error_solutions/v2_artifacts/io.treehouses.remote_6098.apk/107_encrypt_adjudication.json`
    > The target source and governed constructor call are available, but the source does not establish which required predicate or numeric constraint is violated, if any. Consequently, the required behavior
- **io.treehouses.remote_6098.apk/encrypt** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/io.treehouses.remote_6098.apk/108_encrypt_adjudication.json`
    > No source-level cause for the reported UnsatisfiedConstraint is established. The governed c1 constructor is present with AES and a 16-byte non-String key, but the remaining length and provenance requi
  - `adjudication:the source and authoritative standalone rule do not identify which secretkeyspecspec constraint or required predicate ca` — open `error_solutions/v2_artifacts/io.treehouses.remote_6098.apk/108_encrypt_adjudication.json`
    > A patch cannot be selected until the exact violated rule predicate and its c1 evaluation semantics are established. Build, unit tests, Android-test compilation, and source recheck cannot determine und
- **me.diamondforge.tokn_19.apk/getOrCreateKey** ended at `adjudication`
  - `adjudication:documented_rule_false_positive_no_safe_source_repair` — open `error_solutions/v2_artifacts/me.diamondforge.tokn_19.apk/61_getOrCreateKey_adjudication.json`
    > The reported order diagnostic is the rule's documented false-positive shape for AndroidKeyStore secret-key reads. Replacing getEntry(...)/SecretKeyEntry.getSecretKey() merely to add getKey would chang
- **net.gaast.giggity_769.apk/hashCode** ended at `apply`
  - `apply:original_code_absent_from_base_branch` — open `application_results/execution_report.json`
    > ORIGINAL_CODE_ABSENT_FROM_BASE_BRANCH
- **org.cry.otp_31.apk/<init>** ended at `build`
  - `build:gradle_return_code_<n>` — open `application_results/build_validation/9da181fd6978/patched_tests/logs/projects/4fbbb5f1ab.log`
    > gradle_return_code_1
- **org.cry.otp_31.apk/hmac_sha** ended at `build`
  - `build:original_finding_source_predicate_still_present` — open `application_results/build_validation/4187ba41bc5c/patched_tests/logs/projects/5a5839e2ce.log`
    > original_finding_source_predicate_still_present
- **org.cry.otp_31.apk/hmac_sha** ended at `adjudication`
  - `adjudication:documented_rule_false_positive` — open `error_solutions/v2_artifacts/org.cry.otp_31.apk/67_hmac_sha_adjudication.json`
    > The source matches the rule's documented false-positive shape: a SecretKeySpec construction uses an algorithm label outside the rule's narrow allow-list, but that fact does not establish a security-po
- **org.fedorahosted.freeotp_48.apk/decrypt** ended at `adjudication`
  - `adjudication:no_safe_fix` — open `error_solutions/evidence_reviews/org.fedorahosted.freeotp_48.apk/70_decrypt_evidence.json`
    > The reported constraint failure is the rule's documented known-false-positive shape: the detector reports GCM, a JCA-standard AlgorithmParameters name omitted from the rule's fixed allow-list. Alterin
- **org.fedorahosted.freeotp_48.apk/encrypt** ended at `adjudication`
  - `adjudication:missing active crysl predicate-producer <path> prevents writing a source change known to satisfy the reported provenance` — open `error_solutions/v2_artifacts/org.fedorahosted.freeotp_48.apk/71_encrypt_adjudication.json`
    > The reported static violation is confirmed, but the packet does not establish whether the correct remedy is to model existing AndroidKeyStore/password-derived keys, alter their creation/lifecycle, or 
- **org.fossify.notes_13.apk/getHashedPin** ended at `adjudication`
  - `adjudication:the implementation to modify is third-party cached aar bytecode no editable upstream source or repository copy of pintab` — open `error_solutions/v2_artifacts/org.fossify.notes_13.apk/1_getHashedPin_adjudication.json`
    > A source patch cannot be written from the packet. The automated pipeline builds the patched module but does not obtain or modify third-party source.
  - `adjudication:no authoritative fixed org.fossify:commons version or supported replacement is identified and the packaged artifact vers` — open `error_solutions/v2_artifacts/org.fossify.notes_13.apk/1_getHashedPin_adjudication.json`
    > The direct declaration identifies where a future supported upgrade would be edited, but not a safe target version or confirmation that it changes the analyzed bytecode.
- **org.glpi.inventory.agent_39469.apk/getPackageCertificateHashBytes** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/org.glpi.inventory.agent_39469.apk/72_getPackageCertificateHashBytes_adjudication.json`
    > No source-level cause is confirmed. The packet does not contain the reported third-party method implementation or bytecode, and it does not map the class to a resolved artifact/version; therefore the 
  - `adjudication:the reported method implementation or dependency bytecode is absent so no source-level messagedigest factory call <id> a` — open `error_solutions/v2_artifacts/org.glpi.inventory.agent_39469.apk/72_getPackageCertificateHashBytes_adjudication.json`
    > The reported class is not present in the examined repository source; the code required to confirm and edit the reported constraint violation is unavailable.
  - `adjudication:the owning resolved artifact and version for com.google.android.gms.common.util.androidutilslight are unresolved so ther` — open `error_solutions/v2_artifacts/org.glpi.inventory.agent_39469.apk/72_getPackageCertificateHashBytes_adjudication.json`
    > The packet establishes neither the artifact that ships the class nor its resolved version. The only named Google Services coordinate is not an established owner.
- **org.glpi.inventory.agent_39469.apk/zza** ended at `adjudication`
  - `adjudication:reported method source or exact artifact contents unavailable` — open `error_solutions/v2_artifacts/org.glpi.inventory.agent_39469.apk/74_zza_adjudication.json`
    > No source body or artifact contents establish the governed factory call, algorithm expression, event sequence, or a concrete location where a safe edit can be written.
  - `adjudication:owning dependency artifact and version unresolved` — open `error_solutions/v2_artifacts/org.glpi.inventory.agent_39469.apk/74_zza_adjudication.json`
    > The available declarations do not map com.google.android.gms.measurement.internal.zzop to an exact resolved artifact and version, so neither an upstream target nor a supported dependency update can be
- **org.glpi.inventory.agent_39469.apk/zzu** ended at `adjudication`
  - `adjudication:the external class has no supplied source path source body imports or decompiled artifact implementation. a repository-l` — open `error_solutions/v2_artifacts/org.glpi.inventory.agent_39469.apk/75_zzu_adjudication.json`
    > The reported MD5 constraint violation is attributable to a third-party class, but the code containing the governed acquisition is absent.
  - `adjudication:the artifact and resolved version that supply com.google.android.gms.measurement.internal.zzop are unresolved so neither` — open `error_solutions/v2_artifacts/org.glpi.inventory.agent_39469.apk/75_zzu_adjudication.json`
    > Declared Firebase coordinates are only candidates; they do not establish artifact ownership or dependency reachability for the reported class.
- **org.quantumbadger.redreader_117.apk/sha1** ended at `adjudication`
  - `adjudication:persisted filename compatibility` — open `error_solutions/v2_artifacts/org.quantumbadger.redreader_117.apk/82_sha1_adjudication.json`
    > The digest result names a persisted RawObjectDB file, while the supplied evidence does not establish whether SHA-1-derived names from earlier releases or another producer must remain discoverable. Rep
- **org.quantumbadger.redreader_117.apk/parseConfig** ended at `adjudication`
  - `adjudication:the supplied source does not identify how the configuration ciphertext b<n> was produced or where its corresponding cbc` — open `error_solutions/v2_artifacts/org.quantumbadger.redreader_117.apk/97_parseConfig_adjudication.json`
    > The edit itself cannot safely be written from the packet: CBC decryption must use the ciphertext's associated IV, but neither an IV-bearing record layout nor an IV-producing/configuration-writing path
  - `adjudication:changing the decryption iv or configuration representation may invalidate persisted or externally supplied configuration` — open `error_solutions/v2_artifacts/org.quantumbadger.redreader_117.apk/97_parseConfig_adjudication.json`
    > A safe repair must preserve readability of configurations encoded under the current producer contract, or deliberately provide an authorized migration/legacy-read path.
- **org.quantumbadger.redreader_117.apk/parseConfig** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/org.quantumbadger.redreader_117.apk/98_parseConfig_adjudication.json`
    > No source-level violation of the reported provenance requirement is confirmed. The source confirms the governed two-argument AES SecretKeySpec construction, but the rule source does not define the req
  - `adjudication:the required provenance condition cannot be classified as satisfied or violated: the rule does not define preparedkeymat` — open `error_solutions/v2_artifacts/org.quantumbadger.redreader_117.apk/98_parseConfig_adjudication.json`
    > No behavior-preserving edit can be selected from the supplied source and rule evidence. A build, unit tests, androidTest compilation, and source-level predicate recheck cannot supply the missing detec
- **org.totschnig.myexpenses_858.apk/<init>** ended at `generation`
  - `generation:semantic:symbol_not_declared_in_repository` — open `error_solutions/coordinated_drafts/org.totschnig.myexpenses_858.apk/83__init_/semantic_validation.json`
    > Base64 declares no static encodeToString(...)
  - `generation:semantic:checked_exception_not_propagated` — open `error_solutions/coordinated_drafts/org.totschnig.myexpenses_858.apk/83__init_/semantic_validation.json`
    > GeneralSecurityException; ValidationException
- **org.totschnig.myexpenses_858.apk/<init>** ended at `adjudication`
  - `adjudication:documented_rule_false_positive_shape` — open `error_solutions/v2_artifacts/org.totschnig.myexpenses_858.apk/84__init__adjudication.json`
    > The source uses an Android-supported provider spelling that is absent from the rule's finite allowlist, matching the rule's documented provider-alias/non-standard-spelling false-positive shape. Replac
- **org.totschnig.myexpenses_858.apk/<init>** ended at `build`
  - `build:timeout_after_<n>s` — open `application_results/build_validation/a287d34ba349/production/logs/projects/d991dd2fc2.log`
    > timeout_after_1800s
- **rocks.poopjournal.metadataremover_20020.apk/<clinit>** ended at `build`
  - `build:production_failure_reproduces_on_base_commit` — open `application_results/build_validation/40d39da41dec/production/logs/projects/be04b4d231-2.log`
    > production_failure_reproduces_on_base_commit
- **rocks.poopjournal.metadataremover_20020.apk/calculateStringHash** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/rocks.poopjournal.metadataremover_20020.apk/86_calculateStringHash_adjudication.json`
    > No source-level cause is confirmed: the packet does not supply calculateStringHash or establish a java.security.MessageDigest.getInstance call with SHA-1 in the reported artifact.
  - `adjudication:missing_target_implementation` — open `error_solutions/v2_artifacts/rocks.poopjournal.metadataremover_20020.apk/86_calculateStringHash_adjudication.json`
    > No source path, imports, or calculateStringHash method body is available. A source or dependency edit cannot be written from this packet.
  - `adjudication:reported_artifact_and_checkout_unresolved` — open `error_solutions/v2_artifacts/rocks.poopjournal.metadataremover_20020.apk/86_calculateStringHash_adjudication.json`
    > The declared Sentry dependency is only a candidate owner of the reported class, and the supplied checkout does not align with the analyzed APK version. The file, artifact, and version to change are un
  - `adjudication:reported_constraint_not_source_established` — open `error_solutions/v2_artifacts/rocks.poopjournal.metadataremover_20020.apk/86_calculateStringHash_adjudication.json`
    > Although the rendered message names SHA-1, the packet lacks the governed factory call and its argument. The source-level constraint violation cannot be corroborated for this reported method.
  - `adjudication:conditional_policy_conditions_not_shown` — open `error_solutions/v2_artifacts/rocks.poopjournal.metadataremover_20020.apk/86_calculateStringHash_adjudication.json`
    > A case policy is present, but its authorization conditions have not been shown: the usage is not classified as an internal recomputed discriminator, the expected-value source is not established as int
- **systems.sieber.droid_scep_7.apk/createRawSig** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/systems.sieber.droid_scep_7.apk/87_createRawSig_adjudication.json`
    > No source-level cause for the reported algorithm constraint is established. The cached third-party createRawSig bytecode initializes a helper-returned Signature, but the algorithm acquisition is in un
  - `adjudication:the reported unsafealgorithm constraint cannot be corroborated from the reviewed target: createrawsig receives a signatu` — open `error_solutions/v2_artifacts/systems.sieber.droid_scep_7.apk/87_createRawSig_adjudication.json`
    > The requested dependency change cannot be justified from a confirmed constraint violation; the helper implementation or an authoritative trace binding NONEwithRSA is absent.
  - `adjudication:the <path> that actually supplies the reported class in the application is unresolved` — open `error_solutions/v2_artifacts/systems.sieber.droid_scep_7.apk/87_createRawSig_adjudication.json`
    > The cached bcpkix-jdk18on:1.79 class is not evidence that 1.79 is selected or packaged by the application, so there is no determined dependency version to edit.
  - `adjudication:no supplied upstream authority establishes a defect in the selected bouncy castle version and a later fixed version` — open `error_solutions/v2_artifacts/systems.sieber.droid_scep_7.apk/87_createRawSig_adjudication.json`
    > A dependency upgrade is not a safe remediation merely because a rule reports code inside a third-party library; an advisory, Bouncy Castle changelog, or fix commit is required to support it.
- **systems.sieber.droid_scep_7.apk/CertReq** ended at `adjudication`
  - `adjudication:documented_detector_false_positive_shape` — open `error_solutions/v2_artifacts/systems.sieber.droid_scep_7.apk/88_CertReq_adjudication.json`
    > The source matches the rule's documented shape in which key-size facts are dynamically supplied through callers/wrappers and static correlation is incomplete. The source establishes RSA Get–Init–Gen u
- **org.glpi.inventory.agent_39469.apk/encrypt** ended at `not_analyzable`
  - `not_analyzable:extraction produced no source for the reported target extraction_status=external_dependency_candidate dependency_context` — open `error_solutions/solutions_tracking.json`
    > extraction produced no source for the reported target (extraction_status=external_dependency_candidate, dependency_context.status=ambiguous): the reported class was not found in the analysed checkout 
- **com.hegocre.nextcloudpasswords_38.apk/compute** ended at `not_analyzable`
  - `not_analyzable:extraction produced no source for the reported target extraction_status=external_dependency_candidate dependency_context` — open `error_solutions/solutions_tracking.json`
    > extraction produced no source for the reported target (extraction_status=external_dependency_candidate, dependency_context.status=ambiguous): the reported class was not found in the analysed checkout 
- **com.hegocre.nextcloudpasswords_38.apk/generateSubKeys** ended at `not_analyzable`
  - `not_analyzable:extraction produced no source for the reported target extraction_status=external_dependency_candidate dependency_context` — open `error_solutions/solutions_tracking.json`
    > extraction produced no source for the reported target (extraction_status=external_dependency_candidate, dependency_context.status=ambiguous): the reported class was not found in the analysed checkout 
- **com.sakethh.linkora_50.apk/gcmDecryptCipher** ended at `not_analyzable`
  - `not_analyzable:extraction produced no source for the reported target extraction_status=external_dependency_candidate dependency_context` — open `error_solutions/solutions_tracking.json`
    > extraction produced no source for the reported target (extraction_status=external_dependency_candidate, dependency_context.status=ambiguous): the reported class was not found in the analysed checkout 
- **com.sakethh.linkora_50.apk/gcmEncryptCipher** ended at `not_analyzable`
  - `not_analyzable:extraction produced no source for the reported target extraction_status=external_dependency_candidate dependency_context` — open `error_solutions/solutions_tracking.json`
    > extraction produced no source for the reported target (extraction_status=external_dependency_candidate, dependency_context.status=ambiguous): the reported class was not found in the analysed checkout 
- **com.etesync.syncadapter_20700.apk/saveKeyStore** ended at `not_analyzable`
  - `not_analyzable:extraction produced no source for the reported target extraction_status=external_dependency_candidate dependency_context` — open `error_solutions/solutions_tracking.json`
    > extraction produced no source for the reported target (extraction_status=external_dependency_candidate, dependency_context.status=ambiguous): the reported class was not found in the analysed checkout 
- **org.fossify.notes_13.apk/patternToSha1** ended at `not_analyzable`
  - `not_analyzable:extraction produced no source for the reported target extraction_status=external_dependency_candidate dependency_context` — open `error_solutions/solutions_tracking.json`
    > extraction produced no source for the reported target (extraction_status=external_dependency_candidate, dependency_context.status=ambiguous): the reported class was not found in the analysed checkout 
- **com.absinthe.libchecker_2671.apk/digest** ended at `not_analyzable`
  - `not_analyzable:extraction produced no source for the reported target extraction_status=external_dependency_candidate dependency_context` — open `error_solutions/solutions_tracking.json`
    > extraction produced no source for the reported target (extraction_status=external_dependency_candidate, dependency_context.status=ambiguous): the reported class was not found in the analysed checkout 
- **com.password.monitor_102.apk/appModule$lambda$0$3** ended at `not_analyzable`
  - `not_analyzable:the reported class is in the checkout at <path> but declares no method named appmodule$lambda$<n>$<n> extraction_status=` — open `error_solutions/solutions_tracking.json`
    > the reported class is in the checkout at app/src/main/java/com/password/monitor/koin_di/AppModule.kt but declares no method named appModule$lambda$0$3 (extraction_status=method_not_found), and the mes
- **me.testcase.ognarviewer_25.apk/digest$jvm** ended at `not_analyzable`
  - `not_analyzable:extraction produced no source for the reported target extraction_status=external_dependency_candidate dependency_context` — open `error_solutions/solutions_tracking.json`
    > extraction produced no source for the reported target (extraction_status=external_dependency_candidate, dependency_context.status=ambiguous): the reported class was not found in the analysed checkout 
- **com.serwylo.retrowars_70.apk/Digest** ended at `not_analyzable`
  - `not_analyzable:extraction produced no source for the reported target extraction_status=external_dependency_candidate dependency_context` — open `error_solutions/solutions_tracking.json`
    > extraction produced no source for the reported target (extraction_status=external_dependency_candidate, dependency_context.status=ambiguous): the reported class was not found in the analysed checkout 
- **com.serwylo.retrowars_70.apk/build-impl** ended at `not_analyzable`
  - `not_analyzable:extraction produced no source for the reported target extraction_status=external_dependency_candidate dependency_context` — open `error_solutions/solutions_tracking.json`
    > extraction produced no source for the reported target (extraction_status=external_dependency_candidate, dependency_context.status=ambiguous): the reported class was not found in the analysed checkout 
- **com.serwylo.retrowars_70.apk/plusAssign-impl** ended at `not_analyzable`
  - `not_analyzable:extraction produced no source for the reported target extraction_status=external_dependency_candidate dependency_context` — open `error_solutions/solutions_tracking.json`
    > extraction produced no source for the reported target (extraction_status=external_dependency_candidate, dependency_context.status=ambiguous): the reported class was not found in the analysed checkout 
- **com.etesync.syncadapter_20700.apk/<clinit>** ended at `not_analyzable`
  - `not_analyzable:extraction produced no source for the reported target extraction_status=external_dependency_candidate dependency_context` — open `error_solutions/solutions_tracking.json`
    > extraction produced no source for the reported target (extraction_status=external_dependency_candidate, dependency_context.status=ambiguous): the reported class was not found in the analysed checkout 
- **com.sakethh.linkora_50.apk/clientKey** ended at `not_analyzable`
  - `not_analyzable:extraction produced no source for the reported target extraction_status=external_dependency_candidate dependency_context` — open `error_solutions/solutions_tracking.json`
    > extraction produced no source for the reported target (extraction_status=external_dependency_candidate, dependency_context.status=ambiguous): the reported class was not found in the analysed checkout 
- **com.sakethh.linkora_50.apk/masterSecret** ended at `not_analyzable`
  - `not_analyzable:extraction produced no source for the reported target extraction_status=external_dependency_candidate dependency_context` — open `error_solutions/solutions_tracking.json`
    > extraction produced no source for the reported target (extraction_status=external_dependency_candidate, dependency_context.status=ambiguous): the reported class was not found in the analysed checkout 
- **com.sakethh.linkora_50.apk/serverKey** ended at `not_analyzable`
  - `not_analyzable:extraction produced no source for the reported target extraction_status=external_dependency_candidate dependency_context` — open `error_solutions/solutions_tracking.json`
    > extraction produced no source for the reported target (extraction_status=external_dependency_candidate, dependency_context.status=ambiguous): the reported class was not found in the analysed checkout 

## New failure signatures

- `adjudication:<path> compatibility contract required for a safe decryption-side change` — 1 run(s)
- `adjudication:changing the decryption iv or configuration representation may invalidate persisted or externally supplied configuration` — 1 run(s)
- `adjudication:changing the digest changes the prefix sent to apiservice and the suffix used to match its response the endpoint's requi` — 1 run(s)
- `adjudication:conditional_policy_conditions_not_shown` — 1 run(s)
- `adjudication:documented_detector_false_positive_shape` — 1 run(s)
- `adjudication:documented_rule_false_positive` — 1 run(s)
- `adjudication:documented_rule_false_positive_no_safe_source_repair` — 1 run(s)
- `adjudication:documented_rule_false_positive_shape` — 1 run(s)
- `adjudication:external digest-value compatibility is unresolved: the transmitted chat identifier and changing device token may be vali` — 1 run(s)
- `adjudication:missing active crysl predicate-producer <path> prevents writing a source change known to satisfy the reported provenance` — 1 run(s)
- `adjudication:no application or vendored source for the reported third-party method is supplied from which a safe edit can be written` — 1 run(s)
- `adjudication:no authoritative artifact-specific advisory release note or fix commit establishes that the unresolved version is defect` — 1 run(s)
- `adjudication:no authoritative dependency remediation` — 1 run(s)
- `adjudication:no authoritative dependency remediation is established: the packet does not identify a supported okio version change or` — 1 run(s)
- `adjudication:no authoritative firebase advisory release note or fix commit identifies this behavior as a defect in the resolved versi` — 1 run(s)
- `adjudication:no authoritative fixed org.fossify:commons version or supported replacement is identified and the packaged artifact vers` — 1 run(s)
- `adjudication:no authoritative jgit advisory release note or fix commit identifies a replacement <path> in which this third-party <id>` — 1 run(s)
- `adjudication:no authoritative upstream advisory changelog or fix commit in the supplied evidence identifies a fixed jgit version for` — 1 run(s)
- `adjudication:no authority establishes that any identified dependency version is defective for this finding and that a later version r` — 1 run(s)
- `adjudication:no authority identifies com.google.crypto.tink:tink-android version <n>.<n>.<n> or any apk-resolved version as defective` — 1 run(s)
- `adjudication:no authority-supported dependency remediation` — 1 run(s)
- `adjudication:no exact third-party <path> containing the reported commonutils class has been identified for the application` — 1 run(s)
- `adjudication:no reviewed source or bytecode establishes that zzb invokes a governed ivparameterspec constructor which overload it inv` — 1 run(s)
- `adjudication:no source edit can safely repair this report because the reported c<n> constraint failure matches the rule's documented` — 1 run(s)
- `adjudication:no source or decompiled implementation is available for com.google.android.gms.internal.ads.zzbbe#zzb so the governed se` — 1 run(s)
- `adjudication:no supplied authoritative dependency advisory project changelog or fix commit establishes that the unresolved supplying` — 1 run(s)
- `adjudication:no supplied upstream authority establishes a defect in the selected bouncy castle version and a later fixed version` — 1 run(s)
- `adjudication:owning dependency and editable version unresolved` — 1 run(s)
- `adjudication:owning dependency artifact and version unresolved` — 1 run(s)
- `adjudication:owning dependency unresolved` — 1 run(s)
- `adjudication:persisted filename compatibility` — 1 run(s)
- `adjudication:persisted jpeg-name compatibility` — 1 run(s)
- `adjudication:reported method source or exact artifact contents unavailable` — 1 run(s)
- `adjudication:reported_artifact_and_checkout_unresolved` — 1 run(s)
- `adjudication:reported_constraint_not_source_established` — 1 run(s)
- `adjudication:rest token representation contract` — 1 run(s)
- `adjudication:the <path> that actually supplies the reported class in the application is unresolved` — 1 run(s)
- `adjudication:the actual aes transformation underlying the reported unsafealgorithm constraint is not established. the supplied cached` — 1 run(s)
- `adjudication:the application artifact provenance and dependency path are unresolved. the packet does not establish that the cached jg` — 1 run(s)
- `adjudication:the application-selected and packaged okio <path> is unresolved so there is no established dependency declaration or sou` — 1 run(s)
- `adjudication:the artifact and resolved version that supply com.google.android.gms.measurement.internal.zzop are unresolved so neither` — 1 run(s)
- `adjudication:the artifact and resolved version that supply com.google.android.gms.measurement.internal.zzpp are unresolved while the` — 1 run(s)
- `adjudication:the artifact effective version dependency path and provenance of the reported class are unresolved the apk may be from a` — 1 run(s)
- `adjudication:the cached tink-android:<n>.<n>.<n> class is not tied to the analyzed apk's resolved and packaged artifact <id>` — 1 run(s)
- `adjudication:the dependency target and editable declaration are unresolved` — 1 run(s)
- `adjudication:the digest output<x>s internal-recomputed-use authorization conditions fail` — 1 run(s)
- `adjudication:the evidence does not establish that the cached jgit artifact containing this method is the version effectively resolved` — 1 run(s)
- `adjudication:the exact resolved artifact and version supplying the reported class are undetermined and no authoritative artifact-spec` — 1 run(s)
- `adjudication:the external class cannot be mapped to a resolved owning artifact and version and the analyzed apk does not match the re` — 1 run(s)
- `adjudication:the external class cannot be mapped to one resolved owning artifact and version in the analyzed build and the repository` — 1 run(s)
- `adjudication:the external class has no supplied source path source body imports or decompiled artifact implementation. a repository-l` — 1 run(s)
- `adjudication:the external class is not mapped to an exact owning artifact and resolved version and repository-to-apk provenance is co` — 1 run(s)
- `adjudication:the implementation to modify is third-party cached aar bytecode no editable upstream source or repository copy of pintab` — 1 run(s)
- `adjudication:the owning artifact resolved version and direct-versus-transitive dependency path are unresolved so there is no determin` — 1 run(s)
- `adjudication:the owning artifact resolved version and supported fixed release are unresolved the only named coordinate is not establi` — 1 run(s)
- `adjudication:the owning resolved artifact and version for com.google.android.gms.common.util.androidutilslight are unresolved so ther` — 1 run(s)
- `adjudication:the reported <path> transformation is not established for the cipher consumed by generatesubkeys because the factory imp` — 1 run(s)
- `adjudication:the reported class has no established owning maven artifact resolved version or dependency path and the analyzed apk doe` — 1 run(s)
- `adjudication:the reported constraint violation cannot be written from the packet: the actual resolved artifact its messagedigest rece` — 1 run(s)
- `adjudication:the reported method body and imports are absent. no source-level messagedigest factory call receiver binding md<n> argum` — 1 run(s)
- `adjudication:the reported method cannot be examined or patched because no target source path or method body is supplied the governed` — 1 run(s)
- `adjudication:the reported method implementation or dependency bytecode is absent so no source-level messagedigest factory call <id> a` — 1 run(s)
- `adjudication:the reported method source or decompiled owning artifact is absent so no source-level edit can be written and the allege` — 1 run(s)
- `adjudication:the reported method's source or decompiled bytecode is absent so no governed messagedigest factory call md<n> argument r` — 1 run(s)
- `adjudication:the reported order and the separate factory-type constraint are both documented rule false-positive shapes for androidke` — 1 run(s)
- `adjudication:the reported third-party class is not mapped to a dependency artifact and exact version resolved by this project or incl` — 1 run(s)
- `adjudication:the reported unsafealgorithm constraint cannot be corroborated from the reviewed target: createrawsig receives a signatu` — 1 run(s)
- `adjudication:the reported unsatisfiedconstraint cannot be attributed to a concrete violated c<n> requirement: c<n> binds only iv whil` — 1 run(s)
- `adjudication:the repository checkout is not established as the apk revision that produced the report` — 1 run(s)
- `adjudication:the repository packet contains neither source nor a decompiled implementation for the reported third-party method so no` — 1 run(s)
- `adjudication:the required provenance condition cannot be classified as satisfied or violated: the rule does not define preparedkeymat` — 1 run(s)
- `adjudication:the resolved artifact and version owning com.google.android.gms.internal.ads.zzbbe are unknown therefore there is no det` — 1 run(s)
- `adjudication:the reviewed <x> method body or bytecode is absent. the pipeline build unit tests androidtest compilation and source rec` — 1 run(s)
- `adjudication:the rule is an api receiver-type overmatch: its governed type is javax.net.ssl.sslengine while the attributed applicatio` — 1 run(s)
- `adjudication:the source and authoritative standalone rule do not identify which secretkeyspecspec constraint or required predicate ca` — 1 run(s)
- `adjudication:the source packet does not identify the dependency-injection binding or messagedigest.getinstance call that selects <id>` — 1 run(s)
- `adjudication:the supplied authorization conditions fail because the examined usage is transmitted identifiers rather than an internal` — 1 run(s)
- `adjudication:the supplied source does not identify how the configuration ciphertext b<n> was produced or where its corresponding cbc` — 1 run(s)
- `adjudication:the target method body is absent so no repository source change can be written or checked for preserving the method's di` — 1 run(s)
- `adjudication:the unavailable zzj source or bytecode prevents writing or reviewing a source-level change and prevents determining whet` — 1 run(s)
- `apply:not_run` — 1 run(s)
- `build:original_finding_source_predicate_still_present` — 1 run(s)

## Recurring across runs

- `adjudication:cause_unknown` — 20 run(s)
- `build:production_failure_reproduces_on_base_commit` — 7 run(s)
- `adjudication:no_safe_fix` — 6 run(s)
- `not_analyzable:extraction produced no source for the reported target extraction_status=external_dependency_candidate dependency_context` — 5 run(s)
- `build:gradle_return_code_<n>` — 4 run(s)
- `apply:original_code_absent_from_base_branch` — 4 run(s)
- `generation:semantic:symbol_not_declared_in_repository` — 3 run(s)
- `not_analyzable:the reported class is in the checkout at <path> but declares no method named appmodule$lambda$<n>$<n> extraction_status=` — 3 run(s)
- `apply:<path>` — 3 run(s)
- `adjudication:target implementation unavailable` — 3 run(s)
- `adjudication:missing target implementation` — 3 run(s)
- `generation:semantic:checked_exception_not_propagated` — 3 run(s)
- `build:timeout_after_<n>s` — 3 run(s)
- `adjudication:missing_target_implementation` — 2 run(s)

## Reappeared after being absent

- `adjudication:cause_unknown` — 20 run(s)
- `adjudication:missing target implementation` — 3 run(s)
- `adjudication:missing_target_implementation` — 2 run(s)
- `adjudication:no_safe_fix` — 6 run(s)
- `adjudication:target implementation unavailable` — 3 run(s)
- `apply:<path>` — 3 run(s)
- `apply:original_code_absent_from_base_branch` — 4 run(s)
- `build:gradle_return_code_<n>` — 4 run(s)
- `build:production_failure_reproduces_on_base_commit` — 7 run(s)
- `build:timeout_after_<n>s` — 3 run(s)
- `generation:semantic:checked_exception_not_propagated` — 3 run(s)
- `generation:semantic:symbol_not_declared_in_repository` — 3 run(s)
- `not_analyzable:extraction produced no source for the reported target extraction_status=external_dependency_candidate dependency_context` — 5 run(s)
- `not_analyzable:the reported class is in the checkout at <path> but declares no method named appmodule$lambda$<n>$<n> extraction_status=` — 3 run(s)

## No longer seen when the same finding ran again

- org.openhab.habdroid_589.apk/compute: `adjudication:the <path> required to confirm or repair the reported transformation constraint is absent: prfaescmac.instance is unavai` (last in run_20261011_134205; now ends at `adjudication`)
- org.openhab.habdroid_589.apk/compute: `adjudication:the actual packaged dependency target is unresolved` (last in run_20261011_134205; now ends at `adjudication`)
- org.openhab.habdroid_589.apk/compute: `adjudication:the detector's exact <path> constraint attribution is not independently confirmed` (last in run_20261011_134205; now ends at `adjudication`)
- org.openhab.habdroid_589.apk/generateSubKeys: `adjudication:cause_unknown` (last in run_20261011_134205; now ends at `adjudication`)
- org.openhab.habdroid_589.apk/generateSubKeys: `adjudication:identify an authoritative tink advisory release note or fix commit naming an affected version and fixed version before p` (last in run_20261011_134205; now ends at `adjudication`)
- org.openhab.habdroid_589.apk/generateSubKeys: `adjudication:obtain source or bytecode for com.google.crypto.tink.subtle.prfaescmac.instance so the actual cipher.getinstance call an` (last in run_20261011_134205; now ends at `adjudication`)
- org.openhab.habdroid_589.apk/generateSubKeys: `adjudication:resolve the artifact and exact version that packages prfaescmac in the analyzed application before considering a depende` (last in run_20261011_134205; now ends at `adjudication`)
- app.michaelwuensch.bitbanana_79.apk/encodePbkdf2: `crashed:connectionerror: httpsconnectionpool host=<x> port=<n> : max retries exceeded with url: <path> caused by nameresolutione` (last in run_20261009_012517; now ends at `validated`)
- ua.com.radiokot.photoprism_67.apk/digest$okio: `adjudication:no authoritative advisory okio changelog or okio fix commit establishes that the relevant released library version is de` (last in run_20261011_134205; now ends at `adjudication`)
- ua.com.radiokot.photoprism_67.apk/digest$okio: `adjudication:the checkout does not identify the packaged owner resolved version or a project <path> declaration that can safely be ed` (last in run_20261011_134205; now ends at `adjudication`)
- com.flxrs.dankchat_40038.apk/digest$okio: `adjudication:no authoritative upstream <path> source identifies a dependency upgrade that repairs this okio behavior. a version chang` (last in run_20261009_012517; now ends at `adjudication`)
- com.flxrs.dankchat_40038.apk/digest$okio: `adjudication:the exact artifact variant and version packaged by the application are unresolved cached okio-jvm:<n>.<n>.<n> is only a` (last in run_20261009_012517; now ends at `adjudication`)
- ch.rmy.android.http_shortcuts_1104060001.apk/setEnabledProtocols: `apply:original_code_absent_from_base_branch` (last in run_20261009_012517; now ends at `adjudication`)
- com.beemdevelopment.aegis_81.apk/createCipher: `adjudication:no source-level defect can safely be edited for this finding: the reported construction matches the rule's documented fa` (last in run_20261009_012517; now ends at `adjudication`)
- com.craxiom.networksurvey_114.apk/getOrCreateKey: `adjudication:verified_rule_false_positive` (last in run_20261009_012517; now ends at `adjudication`)
- com.tananaev.passportreader_22.apk/zzh: `adjudication:no authoritative artifact advisory release note or fix commit establishes that the unresolved supplying version is defec` (last in run_20261009_012517; now ends at `adjudication`)
- com.tananaev.passportreader_22.apk/zzh: `adjudication:the exact artifact resolved version and dependency path supplying com.google.android.gms.measurement.internal.zzgi are u` (last in run_20261009_012517; now ends at `adjudication`)
- com.tananaev.passportreader_22.apk/zzh: `adjudication:the reported dependency code cannot be inspected or edited because the zzh target-method evidence contains no source con` (last in run_20261009_012517; now ends at `adjudication`)
- com.ds.avare_404.apk/zzQ: `adjudication:the dependency artifact and resolved version that own com.google.android.gms.measurement.internal.zzpp are not establish` (last in run_20261009_012517; now ends at `adjudication`)
- com.ds.avare_404.apk/zzQ: `adjudication:the reported third-party method has no supplied source or bytecode so no source-level messagedigest invocation algorithm` (last in run_20261009_012517; now ends at `adjudication`)
- org.glpi.inventory.agent_39469.apk/hash: `adjudication:no authoritative advisory release note or fix commit in the packet establishes that a firebase crashlytics version is de` (last in run_20261009_012517; now ends at `adjudication`)
- org.glpi.inventory.agent_39469.apk/hash: `adjudication:no exact target source or version-exact bytecode establishes the actual messagedigest factory call or the <id> algorithm` (last in run_20261009_012517; now ends at `adjudication`)
- org.glpi.inventory.agent_39469.apk/hash: `adjudication:the actual artifact that supplies the reported commonutils class is unresolved: the project declares <n>.<n>.<n> while a` (last in run_20261009_012517; now ends at `adjudication`)
- com.gelakinetic.mtgfam_99.apk/fetch: `adjudication:cause_unknown` (last in run_20261009_012517; now ends at `adjudication`)
- com.gelakinetic.mtgfam_99.apk/fetch: `adjudication:the reported required-predicate failure is not source-established. the repository evidence establishes the governed cons` (last in run_20261009_012517; now ends at `adjudication`)
- com.gelakinetic.mtgfam_99.apk/fetch: `adjudication:cause_unknown` (last in run_20261009_012517; now ends at `validated`)
- com.gelakinetic.mtgfam_99.apk/fetch: `adjudication:the reported required-predicate failure cannot be confirmed from the supplied rule and source: the rule leaves <path> un` (last in run_20261009_012517; now ends at `validated`)
- com.ivanovsky.passnotes_11700.apk/newMessageDigest: `adjudication:digest consumer and cross-release compatibility contract is unresolved` (last in run_20261009_012517; now ends at `adjudication`)
- com.ivanovsky.passnotes_11700.apk/newMessageDigest: `adjudication:no supported dependency version or replacement has been identified by an authoritative jgit advisory changelog or upstre` (last in run_20261009_012517; now ends at `adjudication`)
- com.ivanovsky.passnotes_11700.apk/newMessageDigest: `adjudication:the implementation containing the literal is third-party cached bytecode not repository source` (last in run_20261009_012517; now ends at `adjudication`)
- com.ivanovsky.passnotes_11700.apk/hash: `adjudication:supported_dependency_remediation_target_absent` (last in run_20261009_012517; now ends at `adjudication`)
- com.ivanovsky.passnotes_11700.apk/hash: `adjudication:third_party_source_and_factory_implementation_unavailable` (last in run_20261009_012517; now ends at `adjudication`)
- com.ivanovsky.passnotes_11700.apk/createHttpClient: `build:production_failure_reproduces_on_base_commit` (last in run_20261009_012517; now ends at `validated`)
- com.leekleak.trafficlight_38.apk/getSecretKey: `adjudication:cause_unknown` (last in run_20261009_012517; now ends at `adjudication`)
- com.password.monitor_102.apk/invokeSuspend: `adjudication:missing_dependency_injection_construction_source` (last in run_20261009_012517; now ends at `adjudication`)
- com.schwegelbin.openbible_46.apk/getChecksum: `adjudication:external expected-digest compatibility contract` (last in run_realocados_20261011_192407; now ends at `generated`)
- com.smartpack.packagemanager_79.apk/getCertificateFingerprint: `adjudication:cause_unknown` (last in run_20261009_012517; now ends at `adjudication`)
- com.smartpack.packagemanager_79.apk/getCertificateFingerprint: `adjudication:the owning dependency artifact and resolved version for com.apk.axml.apkparser are not established axml is only a packag` (last in run_20261009_012517; now ends at `adjudication`)
- com.smartpack.packagemanager_79.apk/getCertificateFingerprint: `adjudication:the reported method body is unavailable so no source-based edit can be written or checked against the governed messagedi` (last in run_20261009_012517; now ends at `adjudication`)
- com.tananaev.passportreader_22.apk/zzG: `adjudication:no authoritative advisory release note or upstream fix commit establishes that the unresolved dependency version is defe` (last in run_20261009_012517; now ends at `adjudication`)
- com.tananaev.passportreader_22.apk/zzG: `adjudication:the external reported class is not mapped to an owning resolved artifact version or <path> dependency path. consequently` (last in run_20261009_012517; now ends at `adjudication`)
- com.tananaev.passportreader_22.apk/zzj: `adjudication:the owning dependency artifact effective resolved version and an authority-supported fixed version are unresolved theref` (last in run_20261009_012517; now ends at `adjudication`)
- com.tananaev.passportreader_22.apk/zzj: `adjudication:the reported third-party method body imports receiver binding and digest-derived-value flow are absent so no source chan` (last in run_20261009_012517; now ends at `adjudication`)
- com.tananaev.passportreader_22.apk/getPackageCertificateHashBytes: `adjudication:no authoritative dependency remediation identifies an affected version of the owning library and a later fixed version` (last in run_20261009_012517; now ends at `adjudication`)
- com.tananaev.passportreader_22.apk/getPackageCertificateHashBytes: `adjudication:no editable target source or decompiled dependency artifact for the reported method is present so no safe source or depe` (last in run_20261009_012517; now ends at `adjudication`)
- com.tananaev.passportreader_22.apk/getPackageCertificateHashBytes: `adjudication:the exact dependency coordinate resolved version and path through which the reported external class reaches the analyzed` (last in run_20261009_012517; now ends at `adjudication`)
- org.glpi.inventory.agent_39469.apk/zza: `adjudication:no authoritative advisory project release note or fix commit establishes that the unresolved owning <path> is defective` (last in run_20261009_012517; now ends at `adjudication`)
- org.glpi.inventory.agent_39469.apk/zza: `adjudication:the artifact and effective version owning androidutilslight are unresolved. the only named coordinate com.google.gms:goo` (last in run_20261009_012517; now ends at `adjudication`)
- org.glpi.inventory.agent_39469.apk/zza: `adjudication:the reported method is third-party dependency code but its source or artifact contents are absent no source-level or art` (last in run_20261009_012517; now ends at `adjudication`)
- com.tananaev.passportreader_22.apk/run: `adjudication:the implementation of zzazu.run including the resolved messagedigest receiver the actual factory call and the available` (last in run_20261009_012517; now ends at `adjudication`)
- com.tananaev.passportreader_22.apk/run: `adjudication:the owning artifact resolved version and analyzed-apk provenance are unresolved so neither a direct dependency edit nor` (last in run_20261009_012517; now ends at `adjudication`)
- com.tananaev.passportreader_22.apk/zze: `adjudication:cause_unknown` (last in run_20261009_012517; now ends at `adjudication`)
- com.tananaev.passportreader_22.apk/zze: `adjudication:the artifact and effective resolved version owning <x> are unresolved` (last in run_20261009_012517; now ends at `adjudication`)
- com.tananaev.passportreader_22.apk/zze: `adjudication:the source-level cause for the reported md<n> constraint violation is not established in the supplied target implementat` (last in run_20261009_012517; now ends at `adjudication`)
- com.tananaev.passportreader_22.apk/zze: `adjudication:the target method implementation is absent so no source-backed <x> receiver md<n> argument or governed call sequence can` (last in run_20261009_012517; now ends at `adjudication`)
- com.tananaev.passportreader_22.apk/zzO: `crashed:connectionerror: httpsconnectionpool host=<x> port=<n> : max retries exceeded with url: <path> caused by nameresolutione` (last in run_20261009_012517; now ends at `adjudication`)
- com.tananaev.passportreader_22.apk/zzb: `adjudication:the body of com.google.android.gms.internal.ads.zzbbe#zzb is unavailable so no governed ivparameterspec construction iv` (last in run_20261009_012517; now ends at `adjudication`)
- com.tananaev.passportreader_22.apk/zzb: `adjudication:the reported class is not mapped to a resolved artifact and version and the available repository revision has a version-` (last in run_20261009_012517; now ends at `adjudication`)
- com.tananaev.passportreader_22.apk/zzb: `adjudication:dependency target unresolved` (last in run_20261009_012517; now ends at `adjudication`)
- com.tananaev.passportreader_22.apk/zzb: `adjudication:missing target method or decompiled artifact` (last in run_20261009_012517; now ends at `adjudication`)
- com.tananaev.passportreader_22.apk/zzb: `adjudication:unconfirmed reported predicate and diagnostic attribution` (last in run_20261009_012517; now ends at `adjudication`)
- com.vrem.wifianalyzer_71.apk/calculateChildType: `generation:semantic:runtime_discriminator_still_uses_digest` (last in run_melhorias_20261011_203822; now ends at `apply`)
- com.vrem.wifianalyzer_71.apk/calculateChildType: `generation:semantic:unverified_behavioral_mapping_literal` (last in run_melhorias_20261011_203822; now ends at `apply`)
- com.vrem.wifianalyzer_71.apk/calculateGraphType: `apply:<path>` (last in run_20261009_012517; now ends at `validated`)
- de.stephanlindauer.criticalmaps_104.apk/SHA1: `adjudication:external_outbound_digest_contract` (last in run_20261009_012517; now ends at `adjudication`)
- eu.faircode.email_2322.apk/getFingerprint: `build:no_apk_found_after_successful_build` (last in run_melhorias_20261011_203822; now ends at `build`)
- github.paroj.dsub2000_217.apk/md5Hex: `adjudication:persisted_identifier_and_external_consumer_migration_authorization` (last in run_20261009_012517; now ends at `adjudication`)
- io.treehouses.remote_6098.apk/encrypt: `adjudication:the reported unsatisfiedconstraint cannot be tied to a source-level violated constraint: c<n> binds only iv while the ru` (last in run_20261009_012517; now ends at `adjudication`)
- io.treehouses.remote_6098.apk/encrypt: `adjudication:the reported unsatisfiedconstraint cannot be mapped to a particular secretkeyspecspec requirement. the available rule le` (last in run_20261009_012517; now ends at `adjudication`)
- me.diamondforge.tokn_19.apk/getOrCreateKey: `adjudication:no_safe_fix` (last in run_20261009_012517; now ends at `adjudication`)
- org.cry.otp_31.apk/<init>: `analysis:proposed_fix_requires_review` (last in run_20261009_012517; now ends at `build`)
- org.cry.otp_31.apk/hmac_sha: `adjudication:documented_known_false_positive_shape` (last in run_20261009_012517; now ends at `build`)
- org.fedorahosted.freeotp_48.apk/decrypt: `adjudication:the reported constraint matches the rule<x>s fixed allow-list. changing the application call to satisfy that list would` (last in run_20261009_012517; now ends at `adjudication`)
- org.fedorahosted.freeotp_48.apk/encrypt: `adjudication:the source packet does not include the active key-origin predicate producer definitions or provenance-analysis configura` (last in run_20261009_012517; now ends at `adjudication`)
- org.fossify.notes_13.apk/getHashedPin: `adjudication:authoritative upstream remediation target` (last in run_20261009_012517; now ends at `adjudication`)
- org.glpi.inventory.agent_39469.apk/getPackageCertificateHashBytes: `adjudication:no authoritative advisory project changelog or upstream fix establishes that a version of the library supplying this cla` (last in run_20261009_012517; now ends at `adjudication`)
- org.glpi.inventory.agent_39469.apk/getPackageCertificateHashBytes: `adjudication:the code change target cannot be selected: the artifact supplying androidutilslight its resolved version and whether it` (last in run_20261009_012517; now ends at `adjudication`)
- org.glpi.inventory.agent_39469.apk/getPackageCertificateHashBytes: `adjudication:the dependency method body or decompiled artifact is absent so no source-backed replacement or behavior-preserving patch` (last in run_20261009_012517; now ends at `adjudication`)
- org.glpi.inventory.agent_39469.apk/zza: `adjudication:cause_inferred` (last in run_20261009_012517; now ends at `adjudication`)
- org.glpi.inventory.agent_39469.apk/zza: `adjudication:no resolved artifact ownership or effective version identifies the file or dependency declaration that could safely be c` (last in run_20261009_012517; now ends at `adjudication`)
- org.glpi.inventory.agent_39469.apk/zza: `adjudication:the reported method body is unavailable so a source-level replacement cannot be written or checked for preservation of i` (last in run_20261009_012517; now ends at `adjudication`)
- org.glpi.inventory.agent_39469.apk/zzu: `adjudication:cause_unknown` (last in run_20261009_012517; now ends at `adjudication`)
- org.glpi.inventory.agent_39469.apk/zzu: `adjudication:missing_target_implementation` (last in run_20261009_012517; now ends at `adjudication`)
- org.glpi.inventory.agent_39469.apk/zzu: `adjudication:unconfirmed_governed_algorithm_constraint` (last in run_20261009_012517; now ends at `adjudication`)
- org.glpi.inventory.agent_39469.apk/zzu: `adjudication:unresolved_dependency_owner_and_version` (last in run_20261009_012517; now ends at `adjudication`)
- org.quantumbadger.redreader_117.apk/sha1: `adjudication:conditional case-policy authorization fails for the established consumer` (last in run_20261009_012517; now ends at `adjudication`)
- org.quantumbadger.redreader_117.apk/sha1: `adjudication:persisted database-filename compatibility is unresolved` (last in run_20261009_012517; now ends at `adjudication`)
- org.quantumbadger.redreader_117.apk/parseConfig: `adjudication:a change to iv selection must preserve the external configuration ciphertext contract including existing records whose d` (last in run_20261009_012517; now ends at `adjudication`)
- org.quantumbadger.redreader_117.apk/parseConfig: `adjudication:the source and target for a compatible remediation are unresolved: the configuration-buffer producer and the mechanism b` (last in run_20261009_012517; now ends at `adjudication`)
- org.quantumbadger.redreader_117.apk/parseConfig: `adjudication:the reported required-provenance violation is not source-confirmed: the rule requires preparedkeymaterial or randomized` (last in run_20261009_012517; now ends at `adjudication`)
- org.totschnig.myexpenses_858.apk/<init>: `build:timeout_after_<n>s` (last in run_20261009_012517; now ends at `generation`)
- org.totschnig.myexpenses_858.apk/<init>: `adjudication:the reported constraint matches the rule's documented false-positive shape for a runtime-supported provider-specific or` (last in run_20261009_012517; now ends at `adjudication`)
- org.totschnig.myexpenses_858.apk/<init>: `plan:duplicate planned path: <path>` (last in run_melhorias_20261011_203822; now ends at `build`)
- rocks.poopjournal.metadataremover_20020.apk/calculateStringHash: `adjudication:authoritative upstream remediation not supplied` (last in run_20261011_134205; now ends at `adjudication`)
- rocks.poopjournal.metadataremover_20020.apk/calculateStringHash: `adjudication:digest-output compatibility contract unresolved` (last in run_20261011_134205; now ends at `adjudication`)
- rocks.poopjournal.metadataremover_20020.apk/calculateStringHash: `adjudication:resolved dependency target and supported replacement are unresolved` (last in run_20261011_134205; now ends at `adjudication`)
- systems.sieber.droid_scep_7.apk/createRawSig: `adjudication:obtain the exact createrawsig and operatorhelper.createrawsignature implementation used by the resolved artifact and est` (last in run_20261009_012517; now ends at `adjudication`)
- systems.sieber.droid_scep_7.apk/createRawSig: `adjudication:resolve the exact dependency artifact and version that supplies the reported bouncy castle class the available cached bc` (last in run_20261009_012517; now ends at `adjudication`)
- org.glpi.inventory.agent_39469.apk/encrypt: `adjudication:no editable implementation source is supplied for <x> the reviewed implementation is available as bytecode in a reposito` (last in run_20261011_134205; now ends at `not_analyzable`)
- org.glpi.inventory.agent_39469.apk/encrypt: `adjudication:the aar carrier is not mapped to a declared or resolved dependency <path> and no authoritative fixed version or replacem` (last in run_20261011_134205; now ends at `not_analyzable`)
- com.hegocre.nextcloudpasswords_38.apk/compute: `adjudication:cause_unknown` (last in run_20261011_134205; now ends at `not_analyzable`)
- com.hegocre.nextcloudpasswords_38.apk/compute: `adjudication:reported_transformation_not_source_corrobated` (last in run_20261011_134205; now ends at `not_analyzable`)
- com.hegocre.nextcloudpasswords_38.apk/compute: `adjudication:upstream_defect_and_remediation_not_established` (last in run_20261011_134205; now ends at `not_analyzable`)
- com.hegocre.nextcloudpasswords_38.apk/generateSubKeys: `adjudication:an upstream dependency upgrade is unsupported: no supplied advisory release note or fix commit says that <x> has a defec` (last in run_20261011_134205; now ends at `not_analyzable`)
- com.hegocre.nextcloudpasswords_38.apk/generateSubKeys: `adjudication:no source-level repair can be written from the packet: the reported constraint depends on the transformation selected in` (last in run_20261011_134205; now ends at `not_analyzable`)
- com.sakethh.linkora_50.apk/gcmDecryptCipher: `adjudication:cause_unknown` (last in run_20261011_134205; now ends at `not_analyzable`)
- com.sakethh.linkora_50.apk/gcmDecryptCipher: `adjudication:dependency target and safe version are unresolved` (last in run_20261011_134205; now ends at `not_analyzable`)
- com.sakethh.linkora_50.apk/gcmDecryptCipher: `adjudication:no source-level failed constraint is established for the reported unsatisfiedconstraint finding` (last in run_20261011_134205; now ends at `not_analyzable`)
- com.sakethh.linkora_50.apk/gcmEncryptCipher: `adjudication:the matched c<n> event is a documented crysl false-positive shape: the rule applies <path> constraints that c<n> does no` (last in run_20261011_134205; now ends at `not_analyzable`)
- com.sakethh.linkora_50.apk/gcmEncryptCipher: `adjudication:the repository does not establish which declared or packaged dependency actually supplies the reported class so there is` (last in run_20261011_134205; now ends at `not_analyzable`)
- com.etesync.syncadapter_20700.apk/saveKeyStore: `adjudication:no_safe_fix` (last in run_20261011_134205; now ends at `not_analyzable`)
- org.fossify.notes_13.apk/patternToSha1: `adjudication:no editable repository source or dependency declaration for the target artifact is supplied` (last in run_20261011_134205; now ends at `not_analyzable`)
- org.fossify.notes_13.apk/patternToSha1: `adjudication:the exact <path> containing the reported class in the packaged application and the project-controlled dependency path th` (last in run_20261011_134205; now ends at `not_analyzable`)
- org.fossify.notes_13.apk/patternToSha1: `adjudication:the policy authorization conditions for changing the digest are not met by the bounded evidence` (last in run_20261011_134205; now ends at `not_analyzable`)
- com.absinthe.libchecker_2671.apk/digest: `adjudication:owning packaged artifact and version are unresolved` (last in run_20261011_134205; now ends at `not_analyzable`)
- com.absinthe.libchecker_2671.apk/digest: `adjudication:reported target source is absent from the supplied repository scope no implementation exists here from which a safe edit` (last in run_20261011_134205; now ends at `not_analyzable`)
- me.testcase.ognarviewer_25.apk/digest$jvm: `adjudication:no authoritative <path> mapping establishes that upgrading okio repairs this finding so no safe dependency target versio` (last in run_20261011_134205; now ends at `not_analyzable`)
- com.etesync.syncadapter_20700.apk/<clinit>: `analysis:proposed_fix_requires_review` (last in run_melhorias_20261011_203822; now ends at `not_analyzable`)
- com.sakethh.linkora_50.apk/clientKey: `adjudication:cause_unknown` (last in run_20261011_134205; now ends at `not_analyzable`)
- com.sakethh.linkora_50.apk/clientKey: `adjudication:reported unsatisfiedconstraint cannot be tied to a failed rule predicate from the supplied code. the algorithm allow-lis` (last in run_20261011_134205; now ends at `not_analyzable`)
- com.sakethh.linkora_50.apk/clientKey: `adjudication:the <path> and declaration to change are unresolved: the cached ktor artifact contains the class but the application pac` (last in run_20261011_134205; now ends at `not_analyzable`)
- com.sakethh.linkora_50.apk/masterSecret: `adjudication:cause_unknown` (last in run_20261011_134205; now ends at `not_analyzable`)
- com.sakethh.linkora_50.apk/masterSecret: `adjudication:no editable repository source target is available and the association of the examined ktor binary with the application's` (last in run_20261011_134205; now ends at `not_analyzable`)
- com.sakethh.linkora_50.apk/masterSecret: `adjudication:the reported unsatisfiedconstraint cannot be mapped to a concrete failed constraint. the c<n> event and non-string byte` (last in run_20261011_134205; now ends at `not_analyzable`)
- com.sakethh.linkora_50.apk/serverKey: `adjudication:cause_unknown` (last in run_20261011_134205; now ends at `not_analyzable`)
- com.sakethh.linkora_50.apk/serverKey: `adjudication:no authoritative upstream source in the supplied material establishes a defect in this ktor version and a fixed successo` (last in run_20261011_134205; now ends at `not_analyzable`)
- com.sakethh.linkora_50.apk/serverKey: `adjudication:the actual packaged artifact owning <x> is unresolved the available class is from a cache and may differ from the analys` (last in run_20261011_134205; now ends at `not_analyzable`)
- com.sakethh.linkora_50.apk/serverKey: `adjudication:the reported unsatisfiedconstraint is not source-established: the c<n> algorithm allow-list membership key-material rang` (last in run_20261011_134205; now ends at `not_analyzable`)

## Verdict changed since an earlier run

- ch.rmy.android.http_shortcuts_1104060001.apk/setEnabledProtocols: proposed (`apply`, run_20261009_012517) → abstained (`adjudication`); the model was given identical evidence, so the flip is model variance.
- com.gelakinetic.mtgfam_99.apk/fetch: abstained (`adjudication`, run_20261009_012517) → proposed (`validated`); the model was given identical evidence, so the flip is model variance.
- com.schwegelbin.openbible_46.apk/getChecksum: abstained (`adjudication`, run_realocados_20261011_192407) → proposed (`generated`); the model was given identical evidence, so the flip is model variance.
- org.cry.otp_31.apk/hmac_sha: abstained (`adjudication`, run_20261009_012517) → proposed (`build`); the model was given identical evidence, so the flip is model variance.
- org.cry.otp_31.apk/hmac_sha: proposed (`validated`, run_20261009_012517) → abstained (`adjudication`); the model was given identical evidence, so the flip is model variance.
- org.totschnig.myexpenses_858.apk/<init>: abstained (`plan`, run_melhorias_20261011_203822) → proposed (`build`); the model was given identical evidence, so the flip is model variance.
- systems.sieber.droid_scep_7.apk/CertReq: proposed (`validated`, run_20261009_012517) → abstained (`adjudication`); the model was given identical evidence, so the flip is model variance.

## Stage history of findings run before

- org.openhab.habdroid_589.apk/compute: adjudication → adjudication → adjudication → adjudication → adjudication
- org.openhab.habdroid_589.apk/generateSubKeys: adjudication → adjudication → adjudication → adjudication → adjudication
- app.michaelwuensch.bitbanana_79.apk/encodePbkdf2: apply → build → validated → apply
- app.michaelwuensch.bitbanana_79.apk/encodePbkdf2: apply → crashed → validated
- ua.com.radiokot.photoprism_67.apk/digest$okio: adjudication → adjudication → adjudication → adjudication → adjudication
- com.flxrs.dankchat_40038.apk/digest$okio: adjudication → adjudication → adjudication
- ch.rmy.android.http_shortcuts_1104060001.apk/setEnabledProtocols: adjudication → apply → adjudication
- com.beemdevelopment.aegis_81.apk/createCipher: adjudication → adjudication → adjudication
- com.craxiom.networksurvey_114.apk/getOrCreateKey: validated → adjudication → adjudication
- com.tananaev.passportreader_22.apk/zzh: adjudication → adjudication → adjudication
- com.ds.avare_404.apk/zzQ: adjudication → adjudication → adjudication
- org.glpi.inventory.agent_39469.apk/hash: adjudication → adjudication → adjudication
- com.gelakinetic.mtgfam_99.apk/fetch: adjudication → adjudication → adjudication
- com.gelakinetic.mtgfam_99.apk/fetch: adjudication → adjudication → validated
- com.ivanovsky.passnotes_11700.apk/newMessageDigest: adjudication → adjudication → adjudication
- com.ivanovsky.passnotes_11700.apk/hash: adjudication → adjudication → adjudication
- com.ivanovsky.passnotes_11700.apk/createHttpClient: adjudication → build → validated
- com.leekleak.trafficlight_38.apk/getSecretKey: apply → adjudication → adjudication
- com.nononsenseapps.feeder.play_4025.apk/trustAllCerts: validated → validated → validated
- com.password.monitor_102.apk/invokeSuspend: adjudication → adjudication → adjudication
- com.sapuseven.untis_29198884.apk/getCacheFile: adjudication → adjudication → build → validated → validated → generated
- com.schwegelbin.openbible_46.apk/getChecksum: adjudication → adjudication → adjudication → generated
- com.smartpack.packagemanager_79.apk/getCertificateFingerprint: adjudication → adjudication → adjudication
- com.tananaev.passportreader_22.apk/zzG: adjudication → adjudication → adjudication
- com.tananaev.passportreader_22.apk/zzj: adjudication → adjudication → adjudication
- com.tananaev.passportreader_22.apk/getPackageCertificateHashBytes: adjudication → adjudication → adjudication
- org.glpi.inventory.agent_39469.apk/zza: adjudication → adjudication → adjudication
- com.tananaev.passportreader_22.apk/run: adjudication → adjudication → adjudication
- com.tananaev.passportreader_22.apk/zze: adjudication → adjudication → adjudication
- com.tananaev.passportreader_22.apk/zzO: adjudication → crashed → adjudication
- com.tananaev.passportreader_22.apk/zzb: adjudication → adjudication → adjudication
- com.tananaev.passportreader_22.apk/zzb: adjudication → adjudication → adjudication
- com.vrem.wifianalyzer_71.apk/calculateChildType: build → build → generation → apply
- com.vrem.wifianalyzer_71.apk/calculateGraphType: adjudication → apply → validated
- de.lukasneugebauer.nextcloudcookbook_62.apk/configureTrustAllCertificates: apply → generation → apply → apply
- de.stephanlindauer.criticalmaps_104.apk/SHA1: adjudication → adjudication → adjudication
- eu.faircode.email_2322.apk/getFingerprint: adjudication → adjudication → build → build
- github.paroj.dsub2000_217.apk/md5Hex: adjudication → adjudication → adjudication
- github.paroj.dsub2000_217.apk/<init>: generation → apply → validated → apply
- io.treehouses.remote_6098.apk/encrypt: adjudication → adjudication → adjudication
- io.treehouses.remote_6098.apk/encrypt: adjudication → adjudication → adjudication
- me.diamondforge.tokn_19.apk/getOrCreateKey: build → adjudication → adjudication
- net.gaast.giggity_769.apk/hashCode: adjudication → adjudication → apply → apply
- org.cry.otp_31.apk/<init>: generation → analysis → build
- org.cry.otp_31.apk/hmac_sha: adjudication → adjudication → build
- org.cry.otp_31.apk/hmac_sha: adjudication → validated → adjudication
- org.fedorahosted.freeotp_48.apk/decrypt: adjudication → adjudication → adjudication
- org.fedorahosted.freeotp_48.apk/encrypt: adjudication → adjudication → adjudication
- org.fossify.notes_13.apk/getHashedPin: adjudication → adjudication → adjudication
- org.glpi.inventory.agent_39469.apk/getPackageCertificateHashBytes: adjudication → adjudication → adjudication
- org.glpi.inventory.agent_39469.apk/zza: adjudication → adjudication → adjudication
- org.glpi.inventory.agent_39469.apk/zzu: adjudication → adjudication → adjudication
- org.quantumbadger.redreader_117.apk/sha1: adjudication → adjudication → adjudication
- org.quantumbadger.redreader_117.apk/parseConfig: adjudication → adjudication → adjudication
- org.quantumbadger.redreader_117.apk/parseConfig: adjudication → adjudication → adjudication
- org.totschnig.myexpenses_858.apk/<init>: build → build → generation
- org.totschnig.myexpenses_858.apk/<init>: adjudication → adjudication → adjudication
- org.totschnig.myexpenses_858.apk/<init>: generation → build → plan → build
- rocks.poopjournal.metadataremover_20020.apk/<clinit>: adjudication → build → build
- rocks.poopjournal.metadataremover_20020.apk/calculateStringHash: adjudication → adjudication → not_analyzable → adjudication → adjudication
- systems.sieber.droid_scep_7.apk/createRawSig: adjudication → adjudication → adjudication
- systems.sieber.droid_scep_7.apk/CertReq: adjudication → validated → adjudication
- org.glpi.inventory.agent_39469.apk/encrypt: not_analyzable → not_analyzable → not_analyzable → adjudication → not_analyzable
- com.hegocre.nextcloudpasswords_38.apk/compute: not_analyzable → not_analyzable → adjudication → adjudication → not_analyzable
- com.hegocre.nextcloudpasswords_38.apk/generateSubKeys: not_analyzable → not_analyzable → adjudication → adjudication → not_analyzable
- com.sakethh.linkora_50.apk/gcmDecryptCipher: not_analyzable → not_analyzable → adjudication → adjudication → not_analyzable
- com.sakethh.linkora_50.apk/gcmEncryptCipher: not_analyzable → not_analyzable → adjudication → adjudication → not_analyzable
- com.etesync.syncadapter_20700.apk/saveKeyStore: not_analyzable → not_analyzable → not_analyzable → adjudication → not_analyzable
- org.fossify.notes_13.apk/patternToSha1: not_analyzable → not_analyzable → not_analyzable → adjudication → not_analyzable
- com.absinthe.libchecker_2671.apk/digest: not_analyzable → not_analyzable → not_analyzable → adjudication → not_analyzable
- com.password.monitor_102.apk/appModule$lambda$0$3: not_analyzable → not_analyzable → adjudication → validated → not_analyzable
- me.testcase.ognarviewer_25.apk/digest$jvm: not_analyzable → not_analyzable → adjudication → adjudication → not_analyzable
- com.serwylo.retrowars_70.apk/Digest: not_analyzable → not_analyzable → not_analyzable → not_analyzable → not_analyzable
- com.serwylo.retrowars_70.apk/build-impl: not_analyzable → not_analyzable → not_analyzable → not_analyzable → not_analyzable
- com.serwylo.retrowars_70.apk/plusAssign-impl: not_analyzable → not_analyzable → not_analyzable → not_analyzable → not_analyzable
- com.etesync.syncadapter_20700.apk/<clinit>: not_analyzable → not_analyzable → not_analyzable → analysis → analysis → not_analyzable
- com.sakethh.linkora_50.apk/clientKey: not_analyzable → not_analyzable → adjudication → adjudication → not_analyzable
- com.sakethh.linkora_50.apk/masterSecret: not_analyzable → not_analyzable → adjudication → adjudication → not_analyzable
- com.sakethh.linkora_50.apk/serverKey: not_analyzable → not_analyzable → adjudication → adjudication → not_analyzable

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 84 | 0 | 53.7 | 0 | 0 |
| adjudication.correction | 6 | 0 | 1.9 | 0 | 0 |
| code_generation.coordinated_file | 64 | 0 | 32.1 | 0 | 0 |
| code_generation.coordinated_file.shape_retry | 4 | 0 | 1.5 | 0 | 0 |
| evidence_extraction | 133 | 0 | 84.2 | 0 | 0 |
| external_research.research | 84 | 0 | 82.8 | 0 | 0 |
| external_research.synthesis | 84 | 0 | 39.6 | 0 | 0 |
| issue_presentation | 41 | 0 | 5.3 | 0 | 0 |
| patch_planning | 18 | 0 | 12.8 | 0 | 0 |
| patch_planning.correction | 5 | 0 | 2.8 | 0 | 0 |
| validation_fix.compiler_repair | 2 | 0 | 0.9 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
