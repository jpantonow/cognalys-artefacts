<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `decryptData`

**Project:** `de.jepfa.yapm.debug_202006.apk`  
**Class:** `de.jepfa.yapm.service.secret.SecretService`  
**Specification:** `IvChainJunctionSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_CAUSE_ONLY_NO_SAFE_FIX`

## Interpretation

Repository behavior and a root cause were confirmed, but the detector violation itself remains unconfirmed or unknown. No safe automatic code change is authorized.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `not_confirmed`
- **Runtime security impact:** `non_security`
- **Scope:** `complete`
- **Generation:** `blocked`
- **Publication:** `eligible_after_validation`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the AlgorithmParameterSpec given to Cipher.init was already reported where it was constructed

## Confirmed cause

Matched documented false-positive shape: an IV-bearing AlgorithmParameterSpec is reconstructed from ciphertext-carried encrypted.iv and supplied solely to Cipher.init in DECRYPT_MODE. This is necessary decryption parameter recovery, not reuse of an IV, nonce, or counter by an encryption operation (CLM-001, CLM-002, CLM-003).

## Confirmed facts

- decryptData contains two parameterized Cipher initialization branches, and both initialize Cipher in DECRYPT_MODE rather than ENCRYPT_MODE.
- The GCM branch uses GCMParameterSpec(128, encrypted.iv), while the alternate branch uses IvParameterSpec(encrypted.iv).
- The source preserves an encryption IV in Encrypted.iv and serializes that field with the encrypted record, allowing reconstructed records to provide IV bytes to decryption.
- The possible source-level transformation strings declared by CipherAlgorithm are AES/GCM/NoPadding, BLOWFISH/CBC/PKCS5Padding, and ChaCha20/Poly1305/NoPadding.
- AES/GCM/NoPadding reached the governed call at SecretService.kt:495 in each of the two recorded application runs.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether either parameter-spec construction was actually previously reported by the detector, as distinct from merely being constructed in source.
- Which provider executes each source-level transformation and whether every selected provider accepts the supplied parameter-spec type.
- Whether the target Cipher.init calls succeed and reach cipher.doFinal for the relevant inputs.
- Whether any two successful encryptions share an effective key and identical or overlapping IV, nonce, or counter-block ranges.
- Whether the runtime GCM measurement corresponds to parameter bytes with required uniqueness across executions; the measurement does not record byte fingerprints or key identity.

## Predicate assessment

### `The GCM decryption branch constructs a GCMParameterSpec from encrypted.iv and supplies that object to Cipher.init in DECRYPT_MODE.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, WEB-002, WEB-003. decryptData assigns encrypted.iv to encryptionIv, constructs GCMParameterSpec(128, encryptionIv) when gcmSupport is true, and passes spec as the third argument to cipher.init(Cipher.DECRYPT_MODE, secretKeyHolder.secretKey, spec).

### `The non-GCM decryption branch constructs an IvParameterSpec from encrypted.iv and supplies that object to Cipher.init in DECRYPT_MODE.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, WEB-002, WEB-004. When gcmSupport is false, decryptData constructs IvParameterSpec(encryptionIv), where encryptionIv is encrypted.iv, and passes ivParams to the three-argument DECRYPT_MODE Cipher.init call.

### `The parameter object supplied to each governed Cipher.init call has an established association with an earlier parameter-spec origin report.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source establishes construction-to-sink flows for spec and ivParams, but it does not establish that either construction was previously reported by the detector. The diagnostic report is informational only and cannot establish that predicate.

### `decryptData rejects empty encrypted records and cipher-algorithm mismatches before it constructs a parameter specification and performs parameterized Cipher initialization.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, CALLEE-001. The method returns FAILED_BYTE_ARRAY after encrypted.isEmpty() and after a mismatch between secretKeyHolder.cipherAlgorithm and encrypted.cipherAlgorithm. Both parameter-spec construction branches occur later in the method.

### `The actual Cipher provider accepts the supplied parameter-spec implementation for the effective transformation at each execution of decryptData.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-009, SPEC-001. The source chooses a transformation from encrypted.cipherAlgorithm and chooses GCMParameterSpec or IvParameterSpec based on secretKeyHolder.cipherAlgorithm.gcmSupport, but provider selection and acceptance are runtime matters. The method catches GeneralSecurityException, and no evidence establishes successful initialization for all possible inputs.

### `For every encryption under a given effective key, IV, nonce, or counter material satisfies the applicable transformation-specific uniqueness requirement.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-009, SPEC-001. The supplied source shows one encryption path that obtains cipher.iv after provider initialization and another that fills an IV with SecureRandom before encryption. It does not establish uniqueness across successful encryptions, threads, retries, process restarts, key lifetimes, or all providers and transformations; nor does it establish overlapping counter-block comparisons.

### `The IV retained in an Encrypted object is used to build the parameter specification during its decryption path.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SRC-014. encrypt returns Encrypted containing cipher.iv. decryptData reads encrypted.iv into encryptionIv and uses those bytes to construct either GCMParameterSpec or IvParameterSpec. Encrypted serialization and parsing respectively encode and decode its iv field.

### `The governed call measured at SecretService.kt:495 used the AES/GCM/NoPadding transformation in the recorded runs.` — confirmed (the requirement holds)

Evidence IDs: RUN-001. The runtime measurement records AES/GCM/NoPadding as the value that reached the governed call at SecretService.kt:495 in two application runs. This establishes the measured transformation value at that call in those runs only.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** No source change is warranted for this finding. Preserve the existing self-contained encrypted-record behavior: retain the IV with the ciphertext record and reconstruct the corresponding parameter specification only for Cipher.DECRYPT_MODE.

- decryptData contains two parameterized Cipher initialization branches, and both initialize Cipher in DECRYPT_MODE rather than ENCRYPT_MODE.
- The GCM branch uses GCMParameterSpec(128, encrypted.iv), while the alternate branch uses IvParameterSpec(encrypted.iv).
- The source preserves an encryption IV in Encrypted.iv and serializes that field with the encrypted record, allowing reconstructed records to provide IV bytes to decryption.
- AES/GCM/NoPadding reached the governed call at SecretService.kt:495 in each of the two recorded application runs.

## Forward compatibility

**Status:** `preserved`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-005

**Strategy:** No source change is warranted for this finding. Preserve the existing self-contained encrypted-record behavior: retain the IV with the ciphertext record and reconstruct the corresponding parameter specification only for Cipher.DECRYPT_MODE.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/spec/AlgorithmParameterSpec.html) — `AlgorithmParameterSpec` is a transparent marker interface for cryptographic parameter specifications and does not itself identify an IV, nonce, or counter.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Cipher.html) — The applicable documented call is `Cipher.init(int, Key, AlgorithmParameterSpec)`; GCM and ChaCha20-family uniqueness directions are mode-specific rather than semantics of the marker interface.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/GCMParameterSpec.html) — `GCMParameterSpec` represents GCM IV and tag-length parameters and is available since Java 7.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/IvParameterSpec.html) — `IvParameterSpec` specifies an IV and copies supplied bytes defensively.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/AlgorithmParameters.html) — `AlgorithmParameters` supports conversion between parameter specifications and encoded representations.
- [primary](https://cwe.mitre.org/data/definitions/323.html) — CWE-323 describes nonce reuse generally and gives generic data/control-flow static-analysis discussion, but publishes no requested API-specific matching rule.
- [primary](https://raw.githubusercontent.com/jenspfahl/ANOTHERpass/master/app/src/main/java/de/jepfa/yapm/model/encrypted/Encrypted.kt) — `encrypted.cipherAlgorithm.cipherName` resolves through `Encrypted.cipherAlgorithm: CipherAlgorithm`; `cipherName` is therefore declared on `CipherAlgorithm`.
- [primary](https://raw.githubusercontent.com/jenspfahl/ANOTHERpass/master/app/src/main/java/de/jepfa/yapm/model/secret/SecretKeyHolder.kt) — `secretKeyHolder.cipherAlgorithm.cipherName` resolves through `SecretKeyHolder.cipherAlgorithm: CipherAlgorithm`; `cipherName` is therefore declared on `CipherAlgorithm`.
- [primary](https://raw.githubusercontent.com/jenspfahl/ANOTHERpass/master/app/src/main/java/de/jepfa/yapm/model/encrypted/CipherAlgorithm.kt) — The possible `cipherName` values are `AES/GCM/NoPadding`, `BLOWFISH/CBC/PKCS5Padding`, and `ChaCha20/Poly1305/NoPadding`, with the enum-member mappings stated in the confirmed facts.
- [official](https://developer.android.com/reference/javax/crypto/Cipher) — `Cipher.getInstance(String transformation)` accepts documented transformation strings; the contract does not require a source-code literal argument.
