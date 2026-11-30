<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `encrypt`

**Project:** `de.jepfa.yapm.debug_202006.apk`  
**Class:** `de.jepfa.yapm.service.secret.SecretService`  
**Specification:** `CipherSpec`  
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

no generator of the key given to Cipher.init was observed

## Confirmed cause

No source-level cause for the reported required key-provenance predicate is confirmed: the key is received through secretKeyHolder and its producer or predicate propagation is not established.

## Confirmed facts

- CipherSpec governs javax.crypto.Cipher, and the reviewed encrypt method directly creates and uses a local javax.crypto.Cipher instance.
- The reviewed method creates a Cipher from a dynamic cipherName, initializes it for encryption, finalizes the supplied data in one call, and returns the resulting bytes with cipher.iv and the selected CipherAlgorithm.
- The non-integrated-IV branch fills a newly allocated IV byte array from the service SecureRandom before it initializes the Cipher with IvParameterSpec.
- Recognized downstream consumers persist encryption results after Base64 conversion, including through PreferenceService.putString.
- The reviewed encrypt method does not itself invoke updateAAD in the examined method body.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which CipherAlgorithm member is selected for each production encryption invocation.
- Whether the key passed through secretKeyHolder.secretKey satisfies a CrySL-recognized key-provenance predicate.
- Whether the active provider and actual transformation treat the integrated-IV initialization as an acceptable parameter and IV/nonce source for the relevant algorithm.
- Whether IVs/nonces remain unique for every encryption under each key across the application lifecycle.
- Whether the selected transformation provides authenticated encryption on the relevant paths.
- Whether the persisted ciphertext envelope has compatibility requirements beyond the fields established in the supplied Encrypted definition.

## Predicate assessment

### `The reviewed encryption method directly uses a javax.crypto.Cipher instance governed by CipherSpec.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The target source imports javax.crypto.Cipher, declares the local cipher with that type, creates it with Cipher.getInstance, initializes it, and invokes doFinal on it. CipherSpec is scoped to javax.crypto.Cipher.

### `Each reached doFinal(data) call in the reviewed encrypt method is preceded by creation of its local Cipher instance and by one successful initialization path.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The local cipher is assigned from Cipher.getInstance before the try block. The if/else branches each call cipher.init, and cipher.doFinal(data) occurs after that try block; an initialization exception prevents control from reaching doFinal.

### `A completed encryption path performs one initialization of the local Cipher before one-shot finalization with the data parameter.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SEQ-001, SPEC-001. The two init calls occur in mutually exclusive if/else branches, so one branch initialization is reached on a given successful invocation before cipher.doFinal(data). The supplied data argument is used in the one-shot finalization call.

### `Cipher initialization in the reviewed encrypt method uses the Cipher encryption-mode constant.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. Both branch-local initialization calls pass Cipher.ENCRYPT_MODE as their first argument.

### `The CipherSpec-required key-provenance predicate is available for the secret key supplied to the reviewed Cipher initialization.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-005. CipherSpec requires generatedKey, generatedPubkey, or generatedPrivkey evidence for a modeled key initialization. The target receives secretKeyHolder as a parameter and passes secretKeyHolder.secretKey to init, but the supplied evidence does not establish the applicable CrySL predicate producer or its propagation to this argument for all call paths.

### `The transformation selected for each reviewed encryption invocation complies with CipherSpec's transformation allow-list and parameter constraints.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-006, WEB-007. The transformation is dynamically read from secretKeyHolder.cipherAlgorithm.cipherName. Declared CipherAlgorithm possibilities include AES/GCM/NoPadding, Blowfish/CBC/PKCS5Padding, and ChaCha20/Poly1305/NoPadding, but the concrete member and provider behavior for an invocation are not established.

### `Where the non-integrated-IV branch is used, Cipher initialization receives an IV parameter object built from bytes filled by getSecureRandom(null).nextBytes immediately before initialization.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. That branch allocates iv, fills it through getSecureRandom(null).nextBytes(iv), wraps it in IvParameterSpec, and supplies ivParams to cipher.init.

### `Each encryption under a given key uses an IV or nonce that is not reused for that key.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-001. The explicit-IV branch obtains bytes from SecureRandom on each invocation, while the integrated-IV branch relies on the initialized Cipher and returns cipher.iv. The supplied code does not establish the concrete transformation, provider behavior, key lifecycle, or actual uniqueness of IV/nonce values across executions.

### `Where CipherSpec requires prepared GCM or other transformation-specific parameter predicates, the initialization parameters satisfy the applicable predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-005. The concrete transformation and integratedIvSupport value are dynamic. The evidence does not establish that the relevant CrySL producer predicates, including preparedGCM or preparedIV, are available for the actual initialization argument.

### `The selected transformation provides authenticated encryption for the reviewed encryption invocation.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-006, WEB-007. The transformation is dynamic. Declared possibilities include authenticated AEAD transformations and Blowfish/CBC/PKCS5Padding; therefore the actual authentication property cannot be decided from the supplied evidence.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not generate a new key inside encrypt or replace the supplied key without first locating and validating the existing key-provisioning and lifecycle path. Any later change must preserve decryption of the persisted ciphertext envelope, including the associated algorithm and IV fields.

- CipherSpec governs javax.crypto.Cipher, and the reviewed encrypt method directly creates and uses a local javax.crypto.Cipher instance.
- The reviewed method creates a Cipher from a dynamic cipherName, initializes it for encryption, finalizes the supplied data in one call, and returns the resulting bytes with cipher.iv and the selected CipherAlgorithm.
- The supplied evidence does not establish availability of the CrySL generatedKey, generatedPubkey, or generatedPrivkey predicate for the key passed to the reviewed Cipher initialization.
- Recognized downstream consumers persist encryption results after Base64 conversion, including through PreferenceService.putString.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-005, CLM-006

**Strategy:** Do not generate a new key inside encrypt or replace the supplied key without first locating and validating the existing key-provisioning and lifecycle path. Any later change must preserve decryption of the persisted ciphertext envelope, including the associated algorithm and IV fields.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Cipher.html) — `Cipher` governs cryptographic cipher operations and documents its API contracts and security-relevant operation requirements.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/crypto/Cipher.html) — The API documents cipher operation semantics but not an application ciphertext envelope or automatic migration path.
- [official](https://developer.android.com/privacy-and-security/cryptography) — Android recommends modern authenticated encryption when the application is free to choose and cautions against provider pinning outside Android Keystore cases.
- [official](https://developer.android.com/reference/javax/crypto/Cipher) — Android documents API-level support for listed cipher transformations including AES-GCM and ChaCha20-Poly1305.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Cipher.crysl) — The rule is scoped to `SPEC javax.crypto.Cipher` and requires the listed generated-key/public-key/private-key predicate alternatives for modeled key initialization.
- [primary](https://raw.githubusercontent.com/jenspfahl/ANOTHERpass/master/app/src/main/java/de/jepfa/yapm/model/encrypted/CipherAlgorithm.kt) — The enum maps its declared algorithm members to AES/GCM, Blowfish/CBC, or ChaCha20/Poly1305 transformation strings.
- [primary](https://raw.githubusercontent.com/jenspfahl/ANOTHERpass/master/app/src/main/java/de/jepfa/yapm/model/secret/SecretKeyHolder.kt) — `SecretKeyHolder` and `Encrypted` each declare `cipherAlgorithm` with type `CipherAlgorithm`.
