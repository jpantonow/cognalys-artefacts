# Retrospective: run

## Funnel

| Stage | Findings |
|---|---|
| analysed | 11 |
| cause_confirmed | 4 |
| generation_supported | 2 |
| plan_valid | 2 |
| generated | 2 |
| build_passed | 2 |
| published | 0 |

## Coverage

Denominator: 11 finding(s) attributed to this run.

| Measure | Count | Rate |
|---|---|---|
| proposals (a patch exists) | 2 | 18% |
| abstentions | 9 | 82% |
| published | 0 | 0% |

Actions taken: `abstain` 9, `repair_for_review` 2

Avoidable abstention: **unmeasured** — evals/ground_truth.csv carries no reviewer labels, so whether an abstention was avoidable is unmeasured. This is not a count of zero.

## Where each finding stopped

- **de.jepfa.yapm.debug_202006.apk/encrypt** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/10_encrypt_adjudication.json`
    > No source-level cause for the reported missing generated-key predicate is confirmed: the governed Cipher.init key is secretKeyHolder.secretKey, but the packet does not establish that key's constructio
  - `adjudication:key_provenance_source_missing` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/10_encrypt_adjudication.json`
    > The packet does not include the SecretKeyHolder.secretKey construction path or a predicate-producing flow to the Cipher.init key argument. Consequently, no compliant key-handling edit can be written w
- **de.jepfa.yapm.debug_202006.apk/getAndroidSecretKey** ended at `validated`
- **de.jepfa.yapm.debug_202006.apk/decryptData** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/6_decryptData_adjudication.json`
    > No source-level cause for the reported required_predicate is confirmed: the reviewed constructor receives encrypted.iv, while the supplied source and two-run observation do not prove either randomized
  - `adjudication:the required randomized src predicate is neither established nor disproved for encrypted.iv. consequently there is no co` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/6_decryptData_adjudication.json`
    > The patch cannot be written safely from the reviewed source because the claimed failure may be a rule-provenance limitation rather than an insecure IV producer.
- **de.jepfa.yapm.debug_202006.apk/decryptData** ended at `adjudication`
  - `adjudication:no_safe_fix` — open `error_solutions/evidence_reviews/de.jepfa.yapm.debug_202006.apk/7_decryptData_evidence.json`
    > Matched documented false-positive shape: an IV-bearing AlgorithmParameterSpec is reconstructed from ciphertext-carried encrypted.iv and supplied solely to Cipher.init in DECRYPT_MODE. This is necessar
- **de.jepfa.yapm.debug_202006.apk/decryptData** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/8_decryptData_adjudication.json`
    > No source-level cause is confirmed. The evidence confirms that decryptData passes secretKeyHolder.secretKey to Cipher.init, while the required generated-key provenance for that value is unestablished 
  - `adjudication:the key producer and its predicate-producing dataflow to secretkeyholder.secretkey are not established so a compliant so` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/8_decryptData_adjudication.json`
    > The reported condition concerns key provenance, but the bounded evidence identifies only the consuming expression at Cipher.init. It does not establish whether the key originates from a recognized gen
- **de.jepfa.yapm.debug_202006.apk/removeAndroidSecretKey** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/9_removeAndroidSecretKey_adjudication.json`
    > No source-level cause is confirmed for the reported order violation: the receiver's binding to the governed java.security.KeyStore API is unresolved, and the supplied KeyStoreSpec does not define how 
  - `adjudication:the source does not establish that the keystore factory call and receiver are java.security.keystore the api governed by` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/9_removeAndroidSecretKey_adjudication.json`
    > A safe edit cannot be selected until the governed API binding is resolved.
  - `adjudication:the order-rule treatment of deleteentry is not established` — open `error_solutions/v2_artifacts/de.jepfa.yapm.debug_202006.apk/9_removeAndroidSecretKey_adjudication.json`
    > The candidate causal operation is not modeled by the supplied protocol, and the source does not establish whether the reporting detector treats it as an order violation or ignores it.
- **io.treehouses.remote_6098.apk/encrypt** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/io.treehouses.remote_6098.apk/3_encrypt_adjudication.json`
    > No source-level cause for the reported `UnsatisfiedConstraint` is confirmed. The governed `IvParameterSpec(iv)` call is present, but the supplied rule does not define how its `offset` and `len` constr
  - `adjudication:the reported constraint violation is not source-established: the relevant one-argument constructor binds only <x> while` — open `error_solutions/v2_artifacts/io.treehouses.remote_6098.apk/3_encrypt_adjudication.json`
    > Obtain authoritative detector/rule semantics before generating a source change; a build, unit tests, or a source-level predicate recheck cannot determine these semantics.
- **io.treehouses.remote_6098.apk/encrypt** ended at `adjudication`
  - `adjudication:cause_unknown` — open `error_solutions/v2_artifacts/io.treehouses.remote_6098.apk/4_encrypt_adjudication.json`
    > No source-level cause is confirmed. The target has the permitted two-argument AES SecretKeySpec construction with a 16-byte non-String key, while the governing rule's required provenance condition is 
- **org.fedorahosted.freeotp_48.apk/decrypt** ended at `adjudication`
  - `adjudication:no_safe_fix` — open `error_solutions/evidence_reviews/org.fedorahosted.freeotp_48.apk/0_decrypt_evidence.json`
    > The reported constraint is a documented rule-policy/API-name mismatch: the source requests GCM at the governed AlgorithmParameters.getInstance call, while the rule's fixed allow-list omits GCM despite
- **org.fedorahosted.freeotp_48.apk/encrypt** ended at `adjudication`
  - `adjudication:cause_inferred` — open `error_solutions/v2_artifacts/org.fedorahosted.freeotp_48.apk/1_encrypt_adjudication.json`
    > The resolved Cipher.init(Cipher.ENCRYPT_MODE, key) receives EncryptedKey.encrypt's caller-supplied key parameter. The detector reported that this value lacks a CipherSpec-admitted key-origin predicate
  - `adjudication:the actual provenance failure and the appropriate remediation location are not established: the generic encrypt method o` — open `error_solutions/v2_artifacts/org.fedorahosted.freeotp_48.apk/1_encrypt_adjudication.json`
    > Obtain the applicable CrySL predicate-producer definitions and inter-rule trace for every reachable key-input path before selecting a source change. A source-level predicate recheck after an arbitrary
- **systems.sieber.droid_scep_7.apk/CertReq** ended at `validated`

## New failure signatures

- `adjudication:key_provenance_source_missing` — 1 run(s)
- `adjudication:the actual provenance failure and the appropriate remediation location are not established: the generic encrypt method o` — 1 run(s)
- `adjudication:the key producer and its predicate-producing dataflow to secretkeyholder.secretkey are not established so a compliant so` — 1 run(s)
- `adjudication:the order-rule treatment of deleteentry is not established` — 1 run(s)
- `adjudication:the reported constraint violation is not source-established: the relevant one-argument constructor binds only <x> while` — 1 run(s)
- `adjudication:the required randomized src predicate is neither established nor disproved for encrypted.iv. consequently there is no co` — 1 run(s)
- `adjudication:the source does not establish that the keystore factory call and receiver are java.security.keystore the api governed by` — 1 run(s)

## Recurring across runs

- `adjudication:cause_unknown` — 25 run(s)
- `adjudication:no_safe_fix` — 11 run(s)
- `adjudication:cause_inferred` — 5 run(s)

## Reappeared after being absent

- `adjudication:cause_inferred` — 5 run(s)
- `adjudication:cause_unknown` — 25 run(s)
- `adjudication:no_safe_fix` — 11 run(s)

## No longer seen when the same finding ran again

- io.treehouses.remote_6098.apk/encrypt: `adjudication:changing encryption to use a separately generated iv may require changing the salt-prefixed ciphertext representation an` (last in run2; now ends at `adjudication`)
- io.treehouses.remote_6098.apk/encrypt: `adjudication:the source does not establish that the digest-derived iv lacks randomized iv nor does it establish how the rule's unboun` (last in run2; now ends at `adjudication`)
- io.treehouses.remote_6098.apk/encrypt: `adjudication:the reported generic unsatisfiedconstraint cannot be tied to a source-level failed rule condition. the aes allow-list an` (last in run2; now ends at `adjudication`)
- org.fedorahosted.freeotp_48.apk/decrypt: `adjudication:no application-source edit is justified for the reported constraint: forcing an allow-listed name would require a <path>` (last in run2; now ends at `adjudication`)
- org.fedorahosted.freeotp_48.apk/encrypt: `adjudication:cause_unknown` (last in run2; now ends at `adjudication`)
- org.fedorahosted.freeotp_48.apk/encrypt: `adjudication:the supplied source and rendered report establish an unproven crysl predicate but do not establish whether the actual ke` (last in run2; now ends at `adjudication`)
- systems.sieber.droid_scep_7.apk/CertReq: `generation:semantic:caller_supplied_value_overridden` (last in subset_gates; now ends at `validated`)

## Stage history of findings run before

- io.treehouses.remote_6098.apk/encrypt: adjudication → adjudication → adjudication → adjudication → adjudication
- io.treehouses.remote_6098.apk/encrypt: adjudication → adjudication → adjudication → adjudication → adjudication
- org.fedorahosted.freeotp_48.apk/decrypt: adjudication → adjudication → adjudication → adjudication → adjudication → adjudication
- org.fedorahosted.freeotp_48.apk/encrypt: adjudication → adjudication → adjudication → adjudication → adjudication
- systems.sieber.droid_scep_7.apk/CertReq: validated → adjudication → generation → validated → generation → validated

## Model calls

| Stage | Calls | Cache hits | Minutes | Hung | Failed |
|---|---|---|---|---|---|
| adjudication | 11 | 0 | 7.5 | 0 | 0 |
| adjudication.correction | 1 | 0 | 0.4 | 0 | 0 |
| code_generation.coordinated_file | 7 | 0 | 4.2 | 0 | 0 |
| evidence_extraction | 13 | 0 | 13.0 | 0 | 0 |
| external_research.research | 22 | 13 | 7.7 | 0 | 0 |
| external_research.synthesis | 22 | 13 | 3.4 | 0 | 0 |
| issue_presentation | 2 | 0 | 0.4 | 0 | 0 |
| patch_planning | 2 | 0 | 0.7 | 0 | 0 |
| pr_generation.maintainer_summary | 2 | 0 | 0.3 | 0 | 0 |
| validation_fix.compiler_repair | 1 | 0 | 0.1 | 0 | 0 |

---

Signatures come from deterministic rules over this run's artifacts. A pipeline change is working when its signature stops appearing for the findings it targeted.
