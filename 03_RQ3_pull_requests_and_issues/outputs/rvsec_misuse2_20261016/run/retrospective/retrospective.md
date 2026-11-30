# Retrospective: run

## Funnel

| Stage | Findings |
|---|---|
| analysed | 23 |
| cause_confirmed | 9 |
| generation_supported | 0 |
| plan_valid | 0 |
| generated | 0 |
| build_passed | 0 |
| published | 0 |

## Coverage

Denominator: 23 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 0 | 0% |
| abstentions | 23 | 100% |
| published | 0 | 0% |

Actions taken: `abstain` 23

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **de.jepfa.yapm.debug_202006.apk/decryptInternal** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/0_decryptInternal_adjudication.json`
    > No source-level cause is confirmed. The exact GCMParameterSpec c2 call is established, but the required randomized[src] predicate for its v6 input is neither established nor disproved.
  - `adjudication:the reported randomized src predicate cannot be confirmed or refuted from the supplied bytecode because v<n> enters decr` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/0_decryptInternal_adjudication.json`
    > No source-level violation of the reported required predicate is established; the rendered observation is insufficient to select a repair.
  - `adjudication:no editable source target or uniquely resolved owning <path> is established for the reported apk class` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/0_decryptInternal_adjudication.json`
    > The candidate tink-android coordinate and its path are not a proven owner of AndroidKeystoreAesGcm, so neither a source edit nor a dependency edit has a safe target.
  - `adjudication:the packet supplies apk bytecode but no source file for the reported class from which an implementation change can be wr` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/0_decryptInternal_adjudication.json`
    > Bytecode establishes the constructor use but does not provide an editable implementation or build declaration for the reported class.
- **de.jepfa.yapm.debug_202006.apk/encrypt** ended at `adjudication`
  - `adjudication:no_safe_fix` — open `error_solutions/evidence_reviews/de.jepfa.yapm.debug_202006.apk/10_encrypt_evidence.json`
    > The finding matches the rule's documented false-positive shape of a partial program/dependency view: the target method is available only as bounded bytecode, while the ThreadLocal factory, same-Cipher
- **de.jepfa.yapm.debug_202006.apk/getParams** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/11_getParams_adjudication.json`
    > No source-level cause is confirmed for the reported required_predicate: the governed constructor call is present, but the record does not establish that its IV argument lacks randomized provenance or 
  - `adjudication:the reported randomized src failure is not established from the supplied bytecode: the iv array is an incoming parameter` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/11_getParams_adjudication.json`
    > No source-level cause is established from which a safe repair can be written. The pipeline's build, unit tests, Android-test compilation, and source predicate recheck cannot establish IV provenance or
  - `adjudication:neither the reported class's owning artifact nor an authoritative fixed dependency version is established. the available` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/11_getParams_adjudication.json`
    > There is no justified dependency coordinate/version edit to generate. The direct parent is known, but upgrading it without authoritative evidence that it remediates this finding would be speculative.
- **de.jepfa.yapm.debug_202006.apk/decrypt** ended at `adjudication`
  - `adjudication:no repository or external evidence establishes that the candidate transitive tink version is defective for a <path> secu` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/12_decrypt_adjudication.json`
    > A dependency change cannot be selected safely until an authoritative advisory, release note, or upstream fix identifies the affected artifact/version and remediation.
  - `adjudication:the reported class is present in the apk but its ownership by tink-android:<n>.<n>.<n> is only inferred the direct decla` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/12_decrypt_adjudication.json`
    > A dependency edit cannot safely target an owning or fixed artifact until resolved artifact contents or authoritative artifact metadata confirms the class ownership and remediation path.
- **de.jepfa.yapm.debug_202006.apk/decrypt** ended at `adjudication`
  - `adjudication:the reported order violation is not established for a single cipher object. the required threadlocal factory object-life` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/13_decrypt_adjudication.json`
    > The supplied bytecode does not establish a same-object Init-after-finalization trace.
  - `adjudication:no authoritative advisory changelog or upstream fix identifies com.google.crypto.tink:tink-android:<n>.<n>.<n> as defect` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/13_decrypt_adjudication.json`
    > There is no evidence-supported dependency remediation to generate.
- **de.jepfa.yapm.debug_202006.apk/decryptDeterministically** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/14_decryptDeterministically_adjudication.json`
    > No source-level cause is confirmed. The governed SecretKeySpec(byte[], String) call, AES argument, and byte-array material are established, but the rule's length and required preparedKeyMaterial/rando
  - `adjudication:the reported provenance failure is not established: aesctrkey's initialization and any <path> fact are outside the suppl` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/14_decryptDeterministically_adjudication.json`
    > No source-level violation of the required provenance predicate is confirmed, so there is no established defect to repair.
  - `adjudication:no authoritative upstream remediation target is established for the likely third-party carrier` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/14_decryptDeterministically_adjudication.json`
    > The exact artifact ownership/version is only inferred and no authority identifies an affected range or fixed version. Editing the direct parent or forcing the candidate transitive dependency would the
- **de.jepfa.yapm.debug_202006.apk/decryptDeterministically** ended at `adjudication`
  - `adjudication:the matched documented false-positive shape makes a generated remediation unsafe: the rule's randomized iv predicate is` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/15_decryptDeterministically_adjudication.json`
    > No safe source or dependency edit is supported by the evidence. A build, unit tests, and source-level predicate recheck cannot establish that changing this decryption IV handling is semantically corre
- **de.jepfa.yapm.debug_202006.apk/decryptDeterministically** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/16_decryptDeterministically_adjudication.json`
    > CipherSpec's documented partial-program/dependency-view false-positive shape: required key-provenance and factory-event evidence is omitted from the bounded third-party bytecode view, so the reported 
  - `adjudication:the reported required generated-key predicate is not established or disproved for the aesctrkey-derived secretkeyspec. t` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/16_decryptDeterministically_adjudication.json`
    > The rule's required-predicate condition cannot be decided from the supplied method bytecode; the documented partial-program false-positive shape applies.
  - `adjudication:no editable source target resolved artifact carrier declared dependency location or authority-backed fixed version is su` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/16_decryptDeterministically_adjudication.json`
    > The reported class is third-party bytecode and the supplied dependency attribution is only a likely transitive path; no supported dependency update target is established.
- **de.jepfa.yapm.debug_202006.apk/getAndroidSecretKey** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/17_getAndroidSecretKey_adjudication.json`
    > No source-level KeyStoreSpec order cause is confirmed: although load(null) precedes getEntry(alias, null) lexically, the evidence does not establish that these calls are governed java.security.KeyStor
  - `adjudication:resolve whether the factory load and getentry expressions bind to the java.security.keystore methods governed by keystor` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/17_getAndroidSecretKey_adjudication.json`
    > The source's lexical call order is known, but the governed API binding and protocol trace are not. The available build, unit-test, Android-test compilation, and source-predicate recheck do not establi
- **de.jepfa.yapm.debug_202006.apk/decryptData** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/18_decryptData_adjudication.json`
    > No source-level cause of the reported randomized-IV constraint is confirmed: decryptData passes encrypted.iv to the governed constructor, but the supplied scope does not establish that field's provena
  - `adjudication:the source does not establish either that every encrypted.iv reaching decryptdata is randomized or that the detector's u` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/18_decryptData_adjudication.json`
    > A fresh or random replacement IV at the reported decryption call would no longer be the IV associated with the ciphertext, while provenance of the existing IV is not resolved from the supplied source.
- **de.jepfa.yapm.debug_202006.apk/decryptData** ended at `adjudication`
  - `adjudication:documented_false_positive_no_safe_edit` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/19_decryptData_adjudication.json`
    > The reported junction is the rule's documented false-positive shape: decryptData constructs a GCMParameterSpec or IvParameterSpec from encrypted.iv and supplies it only to Cipher.init in DECRYPT_MODE.
- **de.jepfa.yapm.debug_202006.apk/decryptInternal** ended at `adjudication`
  - `adjudication:no authoritative dependency remediation establishes that com.google.crypto.tink:tink-android <n>.<n>.<n> has the alleged` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/1_decryptInternal_adjudication.json`
    > A dependency upgrade cannot be selected safely without authoritative evidence that the resolved third-party version is defective and that a later release repairs that defect.
  - `adjudication:no fixed tink release or compatible androidx.security:security-crypto parent release is identified and the examined buil` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/1_decryptInternal_adjudication.json`
    > The only established dependency path is transitive through androidx.security:security-crypto; absent an authoritative fixed release, neither a safe parent upgrade nor an independent transitive constra
- **de.jepfa.yapm.debug_202006.apk/decryptData** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/20_decryptData_adjudication.json`
    > No source-level cause is established for the reported required-predicate violation: decryptData passes secretKeyHolder.secretKey to a governed Cipher.init call, but the available evidence neither prov
  - `adjudication:the source does not establish whether the secretkeyholder.secretkey reaching cipher.init lacks the required provenance p` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/20_decryptData_adjudication.json`
    > Establish provenance for the concrete key argument before selecting a key-generation or key-loading change.
- **de.jepfa.yapm.debug_202006.apk/removeAndroidSecretKey** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/21_removeAndroidSecretKey_adjudication.json`
    > No source-level cause for the reported KeyStoreSpec order violation is established: the receiver's binding to the governed `java.security.KeyStore` type is unresolved, and `deleteEntry` is outside the
  - `adjudication:the governed receiver and consequently the relevant keystorespec event trace are not established: the supplied source ev` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/21_removeAndroidSecretKey_adjudication.json`
    > A sequence edit cannot safely be generated without knowing whether the tracked object is governed by KeyStoreSpec.
  - `adjudication:the source rule does not model <x> and the supplied evidence does not establish how the reporting detector treats that c` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/21_removeAndroidSecretKey_adjudication.json`
    > The reported invalid-sequence cause cannot be derived from the declared protocol and reviewed source alone.
- **de.jepfa.yapm.debug_202006.apk/encrypt** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/22_encrypt_adjudication.json`
    > No source-level cause for the reported required key-provenance predicate is confirmed: the key is received through secretKeyHolder and its producer or predicate propagation is not established.
  - `adjudication:key_provenance_cause_unconfirmed` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/22_encrypt_adjudication.json`
    > The supplied source establishes that the parameter-derived secretKeyHolder.secretKey reaches Cipher.init, but does not establish whether its provisioning path satisfies the required generated-key pred
  - `adjudication:key_provisioning_edit_target_unresolved` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/22_encrypt_adjudication.json`
    > The source that creates, restores, imports, or otherwise provisions secretKeyHolder.secretKey is not identified in the packet. Therefore no safe source location or key-lifecycle change can be written.
- **de.jepfa.yapm.debug_202006.apk/<init>** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/2__init__adjudication.json`
    > No source-level cause of the reported UnsatisfiedConstraint is confirmed. The bytecode establishes the SecretKeySpec constructor event, but the rule's required preparedKeyMaterial/randomized condition
  - `adjudication:the required <path> predicate and the rendered key.getencoded diagnostic's mapping to that predicate are not established` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/2__init__adjudication.json`
    > The bytecode confirms the governed constructor call but not the rule requirement implicated by the reported message. A dependency update cannot be justified as a repair on the present evidence.
  - `adjudication:neither exact artifact ownership nor an authoritative <path> remediation is established` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/2__init__adjudication.json`
    > The graph identifies Tink 1.8.0 only as a likely transitive carrier through AndroidX Security. No advisory, release note, or fix commit identifies a later version or replacement for this condition, so
- **de.jepfa.yapm.debug_202006.apk/generateSubKeys** ended at `adjudication`
  - `adjudication:the reported order violation has no source-level repair target: the bounded method lacks the factory implementation need` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/3_generateSubKeys_adjudication.json`
    > No application or dependency edit can be safely written from this finding. The missing factory history prevents confirmation of the reported order violation; this is not evidence that the factory even
  - `adjudication:no authoritative source in the packet establishes that tink <n>.<n>.<n> is defective for this finding or names a fixed t` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/3_generateSubKeys_adjudication.json`
    > A dependency upgrade would be speculative. The reported owning coordinate is only a likely transitive mapping through `androidx.security:security-crypto`, and an upgrade of either coordinate is not su
- **de.jepfa.yapm.debug_202006.apk/<init>** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/4__init__adjudication.json`
    > No source-level violation of the reported required-predicate condition is confirmed: the constructor's byte-array argument has unestablished preparedKeyMaterial/randomized provenance, while the render
  - `adjudication:the required preparedkeymaterial-or-randomized predicate for the constructor byte array is not established and the detec` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/4__init__adjudication.json`
    > The reported constraint violation is not established by the supplied source/bytecode evidence; the key-material provenance and detector-predicate semantics are missing.
  - `adjudication:the reported class is absent from repository source and its artifact owner is only likely rather than established. there` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/4__init__adjudication.json`
    > The packet does not conclusively connect the shipped InsecureNonceAesGcmJce bytecode to a particular resolved artifact/version.
  - `adjudication:no authoritative upstream source in the packet establishes that the likely tink version has this defect or that a later` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/4__init__adjudication.json`
    > Dependency remediation requires authoritative affected/fixed-version evidence, not only a likely transitive dependency path.
- **de.jepfa.yapm.debug_202006.apk/compute** ended at `adjudication`
  - `adjudication:no source-level or dependency edit is justified: the documented partial-program false-positive shape applies so there is` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/5_compute_adjudication.json`
    > The source needed to establish the helper's modeled Cipher.getInstance event and alias to the receiver is absent. More importantly, the available evidence matches the rule's documented partial-view fa
  - `adjudication:the exact dependency artifact owning the reported class and a version-specific upstream <path> relationship are unresolv` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/5_compute_adjudication.json`
    > The evidence identifies only a transitive Tink candidate beneath androidx.security:security-crypto, not verified class ownership or an authoritative fixed version. An upgrade or transitive constraint 
- **de.jepfa.yapm.debug_202006.apk/encryptDeterministically** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/6_encryptDeterministically_adjudication.json`
    > No source-level cause is confirmed. The observed third-party AesSiv method constructs SecretKeySpec from aesCtrKey, but the material's provenance is unavailable and the rendered Key.getEncoded() condi
  - `adjudication:the reported provenance violation is unconfirmed: the packet lacks aessiv.aesctrkey <path> evidence and lacks semantics` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/6_encryptDeterministically_adjudication.json`
    > A safe change cannot be selected until the reported predicate is attributable to a confirmed source-level cause rather than an unmodelled provenance path.
  - `adjudication:no authority-supported dependency target exists. tink-android is transitive through androidx.security:security-crypto bu` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/6_encryptDeterministically_adjudication.json`
    > A dependency change cannot be written safely: forcing a standalone transitive tink-android version is prohibited, and no supported version of the declared parent has been identified.
- **de.jepfa.yapm.debug_202006.apk/encryptDeterministically** ended at `adjudication`
  - `adjudication:the reported <x> predicate cannot be established or refuted from the supplied library bytecode: <x> and the analyzer's p` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/7_encryptDeterministically_adjudication.json`
    > A dependency update cannot be generated as a remediation for an unconfirmed required-predicate violation.
  - `adjudication:no supported dependency remediation target is identified. the exact artifact carrying the shipped class is unproven and` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/7_encryptDeterministically_adjudication.json`
    > A supported change would need an authoritative upstream fix and a resolved owning artifact; if Tink remains transitive, any upgrade must be through its direct parent rather than an independent Tink co
- **de.jepfa.yapm.debug_202006.apk/encryptDeterministically** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/8_encryptDeterministically_adjudication.json`
    > The specific reported required predicate is not established: the packet proves local IvParameterSpec construction and use at Cipher.init, but does not prove that this exact value was previously report
  - `adjudication:the reported junction condition and an upstream remediated dependency version are both unestablished. <id> does not esta` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/8_encryptDeterministically_adjudication.json`
    > A build, unit tests, compilation of androidTest sources, and a source-level predicate recheck cannot establish an upstream vulnerability/fix range or reconstruct the detector's prior-origin associatio
- **de.jepfa.yapm.debug_202006.apk/encryptDeterministically** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/9_encryptDeterministically_adjudication.json`
    > No source-level cause is confirmed for the reported required-predicate condition: aesCtrKey reaches the AES SecretKeySpec passed to Cipher.init, but its CrySL predicate-producing provenance is not est
  - `adjudication:the reported unsatisfiedconstraint is a key-provenance requirement but the packet does not establish whether aesctrkey w` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/9_encryptDeterministically_adjudication.json`
    > The predicate whose failure is reported cannot be confirmed or disproved from the supplied bytecode and rule evidence, so no remedial change can be selected safely.
  - `adjudication:no source for com.google.crypto.tink.subtle.aessiv is present in the packet only bounded apk bytecode for the method is` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/9_encryptDeterministically_adjudication.json`
    > There is no editable implementation source from which to generate and validate a code-level repair, including the aesCtrKey producer and relevant constructor or field initialization.
  - `adjudication:the graph confirms a transitive tink-android:<n>.<n>.<n> entry through androidx.security:security-crypto but the exact a` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/9_encryptDeterministically_adjudication.json`
    > The candidate dependency target cannot be changed safely because package ownership is inferred rather than established.

## New failure signatures

- `adjudication:documented_false_positive_no_safe_edit` — 1 run(s)
- `adjudication:key_provenance_cause_unconfirmed` — 1 run(s)
- `adjudication:key_provisioning_edit_target_unresolved` — 1 run(s)
- `adjudication:neither exact artifact ownership nor an authoritative <path> remediation is established` — 1 run(s)
- `adjudication:neither the reported class's owning artifact nor an authoritative fixed dependency version is established. the available` — 1 run(s)
- `adjudication:no authoritative advisory changelog or upstream fix identifies com.google.crypto.tink:tink-android:<n>.<n>.<n> as defect` — 1 run(s)
- `adjudication:no authoritative dependency remediation establishes that com.google.crypto.tink:tink-android <n>.<n>.<n> has the alleged` — 1 run(s)
- `adjudication:no authoritative source in the packet establishes that tink <n>.<n>.<n> is defective for this finding or names a fixed t` — 1 run(s)
- `adjudication:no authoritative upstream remediation target is established for the likely third-party carrier` — 1 run(s)
- `adjudication:no authoritative upstream source in the packet establishes that the likely tink version has this defect or that a later` — 1 run(s)
- `adjudication:no authority-supported dependency target exists. tink-android is transitive through androidx.security:security-crypto bu` — 1 run(s)
- `adjudication:no editable source target or uniquely resolved owning <path> is established for the reported apk class` — 1 run(s)
- `adjudication:no editable source target resolved artifact carrier declared dependency location or authority-backed fixed version is su` — 1 run(s)
- `adjudication:no fixed tink release or compatible androidx.security:security-crypto parent release is identified and the examined buil` — 1 run(s)
- `adjudication:no repository or external evidence establishes that the candidate transitive tink version is defective for a <path> secu` — 1 run(s)
- `adjudication:no source for com.google.crypto.tink.subtle.aessiv is present in the packet only bounded apk bytecode for the method is` — 1 run(s)
- `adjudication:no source-level or dependency edit is justified: the documented partial-program false-positive shape applies so there is` — 1 run(s)
- `adjudication:no supported dependency remediation target is identified. the exact artifact carrying the shipped class is unproven and` — 1 run(s)
- `adjudication:resolve whether the factory load and getentry expressions bind to the java.security.keystore methods governed by keystor` — 1 run(s)
- `adjudication:the exact dependency artifact owning the reported class and a version-specific upstream <path> relationship are unresolv` — 1 run(s)
- `adjudication:the governed receiver and consequently the relevant keystorespec event trace are not established: the supplied source ev` — 1 run(s)
- `adjudication:the graph confirms a transitive tink-android:<n>.<n>.<n> entry through androidx.security:security-crypto but the exact a` — 1 run(s)
- `adjudication:the matched documented false-positive shape makes a generated remediation unsafe: the rule's randomized iv predicate is` — 1 run(s)
- `adjudication:the packet supplies apk bytecode but no source file for the reported class from which an implementation change can be wr` — 1 run(s)
- `adjudication:the reported <x> predicate cannot be established or refuted from the supplied library bytecode: <x> and the analyzer's p` — 1 run(s)
- `adjudication:the reported class is absent from repository source and its artifact owner is only likely rather than established. there` — 1 run(s)
- `adjudication:the reported class is present in the apk but its ownership by tink-android:<n>.<n>.<n> is only inferred the direct decla` — 1 run(s)
- `adjudication:the reported junction condition and an upstream remediated dependency version are both unestablished. <id> does not esta` — 1 run(s)
- `adjudication:the reported order violation has no source-level repair target: the bounded method lacks the factory implementation need` — 1 run(s)
- `adjudication:the reported order violation is not established for a single cipher object. the required threadlocal factory object-life` — 1 run(s)
- `adjudication:the reported provenance failure is not established: aesctrkey's initialization and any <path> fact are outside the suppl` — 1 run(s)
- `adjudication:the reported provenance violation is unconfirmed: the packet lacks aessiv.aesctrkey <path> evidence and lacks semantics` — 1 run(s)
- `adjudication:the reported randomized src failure is not established from the supplied bytecode: the iv array is an incoming parameter` — 1 run(s)
- `adjudication:the reported randomized src predicate cannot be confirmed or refuted from the supplied bytecode because v<n> enters decr` — 1 run(s)
- `adjudication:the reported required generated-key predicate is not established or disproved for the aesctrkey-derived secretkeyspec. t` — 1 run(s)
- `adjudication:the reported unsatisfiedconstraint is a key-provenance requirement but the packet does not establish whether aesctrkey w` — 1 run(s)
- `adjudication:the required <path> predicate and the rendered key.getencoded diagnostic's mapping to that predicate are not established` — 1 run(s)
- `adjudication:the required preparedkeymaterial-or-randomized predicate for the constructor byte array is not established and the detec` — 1 run(s)
- `adjudication:the source does not establish either that every encrypted.iv reaching decryptdata is randomized or that the detector's u` — 1 run(s)
- `adjudication:the source does not establish whether the secretkeyholder.secretkey reaching cipher.init lacks the required provenance p` — 1 run(s)
- `adjudication:the source rule does not model <x> and the supplied evidence does not establish how the reporting detector treats that c` — 1 run(s)

## Recurring across runs

- `adjudication:cause_unknown` — 23 run(s)
- `adjudication:no_safe_fix` — 8 run(s)

## Reappeared after being absent

- `adjudication:no_safe_fix` — 8 run(s)

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 23 | 0 | 15.8 | 0 | 0 |
| adjudication.correction | 1 | 0 | 0.2 | 0 | 0 |
| evidence_extraction | 30 | 0 | 28.5 | 0 | 0 |
| external_research.research | 23 | 0 | 27.4 | 0 | 0 |
| external_research.synthesis | 23 | 0 | 12.2 | 0 | 0 |
| issue_presentation | 9 | 0 | 1.2 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
