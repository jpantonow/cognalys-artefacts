<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `encode`

**Project:** `com.vauth.salty.debug_2.apk`  
**Class:** `com.vauth.salty.utils.HashUtils`  
**Specification:** `CipherSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `confirmed`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `eligible_after_validation`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the key given to Cipher.init was already reported by the specification that produced it

## Confirmed cause

The PBEKeySpec salt is constructed deterministically from build-time APP_SALT and the user-supplied key, rather than generated from a cryptographic random source. The reported Cipher key is derived from that PBEKeySpec, so the Cipher report echoes the producer finding (SRC-001, SRC-004, SPEC-002). A fresh random salt changes key derivation for new encryptions; the original derivation remains necessary to read legacy ciphertext.

## Confirmed facts

- The app requests AES/GCM/NoPadding with a 128-bit tag and a newly allocated 12-byte IV for each encode call.
- The UI describes sharing the key with a recipient and allows the encoded result to be copied.
- The runtime report's upstream-refused label records a missing observed producer, not a positive contradiction of the key predicate.
- APP_SALT is a BuildConfig field set at build time, with a literal fallback.

## Unsupported hypotheses

None reported.

## Missing evidence

- What producer definitions apply to generatedKey and preparedGCM in the detector's installed ruleset?
- How should the constant-material classification be reconciled with the explicit SecureRandom write before GCM initialization?
- How much randomness is present in user-supplied key strings, and are GCM IV values distinct for all encryptions under the same key?
- Which provider executes the transformation on deployed devices, and does it support the requested key and parameters?

## Predicate assessment

### `The Cipher is obtained, initialized, and finalized in the required order.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The same local Cipher is obtained with getInstance, initialized for encryption, and used for a one-shot doFinal.

### `The AES transformation uses an allowed mode and padding.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The transformation is AES/GCM/NoPadding.

### `Cipher.init receives a key satisfying an accepted generated-key predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The key is derived through PBEKeySpec, SecretKeyFactory and SecretKeySpec. The runtime monitor did not observe an accepted producer in two runs, but the supplied evidence does not establish the applicable producer definitions or prove the predicate false.

### `The GCM parameters use randomized or prepared IV material.` — violated (the requirement does not hold)

Evidence IDs: CONST-001, SRC-001, SPEC-001. CONST-001 classifies the IV passed to GCMParameterSpec as constant-derived material. SRC-001 also shows SecureRandom.nextBytes writing the IV after allocation, so the entries conflict about the final byte material.

### `PBEKeySpec receives a salt from a randomized source.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-002, SRC-003, SRC-004, SPEC-002. The salt is the concatenation of build-time APP_SALT bytes and bytes of the user-supplied key string; the app does not generate a separate random salt. The randomness of the user-supplied value is not established, and the entire combined salt is not a compiled-in constant.

### `PBEKeySpec uses the four-argument constructor and an iteration count of at least 10000.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-002. The constructor receives four arguments and ITERATION_COUNT is 600000.

### `The password argument passed to PBEKeySpec is not a String.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-002. The immediate constructor argument is the character array returned by userSalt.toCharArray(), although its source is a String.

### `The PBEKeySpec password is not hard-coded.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-002, SRC-003, SPEC-002. The reviewed method receives the password as a String argument, and the shown UI supplies user input. The evidence does not establish the provenance of every possible runtime input under the rule's predicate semantics.

### `The constructed PBEKeySpec is followed by clearPassword().` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-002. deriveKey constructs and uses the local specification but contains no clearPassword call.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The GCM parameters use randomized or prepared IV material.**
  CONST-001 classifies the IV passed to GCMParameterSpec as constant-derived material. SRC-001 also shows SecureRandom.nextBytes writing the IV after allocation, so the entries conflict about the final byte material.

- **The constructed PBEKeySpec is followed by clearPassword().**
  deriveKey constructs and uses the local specification but contains no clearPassword call.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Use a distinguishable versioned format containing a fresh cryptographically random KDF salt for new encryptions. Retain the existing derivation for legacy decryption, and ensure the format discriminator does not misclassify legacy values. Older app versions will not read the new format.

- The UI describes sharing the key with a recipient and allows the encoded result to be copied.
- APP_SALT is a BuildConfig field set at build time, with a literal fallback.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C2, C4

**Strategy:** Use a distinguishable versioned format containing a fresh cryptographically random KDF salt for new encryptions. Retain the existing derivation for legacy decryption, and ensure the format discriminator does not misclassify legacy values. Older app versions will not read the new format.

## External sources

- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Cipher.crysl) — The rule declares Cipher, specifies Init parameter lists and requires one of three generated-key predicates.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/crypto/Cipher.html) — Cipher supports encryption, decryption and key wrapping; its transformation and initialization have documented requirements.
- [official](https://docs.oracle.com/en/java/javase/26/security/java-cryptography-architecture-jca-reference-guide.html) — KeyGenerator generates symmetric keys; decryption requires the applicable encryption parameters.
- [official](https://docs.oracle.com/en/java/javase/25/security/security-developer-guide.pdf) — GCM encryption requires a distinct IV for each encryption under the same key, and AAD must precede data processing.
- [official](https://docs.oracle.com/javase/8/docs/api/javax/crypto/Cipher.html) — AES/GCM is not listed among Java 8's mandatory Cipher transformations.
- [official](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/javax/crypto/Cipher.html) — Java 21 requires AES/GCM/NoPadding with a 128-bit key.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/GCMParameterSpec.html) — GCMParameterSpec is documented as available since Java 1.7.
- [primary](https://crossingtud.github.io/CryptoAnalysis/5.0.2-SNAPSHOT/error-types/) — A producer's constraint error can be connected to a missing required predicate at a consumer.
- [primary](https://eclipse.dev/cognicrypt/documentation/crysl/) — CrySL predicates connect required consumer properties with guarantees from producer specifications.
- [official](https://kotlinlang.org/docs/packages.html) — Kotlin permits top-level declarations in source files.
- [official](https://developer.android.com/build/gradle-tips) — Android build configurations can add custom BuildConfig fields.
