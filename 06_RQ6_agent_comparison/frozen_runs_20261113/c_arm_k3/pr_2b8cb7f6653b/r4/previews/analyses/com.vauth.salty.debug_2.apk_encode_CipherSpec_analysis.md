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

The key reported at Cipher.init comes from deriveKey, whose PBEKeySpec salt is constructed deterministically from APP_SALT and the same user input used as the password, without an independent random salt draw. The detector reports that producer condition, and the Cipher finding echoes it. Legacy decryption needs the same deterministic derivation and retains that violation. [SRC-001, SRC-004, SPEC-002]

## Confirmed facts

- encode uses AES/GCM/NoPadding with a newly constructed Cipher and an explicitly supplied IV.
- The runtime monitor reported the key-producer observation at the initialization call in two runs; this does not establish the source of the key or its security impact by itself.
- APP_SALT is a build configuration field, with an environment-supplied build value or a literal default.
- The app supports sharing an encoded message and tells the user that the recipient needs the same key.
- The examined source configures authenticated encryption, but it does not prove that a particular encryption or decryption succeeds.

## Unsupported hypotheses

None reported.

## Missing evidence

- What are the concrete producer conditions for the generatedKey and preparedGCM predicates?
- Is the user-entered key ever generated randomly outside the app, and what entropy does it have?
- Which providers are used at runtime, and do the operations succeed on the supported devices?
- Which recipients or other implementations consume shared encoded messages, and what compatibility requirements do they impose?

## Predicate assessment

### `The Cipher is obtained, initialized and finalized in an allowed order.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The same local Cipher is obtained, initialized for encryption and used for one-shot doFinal with input.

### `The AES transformation uses an allowed mode and padding.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The transformation is AES/GCM/NoPadding.

### `Cipher.init uses an allowed operation mode.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. encode uses Cipher.ENCRYPT_MODE.

### `The key passed to Cipher.init satisfies the required generated-key predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SPEC-002, RUN-001. The key is derived by SecretKeyFactory and wrapped in SecretKeySpec. The runtime monitor did not observe an accepted producer in two runs, but that observation alone does not establish the predicate's truth or falsity. The supplied evidence does establish defects in the upstream PBE use separately.

### `The GCM parameter specification satisfies the required preparedGCM predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The code supplies a 128-bit tag length and a 12-byte IV filled by SecureRandom before initialization. The supplied specification does not establish all conditions for the formal preparedGCM predicate.

### `Each encryption generates its IV using a random source before Cipher initialization.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, CONST-001. encode creates a new 12-byte array and calls SecureRandom.nextBytes on it before constructing GCMParameterSpec. CONST-001 identifies the constant allocation length but does not account for that subsequent overwrite.

### `A GCM IV is distinct for every encryption under the same key.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-004. A fresh random draw is made on each call, but distinctness of actual draws is not established by the source.

### `PBEKeySpec uses the four-argument constructor and an iteration count of at least 10000.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-002. deriveKey uses four arguments and the constant ITERATION_COUNT is 600000.

### `The PBE salt has independently generated random material for each derivation.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SRC-002, SRC-004, SPEC-002. The salt is deterministically constructed from the build-time APP_SALT and the same userSalt string used as the password; no independent random material is generated for the derivation. The user's chosen string could itself have external randomness, but that would not make the salt independent of the password.

### `The PBE salt supplied to the constructor has randomized provenance.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-002, SRC-004, SPEC-002. The constructor receives a concatenation of a build-time value and user-supplied text. The evidence does not establish whether the user-supplied text was generated randomly outside the app, nor the full formal producer conditions for randomized[salt].

### `The PBEKeySpec password argument is a character array rather than a String.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-002. The constructor receives userSalt.toCharArray(), although that array is made from a String.

### `The PBEKeySpec password is not hard-coded on the examined UI path.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SRC-002, SRC-003, SPEC-002. The UI passes the user's key input through encodeMessage to deriveKey.

### `The constructed PBEKeySpec is followed by a clearPassword call.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-002. deriveKey constructs the spec, uses it with the factory and returns without calling clearPassword.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The PBE salt has independently generated random material for each derivation.**
  The salt is deterministically constructed from the build-time APP_SALT and the same userSalt string used as the password; no independent random material is generated for the derivation. The user's chosen string could itself have external randomness, but that would not make the salt independent of the password.

- **The constructed PBEKeySpec is followed by a clearPassword call.**
  deriveKey constructs the spec, uses it with the factory and returns without calling clearPassword.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Write new ciphertexts with a fresh independent random salt in a versioned format. Keep legacy decryption using the existing derivation, including a fallback that preserves readability if a legacy ciphertext resembles the new format. Older installations will not understand the new format.

- APP_SALT is a build configuration field, with an environment-supplied build value or a literal default.
- The app supports sharing an encoded message and tells the user that the recipient needs the same key.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C3, C4

**Strategy:** Write new ciphertexts with a fresh independent random salt in a versioned format. Keep legacy decryption using the existing derivation, including a fallback that preserves readability if a legacy ciphertext resembles the new format. Older installations will not understand the new format.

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
- [official](https://kotlinlang.org/docs/packages.html) — Kotlin imports can make declarations available by name.
- [official](https://developer.android.com/build/gradle-tips) — Android build configuration can define custom BuildConfig fields.
