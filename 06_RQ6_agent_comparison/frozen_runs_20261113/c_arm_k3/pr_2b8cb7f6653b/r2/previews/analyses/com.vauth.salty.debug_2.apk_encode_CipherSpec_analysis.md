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
- **Runtime security impact:** `not_established`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the key given to Cipher.init was already reported by the specification that produced it

## Confirmed cause

The PBEKeySpec salt is deterministically derived from the app build value and the user-supplied key rather than a fresh randomized salt source (C2, C3; SRC-001, SRC-004, SPEC-002). The reported Cipher key finding echoes that producer violation.

## Confirmed facts

- The runtime monitor reported that it did not observe the required key producer at the encryption init call in two runs; this alone does not prove the key predicate is false.
- APP_SALT is a build-config field with an environment-selected build value and a literal fallback.
- For the same user key and the same app build, deriveKey supplies the same combined salt and password characters to PBKDF2.
- The UI offers copying the encoded result and tells users to share the key with the recipient; the supplied evidence does not identify a recipient implementation.
- AES-GCM is an authenticated-encryption mode, but the source and rule do not by themselves prove a successful operation or actual tag verification on a particular run.

## Unsupported hypotheses

None reported.

## Missing evidence

- Does the applicable producer-rule chain establish generatedKey for the newly constructed SecretKeySpec?
- What randomness and reuse characteristics do users' key strings have in actual use?
- Which provider is used at runtime, and does initialization and decryption succeed on the relevant devices?
- What recipient implementations or external format requirements, if any, apply to shared encoded messages?

## Predicate assessment

### `The cipher is obtained, initialized and finalized in the required one-shot order.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The same local Cipher is obtained with getInstance, initialized for encryption and passed input to doFinal.

### `The AES transformation uses an allowed mode and padding.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The transformation is AES/GCM/NoPadding.

### `The key supplied to Cipher.init satisfies a required generated-key predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The key is derived through SecretKeyFactory and wrapped in a new SecretKeySpec. The runtime monitor did not observe the required producer in two runs, but that observation does not establish the predicate's actual status; the applicable producer definitions were not supplied.

### `The GCM parameters supplied to encryption are prepared from randomized IV material.` — violated (the requirement does not hold)

Evidence IDs: CONST-001, SRC-001, SPEC-001. CONST-001 classifies the IV argument as constant-derived material. The target source also shows SecureRandom.nextBytes writing the IV buffer before GCMParameterSpec is constructed, an apparent conflict with that classification.

### `Each GCM encryption under the same key uses a distinct IV.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-004. Each encode invocation allocates and fills a new IV buffer using SecureRandom, but the evidence does not establish that actual IV values never collide.

### `The PBEKeySpec salt comes from a randomized source.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-002, SRC-003, SRC-004, SPEC-002. The salt combines a compiled-in app value with the user-supplied key string. The source does not establish the randomness of that user input. The compiled-in component alone does not establish that the entire combined salt is constant.

### `PBEKeySpec uses the four-argument constructor.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-002. deriveKey supplies password characters, combined salt, iteration count and key length.

### `The PBEKeySpec iteration count is at least 10000.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-002. ITERATION_COUNT is 600000.

### `The PBEKeySpec password argument is not a String object.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-002. The constructor receives a character array produced by toCharArray, although that array originates from the userSalt String.

### `deriveKey calls clearPassword on its PBEKeySpec after construction.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-002. The complete deriveKey body constructs and uses the local spec but contains no clearPassword call or cleanup path.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The GCM parameters supplied to encryption are prepared from randomized IV material.**
  CONST-001 classifies the IV argument as constant-derived material. The target source also shows SecureRandom.nextBytes writing the IV buffer before GCMParameterSpec is constructed, an apparent conflict with that classification.

- **deriveKey calls clearPassword on its PBEKeySpec after construction.**
  The complete deriveKey body constructs and uses the local spec but contains no clearPassword call or cleanup path.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Write a versioned ciphertext containing a fresh cryptographically random PBKDF2 salt. Keep decoding the existing IV-plus-ciphertext format, including legacy values that happen to resemble the new format. Older installations will not understand newly encoded messages; state that compatibility consequence in review.

- APP_SALT is a build-config field with an environment-selected build value and a literal fallback.
- For the same user key and the same app build, deriveKey supplies the same combined salt and password characters to PBKDF2.
- The UI offers copying the encoded result and tells users to share the key with the recipient; the supplied evidence does not identify a recipient implementation.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C2, C3, C4

**Strategy:** Write a versioned ciphertext containing a fresh cryptographically random PBKDF2 salt. Keep decoding the existing IV-plus-ciphertext format, including legacy values that happen to resemble the new format. Older installations will not understand newly encoded messages; state that compatibility consequence in review.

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
- [official](https://kotlinlang.org/docs/packages.html) — Imports alone do not establish where the unqualified identifier ALGORITHM is declared or what it evaluates to.
