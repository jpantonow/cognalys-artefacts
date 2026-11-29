<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `encode`

**Project:** `com.vauth.salty.debug_2.apk`  
**Class:** `com.vauth.salty.utils.HashUtils`  
**Specification:** `CipherSpec`  
**Decision:** `FIX_SUPPORTED`  
**Review status:** `FIX_SUPPORTED`

## Interpretation

The evidence supports generating a code correction.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `confirmed`
- **Scope:** `complete`
- **Generation:** `supported`
- **Publication:** `eligible_after_validation`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the key given to Cipher.init was already reported by the specification that produced it

## Confirmed cause

The reported Cipher key is an echo of deriveKey's PBEKeySpec finding: the PBE salt is constructed from the build-time app-salt prefix and user-provided key text rather than generated from a cryptographic random source. The four-argument constructor therefore does not establish randomized salt provenance. [C4, SRC-001, SPEC-002]

## Confirmed facts

- The reported operation uses AES/GCM/NoPadding with an AES key derived using PBKDF2WithHmacSHA256.
- The runtime monitor reported that a required key producer was not observed at the initialization call in two runs.
- The app presents the encoded result for copying and tells users to share the key with the recipient separately.
- APP_SALT is compiled into BuildConfig from a build environment value or a default; the complete PBE salt also includes user input.

## Unsupported hypotheses

None reported.

## Missing evidence

- Do the applicable SecretKeyFactory and SecretKeySpec producer rules establish generatedKey for the key passed to Cipher.init? The repository declined the cross-rule specification request.
- How should CONST-001's classification of the IV argument be reconciled with the explicit SecureRandom.nextBytes write before initialization?
- What is the provenance of user-provided salt values, and does the resulting combined salt satisfy the randomized-salt requirement?
- Does the external SecretKeyFactory provider clear the PBEKeySpec instance?

## Predicate assessment

### `The Cipher is obtained, initialized and finalized in an allowed one-shot sequence.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001, SEQ-001. The same local Cipher is obtained, initialized for encryption and passed the message bytes in doFinal.

### `The AES transformation uses an allowed mode and padding.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The declared transformation is AES/GCM/NoPadding.

### `The encryption key satisfies the Cipher rule's generated-key requirement.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The key is derived by SecretKeyFactory and wrapped in SecretKeySpec, but the supplied evidence does not establish the applicable cross-rule producer predicates. The runtime monitor did not observe a required producer in two runs; that observation alone does not settle the source-level predicate.

### `The encryption GCM parameters use randomized or prepared IV material.` — violated (the requirement does not hold)

Evidence IDs: CONST-001, SRC-001, SPEC-001. CONST-001 classifies the IV argument as constant-derived, which under the supplied material classification does not satisfy randomized or prepared provenance. SRC-001 nevertheless shows nextBytes(iv) after allocation and before initialization; the entries conflict about the bytes passed to the call.

### `The GCM IV is distinct for every encryption under the same key.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-004. Each encode invocation allocates an IV and calls SecureRandom.nextBytes, but the evidence does not establish uniqueness across all invocations.

### `The PBEKeySpec salt has randomized provenance.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-002, SRC-003, SRC-004, SPEC-002. The supplied salt combines a build-time app-salt prefix with bytes of the user-provided string. No salt randomization is shown on this path, but the evidence does not establish how every user-provided value was generated.

### `The PBEKeySpec iteration count is at least 10000.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-002. The four-argument constructor receives the constant 600000.

### `The password material supplied to PBEKeySpec does not originate from a String.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-002. The constructor's password array is made by calling toCharArray on the String parameter userSalt.

### `The PBEKeySpec is cleared after construction and use.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-002. deriveKey contains no clearPassword call and passes the specification to an external SecretKeyFactory provider; the supplied evidence does not establish whether that provider clears it.

### `The PBEKeySpec construction uses the required four-argument overload.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-002. The source supplies password, salt, iteration count and key length.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The encryption GCM parameters use randomized or prepared IV material.**
  CONST-001 classifies the IV argument as constant-derived, which under the supplied material classification does not satisfy randomized or prepared provenance. SRC-001 nevertheless shows nextBytes(iv) after allocation and before initialization; the entries conflict about the bytes passed to the call.

- **The password material supplied to PBEKeySpec does not originate from a String.**
  The constructor's password array is made by calling toCharArray on the String parameter userSalt.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Generate a fresh cryptographic salt for each encryption and include it in a versioned ciphertext. Retain legacy decryption, including handling possible collisions between a version marker and an old ciphertext's IV. Older installations will not be able to read the new format.

- The reported operation uses AES/GCM/NoPadding with an AES key derived using PBKDF2WithHmacSHA256.
- The app presents the encoded result for copying and tells users to share the key with the recipient separately.
- APP_SALT is compiled into BuildConfig from a build environment value or a default; the complete PBE salt also includes user input.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C1, C3, C4

**Strategy:** Generate a fresh cryptographic salt for each encryption and include it in a versioned ciphertext. Retain legacy decryption, including handling possible collisions between a version marker and an old ciphertext's IV. Older installations will not be able to read the new format.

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
- [official](https://kotlinlang.org/docs/packages.html) — The import list alone does not determine the declaration of an unqualified name.
- [official](https://developer.android.com/build/gradle-tips) — BuildConfig can contain custom fields defined by build configuration.
