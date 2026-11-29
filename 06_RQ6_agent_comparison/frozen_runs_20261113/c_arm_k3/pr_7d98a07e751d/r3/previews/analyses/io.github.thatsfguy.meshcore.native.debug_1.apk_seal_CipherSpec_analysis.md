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

The joint KeyGenerator finding reports an unacceptable observed order. The source reuses one KeyGenerator after exceptions, allowing repeated initialization or generation on that object outside the rule's Get, optional Init, GenKey sequence. The exact reported retry events are not supplied. Separately, the Cipher finding's missing observed key producer does not establish a defective key or the provenance of a key loaded from the keystore. [SRC-001, SPEC-002, C2, C4]

## Confirmed facts

- The reported method uses AES/GCM/NoPadding and serializes the IV with the ciphertext.
- The runtime monitor reported that it did not observe an admitted key producer at the initialization call in two runs.
- On the key-creation path, the source configures AES-GCM-compatible parameters and requests a 256-bit key from the AndroidKeyStore KeyGenerator.
- The supplied evidence does not establish that the reported missing-producer observation is a defective key.

## Unsupported hypotheses

None reported.

## Missing evidence

- What generation history and algorithm does a key loaded under the Keystore alias have?
- How does the applicable KeyGenerator rule treat retry events after initialization or generation throws?
- What exact string value does the deployed Android framework provide for KEY_ALGORITHM_AES?
- What IV generation and uniqueness guarantees apply to the deployed Cipher provider?
- Do all caller-supplied plaintext values satisfy the rule's un-MACed-plaintext predicate?

## Predicate assessment

### `Each seal operation obtains a Cipher, initializes that same Cipher, and performs one-shot finalization with plaintext.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001, SEQ-001. The local Cipher follows Get → Init → doFinal; an IV-length check occurs between initialization and finalization.

### `The seal transformation and operation mode satisfy CipherSpec's AES transformation and mode constraints.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source uses AES/GCM/NoPadding and ENCRYPT_MODE.

### `The key passed to Cipher.init has a rule-admitted generated-key provenance.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SPEC-002, RUN-001, SUP-001. The key is either returned by KeyGenerator.generateKey or loaded from Android Keystore. The loaded key's earlier provenance and the generated-key predicate across all applicable paths are not established. The runtime monitor's failure to observe a producer does not establish a defective key.

### `Plaintext supplied to doFinal satisfies the rule's un-MACed-plaintext predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-002, SRC-004, SPEC-001. The method forwards its plaintext argument; the supplied sources do not establish the predicate for every caller-provided value.

### `Each encryption uses a fresh GCM nonce for the key.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-002. Each invocation obtains and initializes a local Cipher and saves its returned IV, but the evidence does not establish actual IV uniqueness across invocations.

### `The IV included in a successful seal output is 12 bytes.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SIZE-001. The method checks the returned IV against IV_LEN, which is 12, before constructing the output.

### `KeyGenerator uses an algorithm in the KeyGeneratorSpec allowlist.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-002. The argument is KeyProperties.KEY_ALGORITHM_AES, but the supplied evidence does not define the framework constant's exact string value.

### `The key-generation parameter specification requests an allowed AES key size.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-002. The builder requests 256 bits, one of the sizes listed in the rule. The rule's treatment of a keysize variable for parameter-spec initialization is separately unresolved.

### `Every executed KeyGenerator trace follows the rule's Get, optional single Init, GenKey order.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-002. A successful first attempt has that source order. The same generator is retried after exceptions, while the supplied rule evidence does not define exception-path event handling.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Keep the existing keystore alias, AES-GCM parameters, provider-generated IV, and sealed-value format. Create a fresh KeyGenerator for each retry attempt.

- The runtime monitor reported that it did not observe an admitted key producer at the initialization call in two runs.
- On the key-creation path, the source configures AES-GCM-compatible parameters and requests a 256-bit key from the AndroidKeyStore KeyGenerator.
- The supplied evidence does not establish that the reported missing-producer observation is a defective key.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C2, C3, C4

**Strategy:** Keep the existing keystore alias, AES-GCM parameters, provider-generated IV, and sealed-value format. Create a fresh KeyGenerator for each retry attempt.

## External sources

- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Cipher.crysl) — The rule declares SPEC javax.crypto.Cipher, the quoted init events, and the quoted generated-key predicate disjunction.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/crypto/Cipher.html) — Cipher supports encryption, decryption, wrapping and unwrapping; its documentation recommends explicit transformation components and describes GCM and AAD requirements.
- [official](https://docs.oracle.com/en/java/javase/26/security/java-cryptography-architecture-jca-reference-guide.html) — Algorithm parameters used for encryption can be retrieved, encoded, stored, and reconstructed for decryption.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/KeyGenerator.html) — KeyGenerator generates symmetric keys, and explicit initialization is recommended because provider defaults may differ or change.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/SecretKeySpec.html) — SecretKeySpec can be constructed from raw bytes without checking whether they form an appropriate key.
- [official](https://docs.oracle.com/javase/7/docs/api/javax/crypto/spec/GCMParameterSpec.html) — GCMParameterSpec is documented since Java 1.7.
- [official](https://docs.oracle.com/en/java/javase/24/docs/api/java.base/javax/crypto/Cipher.html) — The Java 24 Cipher documentation requires AES-GCM support with 128-bit keys.
- [official](https://kotlinlang.org/docs/packages.html) — Imports alone do not establish which declaration an unqualified identifier refers to.
- [official](https://developer.android.com/reference/javax/crypto/Cipher) — A transformation can be specified as algorithm/mode/padding or as an algorithm with provider-specific defaults.
