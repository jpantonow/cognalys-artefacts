<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `fetch`

**Project:** `com.gelakinetic.mtgfam_99.apk`  
**Class:** `com.gelakinetic.mtgfam.helpers.tcgp.MarketPriceFetcher$1`  
**Specification:** `IvParameterSpecSpec`  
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

no randomized source of the iv given to IvParameterSpec(byte[]) was observed

## Confirmed cause

The governed javax.crypto.spec.IvParameterSpec(byte[]) call is present, but its iv argument is sk.getEncoded(), where sk was constructed from compiled resource text. This is fixed key-derived material, not the randomized[iv] provenance the rule requires. The constructed IV is then supplied to the AES/CBC decryption initialization.

## Confirmed facts

- fetch constructs an IvParameterSpec using sk.getEncoded() as its sole constructor argument.
- The source-level IV argument is derived from R.string.key_lastLegalityUpdate, a value compiled into the application, through SecretKeySpec and SecretKey.getEncoded().
- The CrySL specification requires randomized[iv] for either governed IvParameterSpec constructor event and ensures preparedIV[this] after the event.
- When the decrypt helper is invoked from this path, it obtains AES/CBC/PKCS5Padding and initializes it in DECRYPT_MODE with the constructed IV parameter and the same SecretKey.
- In the three reported runtime executions, the byte material reaching the governed call had one distinct fingerprint.
- The supplied evidence does not establish a security impact beyond the violated static randomized-provenance requirement.

## Unsupported hypotheses

None reported.

## Missing evidence

- What exact producer and transformation semantics the detector uses to establish randomized[iv].
- How the specification's offset and len constraints apply to its one-argument constructor event.
- Which provider serves Cipher.getInstance("AES/CBC/PKCS5Padding") and what IV parameters that provider accepts.
- Whether an encryption counterpart exists, and if so, how it generates, stores, transmits, or recovers its IV.
- Whether the compiled resource-derived key and IV material is compatible with ciphertext produced or consumed outside the reviewed source.

## Predicate assessment

### `The byte array supplied to the governed IvParameterSpec constructor has the randomized provenance required by the specification.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, CONST-001, SPEC-001. The IV argument is sk.getEncoded(). The SecretKeySpec input is built from the compiled resource R.string.key_lastLegalityUpdate through substring and UTF-8 encoding, and the constant-material flow explicitly traces those compiled-in bytes through sk to IvParameterSpec(sk.getEncoded()). Compiled-in material is not randomized provenance.

### `The constructed IvParameterSpec object has the preparedIV predicate ensured by the specification after the constructor event.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source constructs an IvParameterSpec object, and the specification declares preparedIV[this] as an ENSURES predicate for either governed constructor event.

### `The specification's declared offset and length constraints are satisfiable for the one-argument constructor event.` — unknown (the evidence does not decide)

Evidence IDs: SPEC-001. The specification declares constraints involving offset and len even though its one-argument event binds only iv. The supplied specification expressly leaves the binding and enforcement of offset and len for that event unresolved.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The byte array supplied to the governed IvParameterSpec constructor has the randomized provenance required by the specification.**
  The IV argument is sk.getEncoded(). The SecretKeySpec input is built from the compiled resource R.string.key_lastLegalityUpdate through substring and UTF-8 encoding, and the constant-material flow explicitly traces those compiled-in bytes through sk to IvParameterSpec(sk.getEncoded()). Compiled-in material is not randomized provenance.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Replace the key-derived IV protocol rather than generating a new IV during decryption. The encryption-side producer must generate an unpredictable CBC IV per encryption, store or transmit that IV with the ciphertext in a versioned/self-describing representation, and the decryption path must recover that record-specific IV. Existing ciphertext must be re-encrypted, migrated, or explicitly retired before removal of the fixed-IV path; a decryption fallback that reconstructs the same key-derived IV would retain the reported predicate.

- fetch constructs an IvParameterSpec using sk.getEncoded() as its sole constructor argument.
- The source-level IV argument is derived from R.string.key_lastLegalityUpdate, a value compiled into the application, through SecretKeySpec and SecretKey.getEncoded().
- The CrySL specification requires randomized[iv] for either governed IvParameterSpec constructor event and ensures preparedIV[this] after the event.
- When the decrypt helper is invoked from this path, it obtains AES/CBC/PKCS5Padding and initializes it in DECRYPT_MODE with the constructed IV parameter and the same SecretKey.
- In the three reported runtime executions, the byte material reaching the governed call had one distinct fingerprint.
- The supplied evidence does not establish a security impact beyond the violated static randomized-provenance requirement.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005, CLM-006

**Strategy:** Replace the key-derived IV protocol rather than generating a new IV during decryption. The encryption-side producer must generate an unpredictable CBC IV per encryption, store or transmit that IV with the ciphertext in a versioned/self-describing representation, and the decryption path must recover that record-specific IV. Existing ciphertext must be re-encrypted, migrated, or explicitly retired before removal of the fixed-IV path; a decryption fallback that reconstructs the same key-derived IV would retain the reported predicate.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/IvParameterSpec.html) — `IvParameterSpec` represents an IV; its constructors copy input bytes; `getIV()` returns a new array; the class is available since Java 1.4.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/crypto/Cipher.html) — For encryption/key wrapping without needed parameters, a provider is to generate them; for decryption/key unwrapping, absent required parameters cause an exception.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — The same parameters used for encryption must be used for decryption.
- [official](https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-38a.pdf) — CBC/CFB encryption IVs must be unpredictable; OFB IVs must be unique per encryption execution; IVs need not be secret and may be transmitted with ciphertext.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/IvParameterSpec.crysl) — The rule is scoped to `javax.crypto.spec.IvParameterSpec`, declares the `IvParameterSpec(iv)` and `IvParameterSpec(iv, offset, len)` events, requires `randomized[iv]`, and ensures `preparedIV[this]`.
