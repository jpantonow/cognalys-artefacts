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

No violation cause is confirmed. Valid matching encrypt outputs carry the provider-generated IV that decrypt recovers; the detector's non-observation alone does not establish a nonrandom IV [SRC-001, SUP-002, C5].

## Confirmed facts

- The reported call uses AES/GCM/NoPadding with a 128-bit tag and a 12-byte IV prefix.
- The cipher object is thread-local and is initialized before each encryption or decryption operation.
- Decryption calls doFinal and propagates exceptions after clearing the cached key.
- The runtime measurement observed varying IV fingerprints, but does not establish their provenance or security impact.
- The reported non-observation does not by itself establish that the IV bytes were constant or that a defect occurred.

## Unsupported hypotheses

None reported.

## Missing evidence

- Do any production callers supply decrypt inputs that did not originate as unchanged SecretEncryption.encrypt outputs?
- Are provider-generated IVs distinct across encryptions under each retained key in the relevant deployments?
- Does the deployed provider accept the selected GCM parameters in every supported configuration?

## Predicate assessment

### `The governed GCMParameterSpec constructor is invoked in the required constructor sequence.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The decrypt method invokes the imported two-argument javax.crypto.spec.GCMParameterSpec constructor.

### `The authentication-tag length is one of 96, 104, 112, 120 or 128 bits.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. GCM_TAG_LENGTH_BITS is 128.

### `The IV recovered from an unchanged, matching encrypt output has randomized provider-generated provenance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SUP-002. Encryption initializes the cipher without an explicit IV, reads cipher.iv and prefixes it to the encrypted output; decryption extracts the prefix. The declared contract describes decrypt as the inverse of encrypt.

### `The IV material supplied to every invocation of the constructor has randomized provenance.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SUP-001, SUP-002, CONST-001. The public decrypt method takes bytes from its caller. Its contract describes valid input, but the supplied source does not establish the origin of every possible input before the constructor is called. The constant 12 controls the slice length, not the contents of the IV.

### `The constructed specification satisfies the conditions for the rule's preparedGCM postcondition.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SUP-002. The tag length and constructor event are established, but randomized provenance for all possible inputs is not. The specification also leaves the two-argument event's relationship to its unbound offset and len constraints unresolved.

### `Each encryption under a given key uses a distinct IV.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-002. Encryption reinitializes the cipher and reads the provider's IV for each operation, but the supplied evidence does not establish per-key uniqueness across actual encryptions.

## Migration assessment

**Usage kind:** `ephemeral_sensitive`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `False`

**Safe strategy:** Preserve the existing IV-prefixed ciphertext format and reuse the stored IV for decryption. Supplying a fresh IV during decryption would not be a valid repair.

- The reported call uses AES/GCM/NoPadding with a 128-bit tag and a 12-byte IV prefix.
- Decryption calls doFinal and propagates exceptions after clearing the cached key.
- The runtime measurement observed varying IV fingerprints, but does not establish their provenance or security impact.
- The reported non-observation does not by itself establish that the IV bytes were constant or that a defect occurred.

## Forward compatibility

**Status:** `unknown`

Claim IDs: C1, C3, C4, C5

**Strategy:** Preserve the existing IV-prefixed ciphertext format and reuse the stored IV for decryption. Supplying a fresh IV during decryption would not be a valid repair.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/GCMParameterSpec.html) — GCMParameterSpec supplies copied IV material and a tag length for GCM.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Cipher.html) — Use a different IV for each encryption under a key and reinitialize the Cipher.
- [official](https://docs.oracle.com/en/java/javase/14/docs/api/java.base/javax/crypto/Cipher.html) — AAD precedes ciphertext processing; decryption verifies the authentication tag.
- [official](https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-38d.pdf) — Both deterministic and random-bit-generator-based IV constructions are documented.
- [official](https://docs.oracle.com/javase/8/docs/technotes/guides/security/crypto/CryptoSpec.html) — Decryption uses the corresponding GCM parameters and AAD.
- [official](https://developer.android.com/reference/javax/crypto/spec/GCMParameterSpec) — Android documents GCMParameterSpec and both constructors from API level 19.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/GCMParameterSpec.crysl) — The rule specifies two GCMParameterSpec constructor events and requires randomized[src].
