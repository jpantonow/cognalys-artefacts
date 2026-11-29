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
- **Scope:** `incomplete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

no generator of the key given to Cipher.init was observed

## Confirmed cause

The dynamic analysis observed this violation while the app ran: no generator of the key given to Cipher.init was observed

## Confirmed facts

- The runtime monitor reported that it observed no admitted key producer at the encryption initialization in two runs; that observation does not identify the key's source expression.
- Both runtime explorations reached getOrCreateKey, getKeyOrNull, seal, and unseal, but the supplied method-coverage list does not identify the branch that returned the reported key.
- The vault uses AES/GCM/NoPadding, creates a fresh Cipher object for each seal invocation, and retrieves its IV after initialization.
- The key-generation code tries up to three parameter-spec tiers and throws if all attempts fail.
- SecretsRepository does not store a secret when sealing fails; DatabaseKey instead returns null and documents an unencrypted database fallback.
- The supplied channel-storage tests use fake SecretVault implementations rather than the real KeystoreSecretVault.

## Unsupported hypotheses

None reported.

## Missing evidence

- What is the provenance of each key already present under the vault alias, and which key branch supplied the reported runtime calls?
- How does the applicable CrySL rule apply preparedGCM to the key-only GCM initialization?
- How are failed init or generateKey calls treated in the KeyGenerator protocol, and which retry paths actually execute?
- What literal value does the deployed Android platform expose for KeyProperties.KEY_ALGORITHM_AES?
- What nonce-generation and uniqueness guarantees does the deployed Cipher provider give across seal calls?

## Predicate assessment

### `The seal cipher follows the required Get, Init, and one-shot DoFinal order.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The same local Cipher is created, initialized for encryption, and finalized with plaintext.

### `The seal transformation uses an allowed AES mode and padding.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. TRANSFORM is AES/GCM/NoPadding, which matches the supplied rule's AES policy.

### `The cipher initialization uses an allowed operation mode.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. seal initializes the cipher with Cipher.ENCRYPT_MODE.

### `The key supplied to Cipher.init has an admitted generated-key origin for the AES transformation.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, RUN-001, SUP-001. A new key is returned directly by KeyGenerator.generateKey; an existing key is instead loaded from the Android Keystore. The supplied evidence does not establish the history of every loaded key or which branch produced the key in the reported runs. A monitor's failure to observe a producer does not establish a defective origin.

### `The applicable GCM initialization satisfies the rule's preparedGCM parameter requirement.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. Encryption uses the key-only init overload and obtains the IV from the cipher. The supplied rule summary does not settle how its parameter predicate applies when no GCMParameterSpec is passed to that overload.

### `Each encryption under a given key uses a unique GCM nonce.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-002. Each seal call creates and initializes a new Cipher and reads its IV; the source neither supplies a fixed IV nor establishes uniqueness across calls.

### `The IV returned for a successful seal is 12 bytes long.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SIZE-001. seal checks the IV length and rejects other lengths before finalization.

### `The stored IV and ciphertext are supplied to GCM decryption.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. seal prefixes the IV and unseal extracts it and the ciphertext, then initializes decryption with a 128-bit GCM tag specification.

### `The KeyGenerator follows the required Get, optional Init, and GenKey sequence on every attempted path.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-002, SUP-001. A successful first-tier path calls getInstance, init, and generateKey in order. The same generator is retried after caught exceptions; the supplied specification does not settle how failed calls participate in the rule's event sequence, and the executed exception paths are not established.

### `The KeyGenerator algorithm string is in the rule's allowed set.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-002. The argument is KeyProperties.KEY_ALGORITHM_AES, but its platform definition and literal value were not supplied.

### `The key-generation parameter specification requests a 256-bit key.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-002. Every tier builds its specification with setKeySize(256). This does not by itself settle the CrySL treatment of an unbound init(int) keysize variable.

### `The KeyGenerator AES keysize constraint is satisfied for the parameter-spec initialization.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-002. The specification requests 256 bits, but the supplied rule does not explain how its keysize implication is evaluated when init takes an AlgorithmParameterSpec instead of an integer.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not replace persisted Keystore keys or change the sealed-value format without a confirmed cause and a compatibility-preserving repair.

- The runtime monitor reported that it observed no admitted key producer at the encryption initialization in two runs; that observation does not identify the key's source expression.
- Both runtime explorations reached getOrCreateKey, getKeyOrNull, seal, and unseal, but the supplied method-coverage list does not identify the branch that returned the reported key.
- The key-generation code tries up to three parameter-spec tiers and throws if all attempts fail.

## Forward compatibility

**Status:** `unknown`

Claim IDs: C1, C2, C4

**Strategy:** Do not replace persisted Keystore keys or change the sealed-value format without a confirmed cause and a compatibility-preserving repair.

## External sources

- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Cipher.crysl) — The rule declares SPEC javax.crypto.Cipher, the quoted init events, and the quoted generated-key predicate disjunction.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/crypto/Cipher.html) — Cipher supports encryption, decryption, wrapping and unwrapping; its documentation recommends explicit transformation components and describes GCM and AAD requirements.
- [official](https://docs.oracle.com/en/java/javase/26/security/java-cryptography-architecture-jca-reference-guide.html) — Algorithm parameters used for encryption can be retrieved, encoded, stored, and reconstructed for decryption.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/KeyGenerator.html) — KeyGenerator generates symmetric keys, and explicit initialization is recommended because provider defaults may differ or change.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/SecretKeySpec.html) — SecretKeySpec can be constructed from raw bytes without checking whether they form an appropriate key.
- [official](https://docs.oracle.com/javase/7/docs/api/javax/crypto/spec/GCMParameterSpec.html) — GCMParameterSpec is documented since Java 1.7.
- [official](https://docs.oracle.com/en/java/javase/24/docs/api/java.base/javax/crypto/Cipher.html) — The Java 24 Cipher documentation requires AES-GCM support with 128-bit keys.
- [official](https://kotlinlang.org/docs/packages.html) — The imports alone do not establish the owner or initializer of the unqualified identifier TRANSFORM.
- [official](https://developer.android.com/reference/javax/crypto/Cipher) — Cipher.getInstance accepts a transformation string.
