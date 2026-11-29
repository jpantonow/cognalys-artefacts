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

No violation of randomized[src] is confirmed. Decrypt copies the IV from its input; the class's own encryption path prefixes a provider-generated IV, but the observed decrypt inputs are not linked to that path (SRC-001, C3, C5).

## Confirmed facts

- The target uses AES/GCM/NoPadding and a 128-bit authentication tag, with a 12-byte IV prefix in its own output format.
- The measured constructor argument had four distinct fingerprints across two reporting runs; the measurement does not identify its source expression or establish uniqueness for a key.
- The IV bytes at decrypt are copied from the supplied data, rather than constructed from the constant GCM_IV_LENGTH.
- The CrySL rule models the constructor and an abstract preparedGCM postcondition, not cipher initialization or IV reuse.
- The runtime exploration executed both SecretEncryption.encrypt and decrypt, but that observation alone does not link a particular encryption output to a particular decryption input.

## Unsupported hypotheses

None reported.

## Missing evidence

- Do all stored ciphertext inputs reaching decrypt come from this class's encryption path, including older or externally modified records?
- Does the provider maintain the required per-key IV uniqueness across actual encryptions?
- How should the rule's global offset and length constraints be interpreted for the two-argument constructor, which does not bind those variables?

## Predicate assessment

### `The GCMParameterSpec constructor is one of the rule's recognized constructor events.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The imported JCA type is constructed with the two-argument overload in decrypt.

### `The authentication-tag length is one of 96, 104, 112, 120 or 128 bits.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. GCM_TAG_LENGTH_BITS is 128.

### `The IV recovered when decrypting ciphertext produced by SecretEncryption.encrypt originates from the cipher provider's randomized IV generation.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SUP-001. The tracked encryption path initializes without an IV, reads cipher.iv, and prefixes it to the ciphertext; decrypt extracts that prefix. This assessment is limited to ciphertext produced by that path.

### `Every IV supplied to the constructor, including IVs from all other possible decrypt inputs, has randomized provenance.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SUP-001, RUN-001. Decrypt accepts a byte array and extracts its prefix. The caller trace is bounded, and the runtime fingerprints do not identify the producer of every input.

### `A GCM encryption uses an IV distinct from every other IV used with the same key.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-002. Each encryption reinitializes the cipher without an explicit IV, but the evidence does not establish per-key uniqueness across all actual encryptions.

### `The cipher is initialized for the current operation before doFinal is called.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. Both encrypt and decrypt call init on the thread-local cipher before doFinal.

### `GCM decryption verifies the authentication tag before returning plaintext.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, WEB-003. The code uses GCM and returns the result of doFinal; documented AEAD decryption verifies the tag. Exceptions are rethrown. This does not establish a successful runtime verification for any particular input.

## Migration assessment

**Usage kind:** `ephemeral_sensitive`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `False`

**Safe strategy:** Preserve the existing IV-prefixed ciphertext format and use its IV for decryption. Do not supply a new IV at decryption or replace provider-generated encryption IVs merely to make their provenance visible to the detector.

- The target uses AES/GCM/NoPadding and a 128-bit authentication tag, with a 12-byte IV prefix in its own output format.
- The measured constructor argument had four distinct fingerprints across two reporting runs; the measurement does not identify its source expression or establish uniqueness for a key.
- The IV bytes at decrypt are copied from the supplied data, rather than constructed from the constant GCM_IV_LENGTH.
- The runtime exploration executed both SecretEncryption.encrypt and decrypt, but that observation alone does not link a particular encryption output to a particular decryption input.

## Forward compatibility

**Status:** `unknown`

Claim IDs: C1, C2, C3, C5

**Strategy:** Preserve the existing IV-prefixed ciphertext format and use its IV for decryption. Do not supply a new IV at decryption or replace provider-generated encryption IVs merely to make their provenance visible to the detector.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/GCMParameterSpec.html) — GCMParameterSpec supplies copied IV material and a tag length for GCM.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Cipher.html) — Use a different IV for each encryption under a key and reinitialize the Cipher.
- [official](https://docs.oracle.com/en/java/javase/14/docs/api/java.base/javax/crypto/Cipher.html) — AAD precedes ciphertext processing; decryption verifies the authentication tag.
- [official](https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-38d.pdf) — Both deterministic and random-bit-generator-based IV constructions are documented.
- [official](https://docs.oracle.com/javase/8/docs/technotes/guides/security/crypto/CryptoSpec.html) — Decryption uses the corresponding GCM parameters and AAD.
- [official](https://developer.android.com/reference/javax/crypto/spec/GCMParameterSpec) — Android documents GCMParameterSpec and both constructors from API level 19.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/GCMParameterSpec.crysl) — The rule specifies two GCMParameterSpec constructor events and requires randomized[src].
