<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `createCipher`

**Project:** `com.beemdevelopment.aegis_81.apk`  
**Class:** `com.beemdevelopment.aegis.crypto.CryptoUtils`  
**Specification:** `GCMParameterSpecSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_CAUSE_ONLY_NO_SAFE_FIX`

## Interpretation

Repository behavior and a root cause were confirmed, but the detector violation itself remains unconfirmed or unknown. No safe automatic code change is authorized.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `not_confirmed`
- **Runtime security impact:** `non_security`
- **Scope:** `complete`
- **Generation:** `blocked`
- **Publication:** `eligible_after_validation`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

unknown

## Confirmed cause

The reported unsatisfied constraint matches the rule's documented false-positive shape: the reviewed two-argument c1 constructor has an allowed 128-bit tag length, but the rule references offset and len without binding either for c1 and does not define their c1 evaluation.

## Confirmed facts

- createCipher constructs the exact imported javax.crypto.spec.GCMParameterSpec type with a 128-bit tag length when nonce is non-null.
- createCipher configures Cipher with the transformation string AES/GCM/NoPadding.
- The constructed GCMParameterSpec is passed to cipher.init in the non-null nonce branch before the Cipher is returned.
- The governed GCMParameterSpec constructor path is used by the decryption wrapper rather than the encryption wrapper in the supplied CryptoUtils source.
- The encryption helper stores the initialized Cipher IV and a separately split 16-byte authentication tag in its returned CryptParameters.
- The decryption helper combines encrypted bytes with CryptParameters.getTag() before calling Cipher.doFinal.
- Some repository callers pass nonce or IV bytes parsed from encrypted imported data into createDecryptCipher.

## Unsupported hypotheses

None reported.

## Missing evidence

- What provenance establishes randomized[src] for each nonce reaching the two-argument GCMParameterSpec constructor?
- How does the selected rule apply offset, len, source-length, and nonempty-length constraints to c1, whose event signature has no offset or len arguments?
- Does the provider selected at runtime generate a fresh IV when cipher.init(Cipher.ENCRYPT_MODE, key) is invoked without explicit parameters?
- Are generated encryption IVs retained and subsequently supplied as the nonce for the corresponding decryptions?
- Can a SecretKey value reaching createCipher originate outside the repository key-generation or key-derivation helpers?
- Do actual encryption executions ever reuse an IV with the same key?

## Predicate assessment

### `The GCMParameterSpec constructor in createCipher uses an authentication-tag length allowed by the selected rule.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. CRYPTO_AEAD_TAG_SIZE is 16 and the constructor argument is CRYPTO_AEAD_TAG_SIZE * 8, which is 128; 128 is in the rule's allowed set.

### `The nonce supplied to the two-argument GCMParameterSpec constructor satisfies the rule's randomized[src] predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-003, SRC-007, SPEC-001. The constructor receives the createCipher nonce parameter. The supplied source establishes neither a random producer nor a constant origin for all values reaching that parameter. Some repository decryption paths obtain nonce bytes from imported encrypted data, which does not establish whether those bytes were originally randomized.

### `The two-argument GCMParameterSpec invocation satisfies every applicable range and nonempty-length constraint in the selected rule.` — unknown (the evidence does not decide)

Evidence IDs: SPEC-001. The selected rule declares offset and len constraints globally, but its c1 two-argument event binds neither value. The supplied rule documentation does not define how those constraints apply to c1.

### `Each Cipher returned by createCipher is initialized before it is returned.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. createCipher obtains a Cipher and invokes cipher.init in both branches before returning it. In the non-null nonce branch, it constructs a GCMParameterSpec and supplies that spec to cipher.init.

### `The GCM parameters constructed from a non-null nonce are supplied to Cipher.init before the Cipher is returned.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. In the nonce != null branch, the source constructs GCMParameterSpec, assigns it to spec, then calls cipher.init(opmode, key, spec) and returns the Cipher afterward.

### `Successful AES-GCM decryption in the createDecryptCipher/CryptoUtils.decrypt path verifies the supplied authentication tag before plaintext is returned.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SRC-002, WEB-003. The decryption helper appends params.getTag() to the ciphertext before cipher.doFinal and returns plaintext only after doFinal succeeds. The configured transformation is AES/GCM/NoPadding, and the documented Cipher AEAD behavior verifies the tag during decryption.

### `Distinct AES-GCM encryptions under the same key use different IVs.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-002, WEB-004. The encryption wrapper invokes cipher.init(Cipher.ENCRYPT_MODE, key) without an explicit nonce and later records cipher.getIV(). The supplied source does not establish the selected provider's IV-generation behavior or establish IV uniqueness across actual encryptions under a key.

### `The SecretKey supplied to createCipher has established cryptographic provenance for every invocation.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-002, SRC-009. createCipher accepts a SecretKey parameter. The repository contains key-generation and key-derivation helpers, but the supplied evidence does not establish the origin and lifecycle of every key that can reach this method.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** No source change: retain the two-argument GCMParameterSpec construction with its 128-bit tag length. Any future rule revision should bind offset and len only for the four-argument constructor, or define their c1 semantics explicitly.

- createCipher constructs the exact imported javax.crypto.spec.GCMParameterSpec type with a 128-bit tag length when nonce is non-null.

## Forward compatibility

**Status:** `preserved`

Claim IDs: CLM-001

**Strategy:** No source change: retain the two-argument GCMParameterSpec construction with its 128-bit tag length. Any future rule revision should bind offset and len only for the four-argument constructor, or define their c1 semantics explicitly.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/GCMParameterSpec.html) — `GCMParameterSpec` supplies GCM IV and tag-length parameters; it has two documented constructors and was introduced in Java SE 7.
- [official](https://docs.oracle.com/en/java/javase/24/security/security-developer-guide.pdf) — Do not reuse a key/IV combination for encryption; explicitly reinitialize with different parameters for each encryption under a key.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/crypto/Cipher.html) — GCM AEAD encryption appends the tag to ciphertext, decryption verifies it, and AAD precedes ciphertext processing.
- [official](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf) — GCM permits deterministic and RBG-based IV constructions subject to its uniqueness requirements; it does not require every IV to be random.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/GCMParameterSpec.crysl) — The rule is scoped to `javax.crypto.spec.GCMParameterSpec` and declares `c1` and `c2` constructor-shaped events with the quoted constraints and predicates.
- [official](https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-38d.pdf) — NIST SP 800-38D specifies GCM; its IV uniqueness requirements; its recommendation for 96-bit IVs; and its allowed tag lengths and special restrictions for 64- and 32-bit tags.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/crypto/spec/GCMParameterSpec.html) — `GCMParameterSpec` accepts tag length in bits and an IV byte array, while noting that tag lengths outside standard GCM values may not be provider-supported.
