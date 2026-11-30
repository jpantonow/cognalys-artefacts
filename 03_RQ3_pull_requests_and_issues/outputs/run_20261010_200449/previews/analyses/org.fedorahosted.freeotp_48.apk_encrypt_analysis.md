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

- **Cause:** `confirmed`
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

The source-confirmed javax.crypto.Cipher.init(Cipher.ENCRYPT_MODE, key) is reported as receiving a key that lacks CipherSpec's admitted generatedKey/generatedPubkey/generatedPrivkey provenance predicate. The static-rule condition and the Cipher call are established (CLM-002, CLM-005); the concrete missing producer/model or key-lifecycle mechanism is not established.

## Confirmed facts

- CipherSpec is scoped to javax.crypto.Cipher and includes Get, Init, AADUpdate, and DoFinal events in its protocol.
- EncryptedKey.encrypt uses the explicit transformation AES/GCM/NoPadding and initializes the obtained Cipher with Cipher.ENCRYPT_MODE and its key parameter.
- The private EncryptedKey constructor supplies the token algorithm name as AAD before finalizing encryption of the token's encoded bytes.
- EncryptedKey.decrypt reconstructs AlgorithmParameters from mParameters, reinitializes a local Cipher with Cipher.DECRYPT_MODE, supplies mToken as AAD, and finalizes mCipherText.
- CipherSpec requires key initialization to have generatedKey, generatedPubkey, or generatedPrivkey predicate evidence; this is a static-rule condition rather than a generic documented Cipher API key-origin requirement.
- A production caller obtains the first EncryptedKey.encrypt argument from AndroidKeyStore and casts it to SecretKey.
- A separate production caller derives a password-based SecretKey with SecretKeyFactory and passes it as the first EncryptedKey.encrypt argument.
- The supplied test source includes calls that pass KeyGenerator-generated AES keys to EncryptedKey.encrypt, but source presence does not establish CrySL predicate production or production key provenance.
- GCM encryption requires a distinct IV for each encryption under a given key, but source does not establish the actual IV values or their lifecycle.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which CrySL predicate producers, rule revision, and analyzer dataflow model were active for the reported analysis?
- Do AndroidKeyStore-derived keys and SecretKeyFactory-derived password keys establish an allowed CipherSpec provenance predicate?
- Does the runtime provider generate a fresh GCM IV for every invocation of encrypt using the same key, and are its generated parameters always persisted and restored intact?
- Which mCipher and mParameters values can enter decrypt through Gson-deserialized backup data, and are they constrained or authenticated before use?
- Does the deployed provider support every transformation and reconstructed AlgorithmParameters combination accepted by persisted data?

## Predicate assessment

### `The encryption transformation is explicitly specified as AES/GCM/NoPadding.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. EncryptedKey.encrypt invokes Cipher.getInstance with the literal "AES/GCM/NoPadding".

### `The encryption Cipher is initialized in encryption mode before it processes AAD and plaintext.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. encrypt creates a Cipher, calls init(Cipher.ENCRYPT_MODE, key), and passes that Cipher to the constructor, which calls updateAAD before doFinal(token.getEncoded()).

### `AAD is supplied before ciphertext or plaintext processing in the source-level encryption and decryption flows.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, WEB-001. Both the constructor's encryption flow and decrypt call updateAAD before their respective doFinal(byte[]) calls. The documented GCM/CCM ordering requires AAD before ciphertext processing.

### `The decryption flow initializes its Cipher in decryption mode before processing the stored ciphertext.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. decrypt reinitializes its local Cipher with Cipher.DECRYPT_MODE, key, and reconstructed AlgorithmParameters, then calls updateAAD and doFinal(mCipherText).

### `Each key supplied to the relevant Cipher.init calls establishes an allowed CipherSpec key-provenance predicate.` — unknown (the evidence does not decide)

Evidence IDs: SPEC-001, SRC-001, SRC-002, SRC-003, TEST-001. The consulted CipherSpec requires generatedKey, generatedPubkey, or generatedPrivkey evidence for a key. Source identifies several key-producing paths, but does not establish which predicates the installed CrySL rules produce for those paths or for externally supplied AndroidKeyStore keys.

### `Every GCM encryption under a given key uses a distinct IV or nonce.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-001. encrypt supplies no explicit parameters to Cipher.init and stores provider-returned encoded parameters after finalization. The source does not establish provider IV generation behavior or the values and uniqueness of IVs across encryption operations using the same key.

### `The persisted transformation and encoded parameters are valid and compatible when decrypt is invoked.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-009. The class records cipher.getAlgorithm() and cipher.getParameters().getEncoded() during encryption, then uses mCipher and mParameters to construct AlgorithmParameters during decryption. Actual persisted or deserialized field values and provider compatibility are not established.

### `A successful decrypt invocation verifies an AEAD authentication tag for the ciphertext it receives.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-001. AES/GCM/NoPadding is requested only on the encryption path. Although Cipher documentation describes AEAD tag verification during decryption, the actual decrypt transformation, provider behavior, ciphertext, and execution outcome are not established from the supplied source.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** First obtain the active CrySL rule revision and predicate-producer rules for the analysis that emitted the diagnostic. Then select a remediation that either establishes the required provenance for each production key path or corrects the applicable analyzer policy; preserve existing encrypted-backup decryption and validate the selected Android provider behavior.

- EncryptedKey.encrypt uses the explicit transformation AES/GCM/NoPadding and initializes the obtained Cipher with Cipher.ENCRYPT_MODE and its key parameter.
- CipherSpec requires key initialization to have generatedKey, generatedPubkey, or generatedPrivkey predicate evidence; this is a static-rule condition rather than a generic documented Cipher API key-origin requirement.
- A production caller obtains the first EncryptedKey.encrypt argument from AndroidKeyStore and casts it to SecretKey.
- A separate production caller derives a password-based SecretKey with SecretKeyFactory and passes it as the first EncryptedKey.encrypt argument.
- The supplied test source includes calls that pass KeyGenerator-generated AES keys to EncryptedKey.encrypt, but source presence does not establish CrySL predicate production or production key provenance.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-002, CLM-005, CLM-006, CLM-007, CLM-008

**Strategy:** First obtain the active CrySL rule revision and predicate-producer rules for the analysis that emitted the diagnostic. Then select a remediation that either establishes the required provenance for each production key path or corrects the applicable analyzer policy; preserve existing encrypted-backup decryption and validate the selected Android provider behavior.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Cipher.html) — `Cipher` governs cryptographic operations selected by transformation and initialized with keys/parameters; fully specifying algorithm/mode/padding is recommended, and GCM requires a distinct IV for every encryption under a given key.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/SecretKeySpec.html) — `SecretKeySpec` built from supplied bytes does not validate whether those bytes are a valid key for the named algorithm; algorithm-specific key specifications are recommended for applicable checks such as DES key length and weakness.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Cipher.crysl) — The rule is scoped by `SPEC javax.crypto.Cipher` and includes the `generatedKey[key, alg(transformation)] || generatedPubkey[key] || generatedPrivkey[key];` provenance condition.
- [official](https://developer.android.com/reference/javax/crypto/Cipher) — The Android reference lists `Cipher` from API level 1 and reports availability information including `AES/GCM/NoPadding`, `GCMParameterSpec`, and `updateAAD` by API level.
- [official](https://docs.oracle.com/en/java/javase/20/docs/specs/security/standard-names.html) — Implementations may support additional algorithms, and provider-specific support must be checked in the relevant provider documentation.
