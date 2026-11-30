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

The dynamic analysis observed this violation while the app ran: the key given to Cipher.init was already reported by the specification that produced it

## Confirmed facts

- `HashUtils.encode` uses resolved `javax.crypto.Cipher` calls for `getInstance`, three-argument `init`, and input-taking `doFinal`.
- The transformation requested by both encryption and decryption is `AES/GCM/NoPadding`.
- The encryption path creates and randomizes a 12-byte IV before initializing the GCM Cipher.
- The encryption path retains the IV with the GCM output, and the decryption path recovers that IV before decryption initialization.
- The key passed to the encryption Cipher is derived by `PBKDF2WithHmacSHA256` and represented as an AES `SecretKeySpec`.
- The KDF salt combines bytes from the generated `BuildConfig.APP_SALT` field with bytes from the caller-provided salt string.
- The repository-resolved caller passes `encodeMessage` parameters directly to `HashUtils.encode`.
- The selected GCM mode is an AEAD mode whose documented processing appends an authentication tag during encryption and verifies it during decryption.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the AES `SecretKeySpec` returned by `deriveKey` establishes one of CipherSpec's accepted formal key-provenance predicates.
- Whether the constructed `GCMParameterSpec` establishes CipherSpec's formal `preparedGCM` predicate.
- Which JCA provider services the AES/GCM/NoPadding request in the deployed Android runtime and whether initialization and finalization succeed there.
- Whether IV values remain unique across all encryption operations that use the same derived key.

## Predicate assessment

### `The encryption Cipher follows the required one-shot Get, Init, and input-taking DoFinal order.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001, SEQ-001. `encode` obtains a `javax.crypto.Cipher`, initializes that same local `cipher`, then invokes `doFinal` with the message bytes. The resolved calls and supplied rule identify this as the modeled one-shot finalization form.

### `The selected transformation satisfies the CipherSpec AES transformation constraint.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source defines `ALGORITHM` as `AES/GCM/NoPadding`. CipherSpec permits AES in GCM mode and requires `NoPadding`.

### `The encryption initialization key has an accepted CipherSpec key-provenance predicate.` — unknown (the evidence does not decide)

Evidence IDs: . CipherSpec requires `generatedKey[key, alg(transformation)]`, `generatedPubkey[key]`, or `generatedPrivkey[key]`. The source derives an AES `SecretKeySpec` through `SecretKeyFactory`, but the supplied material does not include the installed producer-rule definitions or a trace establishing whether that key produces an accepted CipherSpec predicate.

### `The GCM parameter object has the required CipherSpec `preparedGCM[paramSpec]` predicate.` — unknown (the evidence does not decide)

Evidence IDs: . The source constructs a `GCMParameterSpec` with a 128-bit tag length and the generated IV, but the supplied material does not define the producer rules that establish the formal CrySL `preparedGCM` predicate.

### `Each execution of the encryption path allocates a new IV buffer and fills it with `SecureRandom` before Cipher initialization.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. `encode` allocates `ByteArray(GCM_IV_LENGTH)`, calls `SecureRandom().nextBytes(iv)`, and passes that `iv` to `GCMParameterSpec` at `Cipher.init`.

### `The GCM IV is unique for every encryption performed with a given key.` — unknown (the evidence does not decide)

Evidence IDs: . The source establishes fresh random generation for each `encode` invocation, but no supplied evidence can establish the actual values and uniqueness across every execution using a given key.

### `The encryption output following the IV is supplied as the complete GCM ciphertext-and-tag input to decryption.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001, WEB-001. `encode` returns Base64 of `iv + encryptedBytes`; `decode` extracts the first IV-length bytes and passes the remaining bytes to `cipher.doFinal`. The documented GCM behavior appends an authentication tag during encryption and verifies it during decryption.

### `The AES key supplied to the encryption Cipher is algorithm-aligned with the selected AES transformation.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. `deriveKey` returns `SecretKeySpec(keyBytes, "AES")`, and `encode` supplies that value to a Cipher created for `AES/GCM/NoPadding`.

### `The deployed provider supports the selected AES/GCM/NoPadding transformation and the supplied GCM parameters.` — unknown (the evidence does not decide)

Evidence IDs: . The source requests this transformation and parameters, but no supplied runtime provider identity or successful governed Cipher execution establishes provider support in the deployed environment.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not replace the PBKDF2-derived AES key with an unrelated generated key merely to satisfy CipherSpec: doing so would change how existing ciphertext is decrypted. After the missing PBEKeySpec producer-rule evidence is obtained, preserve the AES/GCM transformation and the existing IV-prefixed ciphertext envelope, and establish a compliant, per-record PBE-salt provenance only if it can be carried through the existing encode/decode and MessageEntry lifecycle without changing the meaning of the caller-supplied salt or breaking existing records.

- `HashUtils.encode` uses resolved `javax.crypto.Cipher` calls for `getInstance`, three-argument `init`, and input-taking `doFinal`.
- The key passed to the encryption Cipher is derived by `PBKDF2WithHmacSHA256` and represented as an AES `SecretKeySpec`.
- The KDF salt combines bytes from the generated `BuildConfig.APP_SALT` field with bytes from the caller-provided salt string.
- The repository-resolved caller passes `encodeMessage` parameters directly to `HashUtils.encode`.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-005, CLM-006, CLM-007

**Strategy:** Do not replace the PBKDF2-derived AES key with an unrelated generated key merely to satisfy CipherSpec: doing so would change how existing ciphertext is decrypted. After the missing PBEKeySpec producer-rule evidence is obtained, preserve the AES/GCM transformation and the existing IV-prefixed ciphertext envelope, and establish a compliant, per-record PBE-salt provenance only if it can be carried through the existing encode/decode and MessageEntry lifecycle without changing the meaning of the caller-supplied salt or breaking existing records.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Cipher.html) — Cipher governs encryption, decryption, key wrapping, and key unwrapping; documents initialization and AEAD/nonce requirements; and does not prescribe a CrySL-specific provenance remediation or universal migration process.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Cipher.crysl) — The rule declares `SPEC javax.crypto.Cipher`, models specified Cipher method events, constrains their argument forms, and requires `generatedKey[key, alg(transformation)] || generatedPubkey[key] || generatedPrivkey[key];` for its key argument.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/KeyGenerator.html) — KeyGenerator is the JCA API for generating secret keys and recommends explicit initialization rather than relying on provider-specific defaults.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/AlgorithmParameters.html) — AlgorithmParameters supports parameter encodings via `getEncoded()` and initialization from encoded bytes via `init(byte[])`.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Oracle recommends fully specifying algorithm/mode/padding, cautions against ECB for multi-block encryption, and advises general-purpose applications not to select a provider unless necessary.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — JCA is provider-based and identifies interoperability, including potential cross-provider key use for the same algorithms, as a design goal.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/GCMParameterSpec.html) — `GCMParameterSpec` is documented as available since Java 7.
- [official](https://kotlinlang.org/spec/kotlin-spec.html#packages-and-imports) — The supplied imports do not resolve `ALGORITHM` to a declaring type or an exact runtime value.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/crypto/Cipher.html) — `Cipher.getInstance` takes a string transformation, with documented forms including `algorithm` and `algorithm/mode/padding`; provider defaults can apply when components are omitted.
