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

- The runtime monitor reported no admitted key producer at the seal initialization in two runs; this alone does not establish that the key was improperly created.
- The configured transformation is AES/GCM/NoPadding. GCM is an AEAD mode; the source invokes decryption with the extracted IV and a 128-bit tag specification.
- Seal checks that the provider-returned IV is 12 bytes before finalization. Unseal checks the encoded IV length and rejects blobs of 29 bytes or less.
- SecretsRepository returns failure when sealing fails rather than writing the supplied secret through that path. DatabaseKey instead returns null on seal or unseal failure.
- The supplied test source uses fake SecretVault implementations; it does not demonstrate an actual KeystoreSecretVault encryption round trip.

## Unsupported hypotheses

None reported.

## Missing evidence

- Was the key used at the reported initialization newly generated or retrieved from the Keystore, and what was its original provenance?
- Does the selected provider produce unique IVs for every encryption under a given key?
- How do the installed rule artifacts treat preparedGCM for the parameterless encryption initialization and KeyGenerator retry paths?
- Which external or stored inputs can reach unseal independently of a matching seal output?

## Predicate assessment

### `The seal cipher is obtained, initialized for encryption, and then finalized on the same object.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The method creates a local Cipher, initializes it with ENCRYPT_MODE and the selected key, and calls doFinal with plaintext.

### `The cipher transformation uses an allowed AES mode and padding.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. TRANSFORM is AES/GCM/NoPadding, which is within the cited rule's AES policy.

### `The key supplied to seal satisfies the required generated-key provenance predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SPEC-002, RUN-001. The code either returns a SecretKey retrieved from Android Keystore or generates one with KeyGenerator. The supplied evidence does not establish the origin of every retrieved key or the required predicate for every execution. The runtime monitor's not-observed result is not a positive contradiction.

### `Each GCM encryption uses an IV unique for its key.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-001, WEB-002. Each seal call creates and initializes a new cipher without supplying an IV, then reads cipher.iv. The evidence does not establish the provider's IV uniqueness across encryptions.

### `The applicable preparedGCM predicate holds for the GCM initialization.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. Seal uses the two-argument initialization without an explicit parameter object. Unseal constructs GCMParameterSpec from bytes in its input. The supplied rule summary does not settle the predicate for these paths.

### `Unseal accepts an authenticated 29-byte blob in the documented empty-plaintext wire format.` — violated (the requirement does not hold)

Evidence IDs: SRC-001. The documented format is one length byte, a 12-byte IV and ciphertext with a 16-byte tag. Unseal requires the total size to be greater than 29, so it rejects that format for an empty plaintext.

### `The key-generation call sequence conforms to the KeyGenerator rule on every retry path.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-002. A single KeyGenerator is reused across tiers, with init and generateKey inside a retry loop. The evidence does not establish which failures and subsequent calls occur, or settle exception-path treatment.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **Unseal accepts an authenticated 29-byte blob in the documented empty-plaintext wire format.**
  The documented format is one length byte, a 12-byte IV and ciphertext with a 16-byte tag. Unseal requires the total size to be greater than 29, so it rejects that format for an empty plaintext.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Any eventual repair must preserve access to existing Keystore keys and sealed values. Do not supply an encryption IV: the provider generates it and the code stores it with the ciphertext.

- The runtime monitor reported no admitted key producer at the seal initialization in two runs; this alone does not establish that the key was improperly created.
- The supplied test source uses fake SecretVault implementations; it does not demonstrate an actual KeystoreSecretVault encryption round trip.

## Forward compatibility

**Status:** `unknown`

Claim IDs: C1, C5

**Strategy:** Any eventual repair must preserve access to existing Keystore keys and sealed values. Do not supply an encryption IV: the provider generates it and the code stores it with the ciphertext.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Cipher.html) — Explicit transformations are recommended, and GCM encryption requires unique IVs for a given key.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — Decryption requires the parameters used for encryption, and encryption providers may generate parameters or use provider-specific defaults.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/SecretKeySpec.html) — SecretKeySpec does not itself validate that supplied bytes are suitable for the named algorithm.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/GCMParameterSpec.html) — GCMParameterSpec has existed since Java 1.7.
- [official](https://docs.oracle.com/javase/8/docs/api/javax/crypto/Cipher.html) — The Java SE 8 Cipher mandatory list does not list AES/GCM/NoPadding.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Cipher.crysl) — The specification declares javax.crypto.Cipher, constrains modeled init argument lists, and requires one of the quoted key-provenance predicates.
- [official](https://kotlinlang.org/docs/packages.html) — Imports alone do not establish where an unqualified name is declared.
- [official](https://kotlinlang.org/docs/visibility-modifiers.html) — Kotlin permits declarations in class and top-level scopes.
- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/javax/crypto/Cipher.html) — Cipher.getInstance accepts a transformation string.
