<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `seal`

**Project:** `io.github.thatsfguy.meshcore.native.debug_1.apk`  
**Class:** `io.github.thatsfguy.meshcore.android.storage.KeystoreSecretVault`  
**Specification:** `CipherSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

no generator of the key given to Cipher.init was observed

## Confirmed cause

The KeyGenerator retry loop can initialize the same generator more than once, contrary to KeyGeneratorSpec's Get, optional single Init, then GenKey order; the joint detector reports a nonaccepting sequence (C3, C5; SRC-001, SPEC-002). The separate Cipher key-producer diagnostic remains unresolved: absence of an observed producer does not establish a defective key (C2).

## Confirmed facts

- seal uses AES/GCM/NoPadding and checks the returned IV is 12 bytes before finalizing encryption.
- The runtime monitor reported that it did not observe an admitted key producer at the Cipher.init site in two runs; that observation alone does not establish that the key was not generated.
- getOrCreateKey first attempts to retrieve a SecretKey and otherwise tries to generate one using progressively relaxed Android Keystore specifications.
- The supplied test substitutes a marker-prefix WorkingVault and an error-throwing DeadVault; it does not exercise the production vault's cryptography.
- An exception in a generation tier can cause the loop to attempt another initialization on the same KeyGenerator.

## Unsupported hypotheses

None reported.

## Missing evidence

- What is the origin of an existing SecretKey retrieved under the Keystore alias, and how is the CrySL generated-key predicate established for the retrieved object?
- Which key branch and KeyGenerator event sequence occurred in the reported runs, including any exceptional initialization attempts?
- What literal value does the platform definition of KeyProperties.KEY_ALGORITHM_AES provide?
- How does the installed KeyGenerator rule evaluate parameter-spec initialization and exceptional calls?
- Does the selected Android provider produce nonrepeating IVs for the same key across the relevant encryption lifecycle?
- Which cross-rule evidence establishes preparedGCM for the IV reconstructed during unseal?

## Predicate assessment

### `The seal Cipher is obtained, initialized, and finalized in the required one-shot order.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001, SEQ-001. The same local Cipher is created, initialized for encryption, and passed plaintext to doFinal.

### `The seal transformation uses an allowed AES mode and padding.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. TRANSFORM is AES/GCM/NoPadding.

### `The Cipher operation mode is allowed.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. seal uses ENCRYPT_MODE.

### `The key supplied to seal satisfies the rule's generated-key predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SPEC-002, RUN-001, SUP-001. A newly created key comes from KeyGenerator.generateKey, but the other branch retrieves a SecretKey from the Android Keystore. The origin and CrySL predicate status of a retrieved key are not established. The runtime monitor's failure to observe a producer does not establish a defective key.

### `Each encryption uses a nonce that is not reused with the same key.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-002. seal creates and initializes a new Cipher, reads its provider-supplied IV, checks that it is 12 bytes, and stores it. The supplied evidence does not establish uniqueness across encryptions.

### `Each seal call uses a newly obtained and initialized Cipher rather than reusing initialized Cipher state.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. Cipher.getInstance and init are local to seal and precede doFinal.

### `The selected encryption mode provides authentication and the paired decryption verifies the tag.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The code selects GCM and unseal uses GCMParameterSpec and doFinal. This establishes the configured AEAD mechanism, not successful execution on a particular device.

### `The plaintext passed to doFinal satisfies the rule's un-MACed plaintext predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-002, SRC-004, SPEC-001. The supplied source does not establish the applicable cross-rule predicate for every caller's plaintext.

### `The GCM parameter object used by unseal satisfies the rule's preparedGCM predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. unseal constructs the parameter object from the IV read from the sealed blob, but the supplied rules do not establish the predicate producer.

### `The KeyGenerator call sequence follows Get, at most one Init, then GenKey.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-002, SUP-001, SUP-002. The same generator is initialized inside a retry loop. Exceptions can lead to another initialization attempt, but the supplied evidence does not establish the executed generator event sequence or how the rule treats exceptional calls.

### `The KeyGenerator algorithm argument is in the rule's allowlist.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-002. The argument is KeyProperties.KEY_ALGORITHM_AES, whose platform definition and literal value are not supplied.

### `The configured AES key size is an allowed size.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-002. The Android KeyGenParameterSpec builder sets 256 bits. The rule's treatment of its keysize variable for parameter-spec initialization is separately unspecified.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Preserve the existing Keystore alias, key retrieval, fallback tier order, AES parameters, and sealed-blob format. Use a separate KeyGenerator for each generation attempt.

- The runtime monitor reported that it did not observe an admitted key producer at the Cipher.init site in two runs; that observation alone does not establish that the key was not generated.
- getOrCreateKey first attempts to retrieve a SecretKey and otherwise tries to generate one using progressively relaxed Android Keystore specifications.
- The supplied test substitutes a marker-prefix WorkingVault and an error-throwing DeadVault; it does not exercise the production vault's cryptography.
- An exception in a generation tier can cause the loop to attempt another initialization on the same KeyGenerator.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C2, C3, C4, C5

**Strategy:** Preserve the existing Keystore alias, key retrieval, fallback tier order, AES parameters, and sealed-blob format. Use a separate KeyGenerator for each generation attempt.

## External sources

- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Cipher.crysl) — The rule declares SPEC javax.crypto.Cipher, the quoted init events, and the quoted generated-key predicate disjunction.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/crypto/Cipher.html) — Cipher supports encryption, decryption, wrapping and unwrapping; its documentation recommends explicit transformation components and describes GCM and AAD requirements.
- [official](https://docs.oracle.com/en/java/javase/26/security/java-cryptography-architecture-jca-reference-guide.html) — Algorithm parameters used for encryption can be retrieved, encoded, stored, and reconstructed for decryption.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/KeyGenerator.html) — KeyGenerator generates symmetric keys, and explicit initialization is recommended because provider defaults may differ or change.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/SecretKeySpec.html) — SecretKeySpec can be constructed from raw bytes without checking whether they form an appropriate key.
- [official](https://docs.oracle.com/javase/7/docs/api/javax/crypto/spec/GCMParameterSpec.html) — GCMParameterSpec is documented since Java 1.7.
- [official](https://docs.oracle.com/en/java/javase/24/docs/api/java.base/javax/crypto/Cipher.html) — The Java 24 Cipher documentation requires AES-GCM support with 128-bit keys.
- [official](https://kotlinlang.org/docs/packages.html) — The supplied imports are insufficient to determine the declaring type or value of TRANSFORM.
