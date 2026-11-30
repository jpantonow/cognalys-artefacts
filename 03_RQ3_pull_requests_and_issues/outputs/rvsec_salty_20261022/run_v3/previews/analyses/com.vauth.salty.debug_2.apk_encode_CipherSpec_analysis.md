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
- **Publication:** `eligible_after_validation`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the key given to Cipher.init was already reported by the specification that produced it

## Confirmed cause

The Cipher.init key warning is echoed from the joined PBEKeySpecSpec finding: the PBEKeySpec second argument used to derive the AES SecretKeySpec is supplied through the caller/UI salt path rather than produced by a randomized source, and the resulting derived key reaches Cipher.init through `key`.

## Confirmed facts

- HashUtils.encode uses the resolved javax.crypto.Cipher API for the declared AES/GCM/NoPadding transformation.
- The reviewed encode method has the Cipher event sequence Get, Init, DoFinal.
- The key passed to encryption initialization is derived from the salt argument through PBKDF2WithHmacSHA256 and represented as an AES SecretKeySpec.
- The encrypted representation returned by encode is Base64 of the concatenation of the IV and cipher finalization output.
- The decode method expects the encoded representation to contain the IV as its prefix and supplies that IV to decrypt initialization.
- The application UI requires nonblank message and salt values before it calls encodeMessage from the EncodeTab button handler.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which installed CrySL producer specification, if any, recognizes PBKDF2-derived SecretKeySpec values as generatedKey, generatedPubkey, or generatedPrivkey?
- What effective IV byte values reach GCMParameterSpec across separate encryption operations for the same key, given the source-side SecureRandom write and the supplied constant-material-flow classification?
- What persistence implementation receives MessageRepository.insertMessage, and what protection applies to MessageEntry.originalMessage, encodedMessage, and salt after the repository handoff?
- Which provider implementation is selected at runtime for AES/GCM/NoPadding, and whether it supports the configured transformation on the target Android environment?

## Predicate assessment

### `The encryption Cipher is obtained, initialized, and finalized in the required order on the same local cipher variable.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SEQ-001, SPEC-001. encode creates cipher with Cipher.getInstance, calls cipher.init, and then calls cipher.doFinal on that local variable. The resolved-call metadata identifies these as javax.crypto.Cipher calls, and the observed sequence is Get, Init, DoFinal.

### `The selected Cipher transformation satisfies the CipherSpec AES/GCM/NoPadding transformation constraint.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. ALGORITHM is declared as AES/GCM/NoPadding. CipherSpec permits AES in GCM mode with NoPadding.

### `The encryption Cipher initialization uses a GCM parameter specification containing the configured tag length and IV argument.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. encode calls cipher.init with GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv), where the declared tag length is 128 bits.

### `The GCM nonce material passed to encryption initialization is randomized or otherwise prepared rather than compiled-in material.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, CONST-001. CONST-001 identifies the IV argument passed to GCMParameterSpec as material built through iv = ByteArray(GCM_IV_LENGTH) from compiled-in GCM_IV_LENGTH. Under the supplied constant-material rule, IV material built from compiled values is not randomized or prepared material for this requirement.

### `The key passed to Cipher.init satisfies one of CipherSpec's named key-origin predicates.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source derives keyBytes through PBKDF2WithHmacSHA256 and wraps them in SecretKeySpec before passing that result to Cipher.init. However, the supplied evidence does not define or establish production of CipherSpec's generatedKey, generatedPubkey, or generatedPrivkey predicates for this construction. Runtime monitoring reported no accepted producer for the observed key in two runs, but that observation does not define the predicate or establish the source expression responsible.

### `The encryption finalization processes the UTF-8 bytes of the encode message after initialization.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SEQ-001. encode passes message.toByteArray(StandardCharsets.UTF_8) to cipher.doFinal after cipher.init.

### `The decrypt operation receives the IV from the prefix of the decoded encoded-message byte sequence.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. decode Base64-decodes the input, extracts the first GCM_IV_LENGTH bytes as iv, and supplies that iv in GCMParameterSpec to Cipher.init in decrypt mode.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The GCM nonce material passed to encryption initialization is randomized or otherwise prepared rather than compiled-in material.**
  CONST-001 identifies the IV argument passed to GCMParameterSpec as material built through iv = ByteArray(GCM_IV_LENGTH) from compiled-in GCM_IV_LENGTH. Under the supplied constant-material rule, IV material built from compiled values is not randomized or prepared material for this requirement.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `False`

**Safe strategy:** Generate fresh PBE/KDF salt material for newly encrypted values, serialize it in a versioned self-describing ciphertext envelope together with the existing IV and ciphertext, and update decode to select the new derivation from that version while retaining the legacy IV-prefix-only decoding path for existing locally stored or pasted values.

- The key passed to encryption initialization is derived from the salt argument through PBKDF2WithHmacSHA256 and represented as an AES SecretKeySpec.
- The encrypted representation returned by encode is Base64 of the concatenation of the IV and cipher finalization output.
- The decode method expects the encoded representation to contain the IV as its prefix and supplies that IV to decrypt initialization.
- The application UI requires nonblank message and salt values before it calls encodeMessage from the EncodeTab button handler.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-003, CLM-004, CLM-005, CLM-006

**Strategy:** Generate fresh PBE/KDF salt material for newly encrypted values, serialize it in a versioned self-describing ciphertext envelope together with the existing IV and ciphertext, and update decode to select the new derivation from that version while retaining the legacy IV-prefix-only decoding path for existing locally stored or pasted values.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Cipher.html) — `Cipher` governs cryptographic encryption/decryption operations and documents initialization, transformation, parameter, IV, AEAD, and exception semantics.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — Algorithm parameters can be encoded, retained or transmitted, reconstructed, and used for decryption; AEAD ciphertext handling includes an authentication tag.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Cipher.crysl) — The rule declares `SPEC javax.crypto.Cipher`, modeled `getInstance`, `init`, `update`, `updateAAD`, `doFinal`, and `wrap` events, and the stated key-provenance requirement.
- [official](https://kotlinlang.org/spec/packages-and-imports.html) — An import introduces the declaration named by the final component of its import path; the listed type import alone does not establish a bare member name `ALGORITHM`.
- [official](https://developer.android.com/build/gradle-tips) — Custom BuildConfig fields are generated from Android build configuration, so an application-specific `BuildConfig.ALGORITHM` value is build-dependent rather than fixed by Android.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/crypto/Cipher.html) — Cipher transformations use `algorithm/mode/padding` or `algorithm` syntax, and callers should fully specify algorithm, mode, and padding rather than rely on provider defaults.
