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

- **Cause:** `unknown`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `complete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the key given to Cipher.init carries a key-origin predicate the rule does not admit

## Confirmed cause

The reported governed Cipher.init receives the caller-supplied key parameter, but the supplied evidence does not establish an accepted CrySL key-origin predicate for every production value reaching that parameter.

## Confirmed facts

- EncryptedKey.encrypt uses javax.crypto.Cipher with the fully specified transformation AES/GCM/NoPadding and initializes it in ENCRYPT_MODE with its key argument.
- The encrypted payload is a plaintext SecretKey encoding, and its algorithm name is used as AAD before payload finalization.
- The target-created EncryptedKey state retains encoded Cipher parameters and ciphertext for the later decrypt path.
- The supplied tests exercise round-trip encryption and decryption using generated AES keys, but this test-only path does not establish production key provenance.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether every key reaching EncryptedKey.encrypt has CipherSpec's required key-origin predicate under the installed CrySL predicate-producer rules.
- Which provider-generated GCM IV/nonce is used for each encryption and whether values are unique for each key across all invocations.
- Whether deserialized EncryptedKey instances always contain state originally produced by the reviewed encrypt path; Gson deserialization can provide field values from stored data, and the supplied evidence does not establish integrity or origin of all persisted instances.
- Whether the runtime provider and version support and implement the observed transformation and parameter encoding as expected on all deployment devices.

## Predicate assessment

### `The encryption Cipher uses an AES/GCM/NoPadding transformation admitted by CipherSpec for AES.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The reviewed encryption method obtains a javax.crypto.Cipher for the literal transformation "AES/GCM/NoPadding". CipherSpec restricts AES to GCM, CTR, CTS, CFB, or OFB with NoPadding.

### `The encryption Cipher is obtained and initialized before AAD and payload finalization are performed on that Cipher object.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. encrypt obtains and initializes the local Cipher, then passes that same local variable to the EncryptedKey constructor. The constructor supplies AAD and calls doFinal on its Cipher parameter.

### `The encryption AAD is supplied before the encrypted payload is finalized.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The EncryptedKey constructor calls updateAAD with the plaintext key algorithm encoded as UTF-8 before calling doFinal on the plaintext key encoding.

### `The SecretKey supplied to the encryption Cipher initialization has one of CipherSpec's required key-origin predicates.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-002, SRC-003, TEST-001, SPEC-001. CipherSpec requires generatedKey, generatedPubkey, or generatedPrivkey evidence for a key-bearing init. The target accepts its key as a parameter, and the supplied repository paths include a KeyGenerator test path, a keystore retrieval path, and a SecretKeyFactory-derived path. The supplied evidence does not establish the installed predicate producers or prove that the value at each invocation has one of the required CrySL predicates.

### `Each GCM encryption under a given key uses a nonce or IV that is unique for that key.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-001. The encryption method creates a new Cipher and initializes it without an explicit GCMParameterSpec or IV. It stores provider-returned encoded parameters, but the source does not establish the provider-generated IV value or uniqueness across encryptions under the same key.

### `Ciphertext produced by the reviewed encryption path is processed with authenticated encryption on decryption.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The target encryption transform is AES/GCM/NoPadding. The corresponding decryption method supplies the same stored token-algorithm AAD before doFinal; the documented AEAD behavior of GCM verifies the authentication tag during decryption.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not alter encryption-key creation or Cipher initialization until the installed CrySL predicate producers and provenance trace establish whether the reported absence is a true key-origin violation or an analysis/modeling gap. Preserve the current AES/GCM transformation and the encrypt/decrypt state flow while that classification is resolved.

- EncryptedKey.encrypt uses javax.crypto.Cipher with the fully specified transformation AES/GCM/NoPadding and initializes it in ENCRYPT_MODE with its key argument.
- The supplied tests exercise round-trip encryption and decryption using generated AES keys, but this test-only path does not establish production key provenance.
- The supplied source does not establish the CrySL key-origin predicate for every key that reaches the governed Cipher initialization.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-004, CLM-005

**Strategy:** Do not alter encryption-key creation or Cipher initialization until the installed CrySL predicate producers and provenance trace establish whether the reported absence is a true key-origin violation or an analysis/modeling gap. Preserve the current AES/GCM transformation and the encrypt/decrypt state flow while that classification is resolved.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Cipher.html) — `Cipher` governs cryptographic cipher operations; it must be initialized for a selected mode and documents transformation, parameter, AEAD, GCM-IV, and state requirements.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/KeyGenerator.html) — `KeyGenerator` generates secret keys, and its documentation recommends explicit initialization rather than reliance on provider defaults.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/KeyPairGenerator.html) — `KeyPairGenerator` is the Java API corresponding to public/private key-pair generation.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/GCMParameterSpec.html) — `GCMParameterSpec` has been available since Java 1.7.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Cipher.crysl) — The rule is scoped by `SPEC javax.crypto.Cipher`; it models constrained events for `getInstance`, `init`, `updateAAD`, `update`, `doFinal`, and `wrap`, and includes the stated key-origin predicate expression.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/crypto/Cipher.html) — `Cipher.getInstance` accepts a transformation string, whose documented forms include an algorithm alone or algorithm/mode/padding; supported values depend on installed providers.
- [official](https://developer.android.com/reference/javax/crypto/Cipher) — Android exposes `Cipher.getInstance(String transformation)` with a transformation-string parameter.
- [official](https://docs.oracle.com/javase/specs/jls/se26/html/jls-6.html) — Java import declarations make imported types, and only explicitly static-imported members, available by simple name; the supplied imports do not establish an ordinary identifier named `mCipher`.
