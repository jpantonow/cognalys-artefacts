# Retrospective: run

## Funnel

| Stage | Findings |
|---|---|
| analysed | 10 |
| cause_confirmed | 7 |
| generation_supported | 1 |
| plan_valid | 1 |
| generated | 1 |
| build_passed | 1 |
| published | 0 |

## Coverage

Denominator: 10 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 1 | 10% |
| abstentions | 8 | 80% |
| published | 0 | 0% |

Actions taken: `abstain` 8, `classify_no_change` 1, `repair_for_review` 1

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **de.danoeh.antennapod.debug_3120395.apk/platformTrustManager** ended at `adjudication`
  - `adjudication:the repository source for okhttp<n>.internal.platform.platform is absent so no source edit can be written or reviewed fr` — open `error_solutions/v2_artifacts/de.danoeh.antennapod.debug_3120395.apk/7_platformTrustManager_adjudication.json`
    > The finding is established from APK bytecode, while finding.target.source_file_path is empty and target_source is missing. The pipeline cannot construct a source-level patch for the reported implement
  - `adjudication:the artifact and version that supplied the packaged platform class and therefore the permissible dependency-edit target` — open `error_solutions/v2_artifacts/de.danoeh.antennapod.debug_3120395.apk/7_platformTrustManager_adjudication.json`
    > OkHttp 4.12.0 is declared, but no resolved dependency graph or artifact provenance binds that declaration to the reported packaged class or establishes whether it is direct or transitive.
  - `adjudication:no authoritative okhttp advisory changelog or fix commit identifies this library version as defective and a later versio` — open `error_solutions/v2_artifacts/de.danoeh.antennapod.debug_3120395.apk/7_platformTrustManager_adjudication.json`
    > A dependency upgrade is not justified merely because third-party bytecode violates this CrySL requirement. The supplied API documentation accepts null and no supplied OkHttp authority identifies a ver
- **de.danoeh.antennapod.debug_3120395.apk/newSslSocketFactory** ended at `adjudication`
  - `adjudication:the observed call matches the rule's documented <path> false-positive shape. an edit would replace intentional api-valid` — open `error_solutions/v2_artifacts/de.danoeh.antennapod.debug_3120395.apk/8_newSslSocketFactory_adjudication.json`
    > No safe repository or dependency remediation is supported for this finding. The appropriate outcome is classification without a patch, not evidence gathering to force a replacement.
- **de.danoeh.antennapod.debug_3120395.apk/digest$okio** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/de.danoeh.antennapod.debug_3120395.apk/9_digest_okio_adjudication.json`
    > No source-level cause for the reported order violation is established. The inspected bytecode has the permitted factory-to-update-to-digest structure, but whether the factory constitutes the rule's re
  - `adjudication:the reported order violation cannot be confirmed from the supplied source-derived evidence: the structural branch is per` — open `error_solutions/v2_artifacts/de.danoeh.antennapod.debug_3120395.apk/9_digest_okio_adjudication.json`
    > A patch cannot be selected until it is established whether the allegedly refused Get event is invalid because of the runtime algorithm or whether the detector report is otherwise misattributed. The pi
  - `adjudication:the external class has no supplied repository source file from which an upstream code change can be written` — open `error_solutions/v2_artifacts/de.danoeh.antennapod.debug_3120395.apk/9_digest_okio_adjudication.json`
    > The target is Okio library code rather than checkout source; a library source/fix or an authoritative upstream remediation is required before an upstream code change can be generated.
  - `adjudication:the artifact supplying okio.bytestring is unresolved between okio and okio-jvm at version <n>.<n>.<n>` — open `error_solutions/v2_artifacts/de.danoeh.antennapod.debug_3120395.apk/9_digest_okio_adjudication.json`
    > The patch target cannot be chosen. The pipeline does not resolve the dependency graph, and lexical candidate names do not justify changing either coordinate.
- **com.idunnololz.summit.fdroid.debug_355.apk/md5** ended at `validated`
- **de.danoeh.antennapod.debug_3120395.apk/setEnabledProtocols** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/de.danoeh.antennapod.debug_3120395.apk/10_setEnabledProtocols_adjudication.json`
    > No source-level cause for the reported InvalidSequenceOfMethodCalls order violation is confirmed. BYTE-001 shows only a forwarding protocol setter; the required SSLEngine-governed receiver, paired cip
  - `adjudication:the reported order predicate is not established: the available bytecode proves only a delegated protocol-setting call no` — open `error_solutions/v2_artifacts/de.danoeh.antennapod.debug_3120395.apk/10_setEnabledProtocols_adjudication.json`
    > The source-derived evidence needed to identify a violation of the reported order requirement is absent. There is no source-level cause from which to write a corrective edit.
  - `adjudication:no editable implementation source for the reported conscryptenginesocket method is in the bounded packet` — open `error_solutions/v2_artifacts/de.danoeh.antennapod.debug_3120395.apk/10_setEnabledProtocols_adjudication.json`
    > The target source path is empty and the examined artifact supplies bytecode only, so an implementation change cannot be written from supplied repository source.
  - `adjudication:the class-owning resolved artifact and declared version are unresolved and no authoritative defective-to-fixed release r` — open `error_solutions/v2_artifacts/de.danoeh.antennapod.debug_3120395.apk/10_setEnabledProtocols_adjudication.json`
    > The candidate org.conscrypt:conscrypt-android:2.5.3 attribution is insufficient to select a dependency declaration to change. A carrier or transitive-version constraint must not be proposed from the l
- **de.danoeh.antennapod.debug_3120395.apk/verifyInternal** ended at `adjudication`
  - `adjudication:the repository source for the reported third-party class is absent so no implementation-level repair can be written from` — open `error_solutions/v2_artifacts/de.danoeh.antennapod.debug_3120395.apk/11_verifyInternal_adjudication.json`
    > Only packaged bytecode for org.conscrypt.OpenSSLX509Certificate.verifyInternal is available; no repository-owned source target is supplied.
  - `adjudication:the shipped class is not conclusively attributable to a declared artifact or upgrade target` — open `error_solutions/v2_artifacts/de.danoeh.antennapod.debug_3120395.apk/11_verifyInternal_adjudication.json`
    > conscrypt-android:2.5.3 is a likely transitive candidate, not a confirmed owner of the packaged org.conscrypt.OpenSSLX509Certificate binary.
  - `adjudication:no authoritative advisory project changelog or upstream fix establishes that the candidate dependency version is defecti` — open `error_solutions/v2_artifacts/de.danoeh.antennapod.debug_3120395.apk/11_verifyInternal_adjudication.json`
    > The available rule and JCA documentation establish a detector provenance-policy mismatch, not an upstream Conscrypt defect or supported dependency remediation.
- **de.danoeh.antennapod.debug_3120395.apk/sha1** ended at `adjudication`
  - `adjudication:external authorization-header compatibility` — open `error_solutions/v2_artifacts/de.danoeh.antennapod.debug_3120395.apk/12_sha1_adjudication.json`
    > No client change can be written safely until the receiving service's required Authorization digest algorithm, encoding, and rollout/versioning contract are established. Any patch must preserve the ser
- **de.danoeh.antennapod.debug_3120395.apk/getSystemTrustManager** ended at `adjudication`
  - `adjudication:no source-backed provider-neutral replacement is available for the null argument that preserves its documented request f` — open `error_solutions/v2_artifacts/de.danoeh.antennapod.debug_3120395.apk/4_getSystemTrustManager_adjudication.json`
    > The code change itself cannot be safely written from the packet: the documented null behavior is known, but no evidence identifies how to construct the same provider-selected trust material as a gener
- **de.danoeh.antennapod.debug_3120395.apk/createDefaultX509KeyManager** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/de.danoeh.antennapod.debug_3120395.apk/5_createDefaultX509KeyManager_adjudication.json`
    > No source-level cause is confirmed for the reported required-predicate constraint. Bytecode confirms init(null, null) on a KeyManagerFactory, but null KeyStore is permitted by the API and the supplied
  - `adjudication:the dependency artifact and resolved version that own the reported packaged class are not established the only named con` — open `error_solutions/v2_artifacts/de.danoeh.antennapod.debug_3120395.apk/5_createDefaultX509KeyManager_adjudication.json`
    > A dependency edit cannot be written safely without knowing which declared or transitive artifact supplies org.conscrypt.SSLParametersImpl.
  - `adjudication:the reported unsatisfiedconstraint cannot be tied to a confirmed violated rule predicate: generatedkeystore null semanti` — open `error_solutions/v2_artifacts/de.danoeh.antennapod.debug_3120395.apk/5_createDefaultX509KeyManager_adjudication.json`
    > The observed null arguments do not establish that the rule's required abstract predicate is violated or that the default key source was improperly loaded.
- **de.danoeh.antennapod.debug_3120395.apk/<init>** ended at `adjudication`
  - `adjudication:no_safe_fix` — open `error_solutions/evidence_reviews/de.danoeh.antennapod.debug_3120395.apk/6__init__evidence.json`
    > The constructor deliberately uses documented provider-default behavior by passing null KeyManager[] and SecureRandom arguments to SSLContext.init. This matches the verified rule's known false-positive

## New failure signatures

- `adjudication:external authorization-header compatibility` — 1 run(s)
- `adjudication:no authoritative advisory project changelog or upstream fix establishes that the candidate dependency version is defecti` — 1 run(s)
- `adjudication:no authoritative okhttp advisory changelog or fix commit identifies this library version as defective and a later versio` — 1 run(s)
- `adjudication:no editable implementation source for the reported conscryptenginesocket method is in the bounded packet` — 1 run(s)
- `adjudication:no source-backed provider-neutral replacement is available for the null argument that preserves its documented request f` — 1 run(s)
- `adjudication:the artifact and version that supplied the packaged platform class and therefore the permissible dependency-edit target` — 1 run(s)
- `adjudication:the artifact supplying okio.bytestring is unresolved between okio and okio-jvm at version <n>.<n>.<n>` — 1 run(s)
- `adjudication:the class-owning resolved artifact and declared version are unresolved and no authoritative defective-to-fixed release r` — 1 run(s)
- `adjudication:the dependency artifact and resolved version that own the reported packaged class are not established the only named con` — 1 run(s)
- `adjudication:the external class has no supplied repository source file from which an upstream code change can be written` — 1 run(s)
- `adjudication:the observed call matches the rule's documented <path> false-positive shape. an edit would replace intentional api-valid` — 1 run(s)
- `adjudication:the reported order predicate is not established: the available bytecode proves only a delegated protocol-setting call no` — 1 run(s)
- `adjudication:the reported order violation cannot be confirmed from the supplied source-derived evidence: the structural branch is per` — 1 run(s)
- `adjudication:the reported unsatisfiedconstraint cannot be tied to a confirmed violated rule predicate: generatedkeystore null semanti` — 1 run(s)
- `adjudication:the repository source for okhttp<n>.internal.platform.platform is absent so no source edit can be written or reviewed fr` — 1 run(s)
- `adjudication:the repository source for the reported third-party class is absent so no implementation-level repair can be written from` — 1 run(s)
- `adjudication:the shipped class is not conclusively attributable to a declared artifact or upgrade target` — 1 run(s)

## Recurring across runs

- `adjudication:cause_unknown` — 23 run(s)
- `adjudication:no_safe_fix` — 13 run(s)

## Reappeared after being absent

- `adjudication:cause_unknown` — 23 run(s)

## No longer seen when the same finding ran again

- de.danoeh.antennapod.debug_3120395.apk/platformTrustManager: `adjudication:no authoritative dependency remediation target` (last in run6; now ends at `adjudication`)
- de.danoeh.antennapod.debug_3120395.apk/newSslSocketFactory: `adjudication:no source edit should be generated: the observed documented null-argument initialization matches the rule's own known fa` (last in run6; now ends at `adjudication`)

## Stage history of findings run before

- de.danoeh.antennapod.debug_3120395.apk/platformTrustManager: adjudication → adjudication → adjudication → adjudication → adjudication → adjudication
- de.danoeh.antennapod.debug_3120395.apk/newSslSocketFactory: adjudication → adjudication → adjudication → adjudication → adjudication → adjudication

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 13 | 0 | 8.2 | 0 | 0 |
| adjudication.correction | 1 | 0 | 0.2 | 0 | 0 |
| code_generation.coordinated_file | 1 | 0 | 0.2 | 0 | 0 |
| evidence_extraction | 20 | 0 | 14.4 | 0 | 0 |
| external_research.research | 13 | 5 | 7.9 | 0 | 0 |
| external_research.synthesis | 13 | 5 | 4.0 | 0 | 0 |
| issue_presentation | 7 | 0 | 0.7 | 0 | 0 |
| patch_planning | 1 | 0 | 0.2 | 0 | 0 |
| pr_generation.maintainer_summary | 1 | 0 | 0.1 | 0 | 0 |
| spec_generation.external_research | 1 | 0 | 1.4 | 0 | 0 |
| spec_generation.synthesis | 1 | 0 | 0.4 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
