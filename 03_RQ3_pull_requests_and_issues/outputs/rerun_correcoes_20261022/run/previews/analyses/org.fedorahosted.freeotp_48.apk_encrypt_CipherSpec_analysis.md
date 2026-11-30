<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `encrypt`

**Project:** `org.fedorahosted.freeotp_48.apk`  
**Class:** `org.fedorahosted.freeotp.encryptor.EncryptedKey`  
**Specification:** `CipherSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_FINDING_NO_SAFE_FIX`

## Interpretation

The detector violation was confirmed, but the available evidence does not support a safe automatic code change. This is not classified as a false positive.

## Evidence status

- **Cause:** `inferred`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `unknown`
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the key given to Cipher.init carries a key-origin predicate the rule does not admit

## Confirmed cause

The resolved Cipher.init(Cipher.ENCRYPT_MODE, key) receives EncryptedKey.encrypt's caller-supplied key parameter. The detector reported that this value lacks a CipherSpec-admitted key-origin predicate, but the supplied source does not establish the predicate-producing provenance of every reachable key path; therefore the concrete producer-side cause is inferred rather than source-confirmed.

## Confirmed facts

- EncryptedKey.encrypt creates a resolved javax.crypto.Cipher for AES/GCM/NoPadding and initializes it in encryption mode with its key parameter.
- The encrypt path performs the source-level event sequence Get, Init, AADUpdate, DoFinal for the Cipher it creates.
- EncryptedKey records the Cipher algorithm, encrypted key bytes, and encoded Cipher parameters, and its decrypt method reconstructs AlgorithmParameters before decrypting the recorded ciphertext.
- The supplied repository contains resolved calls to EncryptedKey.encrypt from the two Android tests, Encryptor, and MasterKey.
- The supplied source establishes distinct key-input paths to EncryptedKey.encrypt, including a KeyGenerator test key, a SecretKeyFactory-derived key, and a key read from AndroidKeyStore.
- CipherSpec requires a recognized generatedKey, generatedPubkey, or generatedPrivkey predicate for key initialization, but the supplied evidence does not establish predicate production for each key-input path.
- A runtime detector reported the governed initialization source location during 12 clean-emulator runs; the supplied measurement does not identify the source expression that produced the key value.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which supplied key-input paths, if any, produce the CrySL generatedKey, generatedPubkey, or generatedPrivkey predicate required by CipherSpec.
- Which exact key-input path or paths were exercised by the reported runtime observations.
- Which provider-generated GCM nonce or IV is used on each encryption invocation, and whether it remains unique for every use of a given key.
- Whether arbitrary persisted or deserialized EncryptedKey field values preserve the constructed-instance AES/GCM authentication flow.

## Predicate assessment

### `The encryption Cipher uses an AES/GCM/NoPadding transformation allowed by CipherSpec for AES.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The resolved Cipher factory in encrypt uses the literal transformation "AES/GCM/NoPadding". CipherSpec restricts AES to GCM, CTR, CTS, CFB, or OFB with NoPadding.

### `The Cipher used by encrypt is initialized before it processes the protected key material.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SEQ-001, CTOR-001, SPEC-001. encrypt obtains a javax.crypto.Cipher and calls init(Cipher.ENCRYPT_MODE, key) before passing that same local Cipher to the constructor, which supplies AAD and calls doFinal on it.

### `The encryption operation supplies its AAD before its final plaintext-processing call.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001, WEB-001. The constructor called from encrypt invokes updateAAD(mToken bytes) before doFinal(token.getEncoded()) on the passed Cipher. CipherSpec and the documented AEAD ordering both require AAD before ciphertext/plaintext processing for GCM.

### `Each key passed to the governed encryption initialization has a CipherSpec-recognized key-origin predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SRC-002, SRC-003, TEST-001, RUN-001. The governed init receives the encrypt method's key parameter. The supplied source identifies several callers and key construction paths, but does not establish that the required generatedKey, generatedPubkey, or generatedPrivkey predicate is produced for every path. In particular, the supplied evidence does not include the producer definitions or the inter-rule predicate trace needed to decide this CrySL-specific requirement. The runtime measurement records reports at this location, but does not identify the source expression that produced the observed key.

### `Every GCM encryption under a given key uses a nonce or IV distinct from that of every other such encryption.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-001. encrypt uses the two-argument init overload and then captures provider parameters, but the supplied source does not establish the generated GCM nonce value, the provider's behavior, or uniqueness across encryptions using the same key.

### `The decryption path supplies the encryption parameters and AAD before its final ciphertext-processing call.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001, WEB-001. decrypt recreates AlgorithmParameters from mParameters, reinitializes the Cipher for decryption with those parameters, then invokes updateAAD(mToken bytes) before doFinal(mCipherText).

### `For an EncryptedKey instance constructed by encrypt, authenticated GCM decryption verifies the authentication tag before returning the recovered key bytes.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, WEB-001. encrypt selects AES/GCM/NoPadding and stores the doFinal output. decrypt initializes a Cipher from the stored transformation and parameters and returns bytes only from its doFinal result. The documented Cipher semantics state that AEAD tags are appended during encryption and verified during decryption. This establishes the constructed-instance flow, not successful decryption for arbitrary deserialized field values or all runtime providers.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not alter the generic AES/GCM Cipher flow or substitute a newly generated key until the CrySL predicate production for each reachable key path is established. If the provenance requirement is genuinely unmet, remediate the responsible key-producing path while preserving the key-selection/derivation properties required for decryption and the AndroidKeyStore path.

- EncryptedKey.encrypt creates a resolved javax.crypto.Cipher for AES/GCM/NoPadding and initializes it in encryption mode with its key parameter.
- EncryptedKey records the Cipher algorithm, encrypted key bytes, and encoded Cipher parameters, and its decrypt method reconstructs AlgorithmParameters before decrypting the recorded ciphertext.
- The supplied repository contains resolved calls to EncryptedKey.encrypt from the two Android tests, Encryptor, and MasterKey.
- The supplied source establishes distinct key-input paths to EncryptedKey.encrypt, including a KeyGenerator test key, a SecretKeyFactory-derived key, and a key read from AndroidKeyStore.
- CipherSpec requires a recognized generatedKey, generatedPubkey, or generatedPrivkey predicate for key initialization, but the supplied evidence does not establish predicate production for each key-input path.
- A runtime detector reported the governed initialization source location during 12 clean-emulator runs; the supplied measurement does not identify the source expression that produced the key value.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-003, CLM-004, CLM-005, CLM-006, CLM-007

**Strategy:** Do not alter the generic AES/GCM Cipher flow or substitute a newly generated key until the CrySL predicate production for each reachable key path is established. If the provenance requirement is genuinely unmet, remediate the responsible key-producing path while preserving the key-selection/derivation properties required for decryption and the AndroidKeyStore path.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Cipher.html) — `Cipher` governs cryptographic cipher operations; it must be initialized for a selected mode and documents transformation, parameter, AEAD, GCM-IV, and state requirements.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/KeyGenerator.html) — `KeyGenerator` generates secret keys, and its documentation recommends explicit initialization rather than reliance on provider defaults.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/KeyPairGenerator.html) — `KeyPairGenerator` is the Java API corresponding to public/private key-pair generation.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/GCMParameterSpec.html) — `GCMParameterSpec` has been available since Java 1.7.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Cipher.crysl) — The rule is scoped by `SPEC javax.crypto.Cipher`; it models constrained events for `getInstance`, `init`, `updateAAD`, `update`, `doFinal`, and `wrap`, and includes the stated key-origin predicate expression.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/crypto/Cipher.html) — `Cipher.getInstance` accepts a transformation string, whose documented forms include an algorithm alone or algorithm/mode/padding; supported values depend on installed providers.
- [official](https://developer.android.com/reference/javax/crypto/Cipher) — Android exposes `Cipher.getInstance(String transformation)` with a transformation-string parameter.
- [official](https://docs.oracle.com/javase/specs/jls/se26/html/jls-6.html) — Java import declarations make imported types, and only explicitly static-imported members, available by simple name; the supplied imports do not establish an ordinary identifier named `mCipher`.
