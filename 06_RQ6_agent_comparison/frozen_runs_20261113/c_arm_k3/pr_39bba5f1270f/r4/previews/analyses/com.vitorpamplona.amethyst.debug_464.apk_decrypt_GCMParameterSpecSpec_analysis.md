<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `decrypt`

**Project:** `com.vitorpamplona.amethyst.debug_464.apk`  
**Class:** `com.vitorpamplona.amethyst.commons.model.preferences.SecretEncryption`  
**Specification:** `GCMParameterSpecSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `UNCONFIRMED_FINDING`

## Interpretation

No root cause was confirmed. This may be a false positive, but it can also mean that required runtime or source evidence is missing.

## Evidence status

- **Cause:** `unknown`
- **Detector violation:** `unknown`
- **Runtime security impact:** `not_established`
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the IV material was not observed to come from a randomized source

## Confirmed cause

The reported randomized-IV predicate is not established as violated. The documented encrypt/decrypt path carries the provider-generated IV in the ciphertext, but the recorded IV fingerprints do not establish their provenance. [SRC-001, SUP-002, RUN-001]

## Confirmed facts

- The Android implementation uses AES/GCM/NoPadding with a 128-bit tag and a 12-byte IV prefix.
- GCM decryption verifies an authentication tag; the method returns doFinal's result and rethrows exceptions after clearing the cached key.
- The runtime measurements show varying IV-material fingerprints, but do not establish randomness, source provenance, or uniqueness under a key.
- The related KeyedCordnBlobCipher tests exercise a different cipher class and do not establish Android SecretEncryption behavior.
- The rule ensures the abstract preparedGCM predicate after a recognized constructor event satisfying its requirements; it does not itself model Cipher.init or doFinal.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which inputs beyond the documented encrypt output can reach the constructor, and what is their provenance?
- Is IV uniqueness maintained for every encryption under each actual key over its lifetime?
- Does the deployed provider accept this transformation and 128-bit tag in the relevant runtime configurations?

## Predicate assessment

### `The governed constructor follows the rule's single-constructor event sequence.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The method constructs the imported javax.crypto.spec.GCMParameterSpec using its two-argument overload.

### `The authentication-tag length is one of the rule's permitted values.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. GCM_TAG_LENGTH_BITS is 128, which is in the permitted set.

### `The IV used to decrypt ciphertext produced by SecretEncryption.encrypt originates from randomized IV material.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SUP-002. Encryption initializes the cipher without an explicit IV, reads the provider-generated IV and prefixes it to the ciphertext; decryption extracts that prefix. The declared contract describes decrypt as the inverse of encrypt.

### `The IV supplied on every attempted decryption originates from randomized material.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SUP-001, SUP-002. The method accepts a byte array and constructs the specification from its prefix before authentication. The supplied evidence does not establish the origin of every possible input, including corrupted or otherwise nonconforming data.

### `Each encryption under a given key uses a unique IV.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-002. Encryption reinitializes the cipher and reads its IV for each operation, but the evidence does not establish uniqueness across actual encryptions and the key's lifetime.

### `The cipher is initialized for the operation before doFinal is called.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. Both encrypt and decrypt call init before doFinal, even though cipher instances are kept per thread.

## Migration assessment

**Usage kind:** `ephemeral_sensitive`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `False`

**Safe strategy:** Retain the existing IV-prefixed ciphertext format and use the stored IV for decryption; changing it would prevent authentication of existing ciphertext.

- The Android implementation uses AES/GCM/NoPadding with a 128-bit tag and a 12-byte IV prefix.
- GCM decryption verifies an authentication tag; the method returns doFinal's result and rethrows exceptions after clearing the cached key.
- The runtime measurements show varying IV-material fingerprints, but do not establish randomness, source provenance, or uniqueness under a key.
- The rule ensures the abstract preparedGCM predicate after a recognized constructor event satisfying its requirements; it does not itself model Cipher.init or doFinal.

## Forward compatibility

**Status:** `unknown`

Claim IDs: C1, C2, C3, C5

**Strategy:** Retain the existing IV-prefixed ciphertext format and use the stored IV for decryption; changing it would prevent authentication of existing ciphertext.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/GCMParameterSpec.html) — GCMParameterSpec supplies copied IV material and a tag length for GCM.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Cipher.html) — Use a different IV for each encryption under a key and reinitialize the Cipher.
- [official](https://docs.oracle.com/en/java/javase/14/docs/api/java.base/javax/crypto/Cipher.html) — AAD precedes ciphertext processing; decryption verifies the authentication tag.
- [official](https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-38d.pdf) — Both deterministic and random-bit-generator-based IV constructions are documented.
- [official](https://docs.oracle.com/javase/8/docs/technotes/guides/security/crypto/CryptoSpec.html) — Decryption uses the corresponding GCM parameters and AAD.
- [official](https://developer.android.com/reference/javax/crypto/spec/GCMParameterSpec) — Android documents GCMParameterSpec and both constructors from API level 19.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/GCMParameterSpec.crysl) — The rule specifies two GCMParameterSpec constructor events and requires randomized[src].
- [official](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/javax/crypto/spec/GCMParameterSpec.html) — Oracle provides Java API documentation for GCMParameterSpec.
