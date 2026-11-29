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

The joint KeyGenerator finding reports a non-accepted sequence; the source reuses one KeyGenerator across fallback attempts, permitting repeated initialization contrary to the rule's Get, optional Init, GenKey order. The precise exceptional trace is not supplied. For the Cipher finding, the monitor's missing-producer report does not establish that the key loaded from Android Keystore has invalid provenance. [C3, C4, SRC-001, SPEC-002, SUP-001]

## Confirmed facts

- seal selects AES/GCM/NoPadding and creates a new Cipher for each invocation.
- The AES-GCM design supplies authentication: the documented AEAD behavior appends an authentication tag on encryption and verifies it on decryption. This does not establish that any particular operation succeeded.
- The creation path configures a 256-bit GCM key and tries progressively relaxed Android Keystore parameter tiers; it throws if all attempts fail.
- The runtime monitor reported no observed admitted key producer at the encryption initialization in two runs; that observation does not itself establish the key's actual origin.
- unseal rejects blobs of 29 bytes or fewer and requires the encoded IV length to equal 12 bytes.
- SecretsRepository reports failure rather than writing a secret to preferences when sealing throws; DatabaseKey instead returns null and documents a plaintext-database fallback.

## Unsupported hypotheses

None reported.

## Missing evidence

- What is the actual origin of each key loaded from the Keystore alias, including keys created in earlier processes or versions?
- Which return branch supplied the key at each reported Cipher.init call?
- What nonce-generation and uniqueness guarantees does the deployed Android cipher provider provide for this initialization form?
- How do the applicable rule semantics handle an unbound GCM parameter and KeyGenerator calls on exceptional retry paths?
- What literal value does the deployed platform expose for KeyProperties.KEY_ALGORITHM_AES?

## Predicate assessment

### `The encryption cipher follows the required Get, Init, and one-shot DoFinal order.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. On the normal path, seal creates one Cipher, initializes that instance for encryption, and calls doFinal with plaintext on the same instance.

### `The cipher transformation uses an allowed AES mode and padding.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. TRANSFORM is AES/GCM/NoPadding, which matches the stated AES mode and padding policy.

### `The cipher initialization uses an allowed operation mode.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. seal initializes with Cipher.ENCRYPT_MODE.

### `The key supplied to Cipher.init has an accepted generated-key provenance.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SPEC-002, RUN-001, SUP-001. The creation branch generates a key with KeyGenerator, but another branch returns a key loaded from Android Keystore. The supplied evidence does not establish the origin of every loaded key or the generatedKey predicate for the returned object. The monitor's failure to observe a producer is not proof of defective key material.

### `The GCM initialization satisfies the applicable prepared-parameter requirement.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. Encryption uses the two-argument init overload and supplies no parameter spec. The supplied rule description does not settle how its preparedGCM condition applies when that parameter variable is unbound.

### `Each encryption uses a fresh GCM nonce with its key.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. Each seal call creates and initializes a new Cipher and reads its IV, but no supplied provider contract or nonce measurement establishes uniqueness across encryptions.

### `The plaintext passed to doFinal qualifies as un-MACed under the Cipher rule.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-002, SRC-004, SPEC-001. The method accepts caller-provided bytes, and their complete provenance and CrySL predicate state are not established for all calls.

### `The KeyGenerator follows Get, at most one Init, and GenKey on each governed trace.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-002, SUP-001. A successful first attempt has that source order. The same generator is reused across fallback tiers after caught failures, and the evidence does not settle the actual per-object retry trace or treatment of exceptional calls.

### `The KeyGenerator algorithm argument is in the rule's allowlist.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-002. The argument is KeyProperties.KEY_ALGORITHM_AES, but its literal platform value is not included in the supplied evidence.

### `The KeyGenerator AES key-size constraint is satisfied.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-002. The Android key-generation parameter builder specifies 256 bits. The supplied KeyGenerator rule does not settle how its keysize implication is evaluated for parameter-spec initialization, which does not bind the rule's integer keysize variable.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Preserve the existing Keystore alias, fallback-tier parameters, loaded-key path, and sealed-value format. Use a separate KeyGenerator for each creation attempt; do not rotate existing keys or supply the encryption IV.

- The creation path configures a 256-bit GCM key and tries progressively relaxed Android Keystore parameter tiers; it throws if all attempts fail.
- The runtime monitor reported no observed admitted key producer at the encryption initialization in two runs; that observation does not itself establish the key's actual origin.
- SecretsRepository reports failure rather than writing a secret to preferences when sealing throws; DatabaseKey instead returns null and documents a plaintext-database fallback.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C3, C4, C6

**Strategy:** Preserve the existing Keystore alias, fallback-tier parameters, loaded-key path, and sealed-value format. Use a separate KeyGenerator for each creation attempt; do not rotate existing keys or supply the encryption IV.

## External sources

- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Cipher.crysl) — The rule declares SPEC javax.crypto.Cipher, the quoted init events, and the quoted generated-key predicate disjunction.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/crypto/Cipher.html) — Cipher supports encryption, decryption, wrapping and unwrapping; its documentation recommends explicit transformation components and describes GCM and AAD requirements.
- [official](https://docs.oracle.com/en/java/javase/26/security/java-cryptography-architecture-jca-reference-guide.html) — Algorithm parameters used for encryption can be retrieved, encoded, stored, and reconstructed for decryption.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/KeyGenerator.html) — KeyGenerator generates symmetric keys, and explicit initialization is recommended because provider defaults may differ or change.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/SecretKeySpec.html) — SecretKeySpec can be constructed from raw bytes without checking whether they form an appropriate key.
- [official](https://docs.oracle.com/javase/7/docs/api/javax/crypto/spec/GCMParameterSpec.html) — GCMParameterSpec is documented since Java 1.7.
- [official](https://docs.oracle.com/en/java/javase/24/docs/api/java.base/javax/crypto/Cipher.html) — The Java 24 Cipher documentation requires AES-GCM support with 128-bit keys.
- [official](https://kotlinlang.org/docs/packages.html?utm_source=openai) — An unqualified Kotlin name can refer to a declaration in an accessible scope; the import list alone does not determine its value.
- [official](https://developer.android.com/reference/javax/crypto/Cipher?utm_source=openai) — Cipher.getInstance accepts a transformation string, generally in algorithm/mode/padding or algorithm form.
