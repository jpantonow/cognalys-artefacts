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
- **Runtime security impact:** `not_established`
- **Scope:** `complete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

unknown

## Confirmed cause

The finding matches the rule's documented false-positive shape for a two-argument GCMParameterSpec c1 call whose globally stated offset and len constraints are unbound and have unspecified evaluation semantics.

## Confirmed facts

- CryptoUtils.createCipher selects the transformation AES/GCM/NoPadding.
- On the non-null-nonce branch, CryptoUtils.createCipher constructs javax.crypto.spec.GCMParameterSpec with a 128-bit tag length and supplies that specification to Cipher.init.
- The constructor call is reached only after a non-null check of its nonce source.
- The CrySL rule permits the 128-bit tag length used at this constructor site, but requires randomized[src] and leaves c1 evaluation of unbound offset and len unspecified.
- Encryption captures cipher.getIV() and the final 16 bytes of cipher.doFinal output in the CryptResult returned by CryptoUtils.encrypt.

## Unsupported hypotheses

None reported.

## Missing evidence

- What provenance establishes randomized[src] for each runtime nonce passed to the c1 constructor?
- How does the detector implementation evaluate offset and len constraints for c1, where those variables are not bound by the two-argument event?
- Which provider is selected at runtime for AES/GCM/NoPadding, and does it accept the actual tag length and IV length?
- Are IVs generated for all encryption operations unique for each encryption key across the application lifetime?
- Do CryptResult and CryptParameters preserve the encryption IV/tag through the relevant storage and retrieval paths?
- Do all decryption call paths receive the original authentication tag and handle authentication failure according to the intended application behavior?

## Predicate assessment

### `The constructed parameter object is an instance of javax.crypto.spec.GCMParameterSpec created through the two-argument constructor event c1.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. CryptoUtils imports javax.crypto.spec.GCMParameterSpec and constructs it as new GCMParameterSpec(CRYPTO_AEAD_TAG_SIZE * 8, nonce).

### `The GCM authentication-tag length supplied to the constructed GCMParameterSpec is in the CrySL allow-list.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. CRYPTO_AEAD_TAG_SIZE is 16 bytes, so the supplied expression CRYPTO_AEAD_TAG_SIZE * 8 evaluates to 128 bits, which the rule permits.

### `The IV source supplied to the two-argument GCMParameterSpec constructor is non-null.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, WEB-001. The constructor executes only in the nonce != null branch, and nonce is its src argument.

### `The IV source supplied to the GCMParameterSpec constructor satisfies randomized[src].` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-003, SRC-007, SPEC-001, WEB-004. The constructor receives the createCipher nonce parameter. The supplied source shows decryption paths where nonce values originate from stored parameters or imported data, but does not establish the required randomized provenance at each constructor invocation; the rule also does not define how randomized[src] is evidenced.

### `The two-argument c1 constructor event satisfies every CrySL constraint that the rule applies to that event.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-004. The tag-length and non-null source facts are established, but the rule places offset and len constraints globally without binding those variables in c1. The rule text does not define their evaluation for c1, and randomized[src] is also unestablished.

### `The constructed GCMParameterSpec is supplied to Cipher.init before createCipher returns on the non-null-nonce path.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The local spec is passed as the third argument to cipher.init(opmode, key, spec), followed by return cipher.

### `The Cipher returned by createCipher is initialized before return on each control-flow branch.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The non-null-nonce branch calls cipher.init(opmode, key, spec), and the null-nonce branch calls cipher.init(opmode, key), before the common return statement. Exceptions declared by the method prevent a return rather than return an uninitialized cipher.

### `The selected runtime cryptographic provider supports AES/GCM/NoPadding with the 128-bit tag length used by this code.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-001, SPEC-001. The source selects the transformation AES/GCM/NoPadding and constructs a 128-bit GCM parameter specification, but the supplied evidence does not identify or document the provider selected at runtime. Provider support is provider-dependent.

### `Every GCM encryption invocation maintains IV uniqueness for its key.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-002, SPEC-001, WEB-003. Encryption initializes a Cipher without an explicit nonce and subsequently records cipher.getIV(), but the supplied evidence does not establish the provider's IV-generation behavior, the key/IV pairs across invocations, or the absence of reuse. Per-key IV uniqueness is a separate GCM requirement.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not change CryptoUtils for this finding. Reconsider only if the rule/detector supplies defined c1 semantics for its unbound offset and len constraints, or if a separately reported predicate is independently established as violated in source.

- On the non-null-nonce branch, CryptoUtils.createCipher constructs javax.crypto.spec.GCMParameterSpec with a 128-bit tag length and supplies that specification to Cipher.init.
- The constructor call is reached only after a non-null check of its nonce source.
- The CrySL rule permits the 128-bit tag length used at this constructor site, but requires randomized[src] and leaves c1 evaluation of unbound offset and len unspecified.

## Forward compatibility

**Status:** `preserved`

Claim IDs: CLM-002, CLM-003, CLM-004

**Strategy:** Do not change CryptoUtils for this finding. Reconsider only if the rule/detector supplies defined c1 semantics for its unbound offset and len constraints, or if a separately reported predicate is independently established as violated in source.

## External sources

- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/javax/crypto/spec/GCMParameterSpec.html) — `GCMParameterSpec` supplies GCM tag length and IV parameters; it has the documented two- and four-argument constructors and stated validation behavior; tag/provider support is qualified by the provider.
- [official](https://developer.android.com/reference/javax/crypto/spec/GCMParameterSpec) — Android documents the `GCMParameterSpec` constructors and accessors as added in API level 19.
- [official](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf) — SP 800-38D permits deterministic and random-bit-generator-based IV constructions, requires practical per-key IV uniqueness, recommends 96-bit IV support, and specifies GCM tag sizes including 128 through 32 bits subject to stated conditions.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/GCMParameterSpec.crysl) — The rule is scoped to `javax.crypto.spec.GCMParameterSpec`; recognizes `GCMParameterSpec(tagLen, src)` and `GCMParameterSpec(tagLen, src, offset, len)`; and states the quoted constraints, requirement, and ensured predicate.
