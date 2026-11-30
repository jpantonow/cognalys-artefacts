<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `decrypt`

**Project:** `me.diamondforge.tokn.debug_22.apk`  
**Class:** `me.diamondforge.tokn.security.KeystoreManager`  
**Specification:** `GCMParameterSpecSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_FINDING_NO_SAFE_FIX`

## Interpretation

The detector violation was confirmed, but the available evidence does not support a safe automatic code change. This is not classified as a false positive.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `non_security`
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the IV material was not observed to come from a randomized source

## Confirmed cause

The reported GCMParameterSpec constructor is the governed two-argument constructor and receives the IV parsed from the encrypted record, not a newly generated IV (CLM-001, CLM-002). The detector therefore cannot observe a randomized producer at that decrypt-side call. The local producer instead initializes encryption without supplied GCM parameters and serializes the provider's cipher.iv with the ciphertext (CLM-003), while CLM-004 establishes that not every decrypt input can be proven to follow that local path. The KeyStoreSpec and CipherSpec joint reports are separate CrySL key-provenance/sequence reports and do not provide a behavior-preserving way to alter the IV accepted by decrypt.

## Confirmed facts

- KeystoreManager.decrypt uses the exact JCA GCMParameterSpec type governed by GCMParameterSpecSpec.
- KeystoreManager.decrypt configures AES/GCM/NoPadding decryption with a 128-bit authentication-tag length and an IV parsed from the first 12 bytes of decoded input.
- KeystoreManager.encrypt obtains cipher.iv after encryption initialization and serializes that IV before the encrypted bytes in its Base64 output.
- The source establishes a local encrypt/decrypt layout correspondence, but it does not establish that all values supplied to decrypt were produced by that encrypt method.
- The source does not establish the randomized provenance required by the CrySL randomized[src] predicate for every IV value reaching decrypt.
- The target Cipher is initialized for decryption before its doFinal call, with a SecretKey returned by getOrCreateKey.
- The supplied runtime observations show varying byte-array fingerprints at the reported location, but do not establish which source expression produced those bytes or whether they satisfy randomized[src].

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether every IV reaching KeystoreManager.decrypt has randomized provenance as required by the CrySL randomized[src] predicate.
- Whether every encoded input reaching decrypt was produced by the local KeystoreManager.encrypt layout rather than by persisted legacy data, another application component, or an external source.
- Whether the selected provider produces a fresh and unique IV for each encryption initialization without explicit GCM parameters.
- Whether IV uniqueness is maintained across all encryptions under a given persisted keystore key.
- Which concrete provider and runtime are deployed, and whether that provider supports the selected GCM parameters.
- How the CrySL rule evaluates its offset and len constraints for the two-argument constructor event, where those variables are not bound by that event.

## Predicate assessment

### `The GCM parameter object constructed in KeystoreManager.decrypt is the governed javax.crypto.spec.GCMParameterSpec two-argument constructor.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The target source imports javax.crypto.spec.GCMParameterSpec and constructs it with tag length and iv; the verified rule governs this constructor shape.

### `The GCM authentication-tag length supplied to the constructor is in the rule's permitted set.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. GCM_TAG_LENGTH is 16 and the constructor receives GCM_TAG_LENGTH * 8, which is 128 bits. The rule permits 128.

### `The IV byte array supplied to the GCMParameterSpec constructor is randomized.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SUP-001, SUP-002. decrypt obtains iv by decoding its encoded argument and slicing its first 12 bytes. The method does not itself generate those bytes. Although the paired encrypt method obtains cipher.iv after encryption initialization, the supplied source does not establish randomized provenance for every encoded value that can reach decrypt, and the rule does not define what evidence establishes randomized[src].

### `The GCM parameter object is constructed before it is supplied to Cipher.init for decryption.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. decrypt constructs GCMParameterSpec(GCM_TAG_LENGTH * 8, iv) as the third argument of cipher.init(Cipher.DECRYPT_MODE, key, ...).

### `The Cipher used by decrypt is initialized before decrypt invokes doFinal.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-003. decrypt obtains a Cipher, calls init with DECRYPT_MODE, the key, and the GCMParameterSpec, then invokes doFinal on that cipher.

### `The key supplied to the target Cipher initialization is obtained from the configured keystore entry.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. decrypt assigns key from getOrCreateKey. That method generates an AES AndroidKeyStore key when the alias is absent and returns the SecretKey from the entry selected by KEY_ALIAS.

### `Each GCM encryption using a given key uses an IV distinct from every other encryption using that key.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-002, WEB-003. The encrypt method initializes a new Cipher in encryption mode without explicit parameters and serializes cipher.iv, but the supplied source does not establish actual provider behavior or distinctness across all runtime encryption invocations. This lifecycle property is separate from the randomized-source predicate.

### `The selected provider supports the 128-bit GCM tag length for the target transformation.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-001. The source selects AES/GCM/NoPadding and a 128-bit tag length, but the concrete provider and runtime support were not supplied. GCMParameterSpec documentation notes that provider tag-length support can vary.

### `A successful return from decrypt follows GCM authenticated finalization of the supplied encrypted bytes.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-003. The method selects AES/GCM/NoPadding, initializes the cipher for decryption with GCM parameters, and returns cipher.doFinal(encrypted). The supplied Cipher specification describes AEAD authentication-tag verification during decryption.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Retain the provider-generated encryption-IV path and the self-contained Base64(iv || ciphertext) layout. Decryption must continue to extract and supply the IV that accompanied the ciphertext; do not generate a replacement IV during decryption or attempt to supply an application-generated IV to the AndroidKeyStore encryption operation.

- KeystoreManager.decrypt uses the exact JCA GCMParameterSpec type governed by GCMParameterSpecSpec.
- KeystoreManager.decrypt configures AES/GCM/NoPadding decryption with a 128-bit authentication-tag length and an IV parsed from the first 12 bytes of decoded input.
- KeystoreManager.encrypt obtains cipher.iv after encryption initialization and serializes that IV before the encrypted bytes in its Base64 output.
- The source establishes a local encrypt/decrypt layout correspondence, but it does not establish that all values supplied to decrypt were produced by that encrypt method.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004

**Strategy:** Retain the provider-generated encryption-IV path and the self-contained Base64(iv || ciphertext) layout. Decryption must continue to extract and supply the IV that accompanied the ciphertext; do not generate a replacement IV during decryption or attempt to supply an application-generated IV to the AndroidKeyStore encryption operation.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/GCMParameterSpec.html) — `GCMParameterSpec` holds GCM IV and tag-length parameters; it is available since Java 7 and provider support for tag lengths can vary.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Cipher.html) — For GCM encryption using a given key, callers should reinitialize with GCM parameters having a different IV after each encryption.
- [official](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf) — NIST permits deterministic and RBG-based IV construction frameworks and recommends 96-bit IV support for interoperability, efficiency, and simpler design.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/GCMParameterSpec.crysl) — The rule is scoped to `javax.crypto.spec.GCMParameterSpec`, recognizes two- and four-argument constructor-shaped events, constrains their declared values, and requires `randomized[src]`.
- [official](https://docs.oracle.com/en/java/javase/24/docs/api/java.base/javax/crypto/spec/GCMParameterSpec.html) — `GCMParameterSpec` represents GCM IV and authentication-tag-length parameters.
- [official](https://docs.oracle.com/javase/8/docs/technotes/guides/security/crypto/CryptoSpec.html) — GCM key-and-IV combinations must not be reused for encryption, and decryption of a corresponding ciphertext uses the same GCM parameters.
- [primary](https://www.rfc-editor.org/rfc/rfc5116.html) — RFC 5116 AES-GCM profiles use a 12-octet nonce and 16-octet tag and require nonce distinctness per key.
