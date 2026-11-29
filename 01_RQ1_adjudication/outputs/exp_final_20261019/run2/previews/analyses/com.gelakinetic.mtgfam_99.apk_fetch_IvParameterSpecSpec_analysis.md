<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `fetch`

**Project:** `com.gelakinetic.mtgfam_99.apk`  
**Class:** `com.gelakinetic.mtgfam.helpers.tcgp.MarketPriceFetcher$1`  
**Specification:** `IvParameterSpecSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_FINDING_NO_SAFE_FIX`

## Interpretation

The detector violation was confirmed, but the available evidence does not support a safe automatic code change. This is not classified as a false positive.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

no randomized source of the iv given to IvParameterSpec(byte[]) was observed

## Confirmed cause

The governed one-argument `IvParameterSpec` constructor receives `sk.getEncoded()`, where `sk` is created from the first 16 UTF-8 bytes of compiled resource `R.string.key_lastLegalityUpdate`; this is constant-derived material rather than randomized IV material. The fixed IV then reaches decryption initialization. The source therefore violates the rule's required `randomized[iv]` predicate.

## Confirmed facts

- `MarketPriceFetcher.fetch` constructs a `SecretKeySpec` from the UTF-8 bytes of the first 16 characters of `R.string.key_lastLegalityUpdate`, then passes `sk.getEncoded()` to a one-argument `IvParameterSpec` construction.
- The IV-constructor argument is derived from `R.string.key_lastLegalityUpdate`, a value compiled into the application, through the local `SecretKeySpec` assignment.
- The verified `IvParameterSpecSpec` rule requires `randomized[iv]` for the input array to either governed constructor event and ensures `preparedIV[this]` for the constructed object.
- The runtime detector measured one distinct fingerprint for the byte material reaching the governed call over three reporting runs on the stated emulator configuration.
- The constructed IV is used by source calls to `decrypt`, whose implementation initializes a cipher with `Cipher.DECRYPT_MODE` using the supplied key and IV.
- The supplied rule does not itself establish the cipher transformation, provider requirements, encryption-versus-decryption use, IV reuse, or security impact of a constructor event.

## Unsupported hypotheses

None reported.

## Missing evidence

- How the CrySL rule binds or evaluates `offset` and `len` for its one-argument constructor event.
- Which APIs, provenance transformations, and interprocedural paths an analyzer recognizes as establishing `randomized[iv]`; this does not affect the established compiled-constant flow in this case.
- Whether the selected AES/CBC provider accepts the resulting IV length and parameter values.
- Whether the ciphertext literals or any other application data format require a particular IV representation or preservation of this fixed value.
- Whether IV handling has a broader cryptographic impact beyond the violated static randomized-provenance requirement.

## Predicate assessment

### `The byte array supplied to the governed one-argument `IvParameterSpec` constructor has randomized provenance.` — violated (the requirement does not hold)

Evidence IDs: SPEC-001, SRC-001, CONST-001. The rule requires `randomized[iv]` for the input array. The reviewed source passes `sk.getEncoded()` to `IvParameterSpec`; `sk` is built from `R.string.key_lastLegalityUpdate`. The constant-material analysis establishes that this compiled resource remains constant through `substring`, `getBytes`, `SecretKeySpec`, and `getEncoded`, rather than being randomized or read back from processed data.

### `The constructed governed `IvParameterSpec` object carries the rule's `preparedIV[this]` predicate after construction.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source imports `javax.crypto.spec.IvParameterSpec` and constructs it with `sk.getEncoded()`. The verified rule declares `preparedIV[this]` as an ensured predicate after either governed constructor event.

### `The governed construction event occurs in the order required by the rule protocol.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The rule protocol consists of a constructor event (`c1` or `c2`) as `Con`. The source contains the one-argument construction event, with no additional ordering event required by the supplied protocol.

### `The rule-declared length, offset, and len constraints are satisfied for the one-argument constructor event.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The supplied rule text declares constraints involving `offset` and `len` even for `c1: IvParameterSpec(iv)`, but does not specify how those variables are bound or evaluated for that event. The source alone therefore cannot establish the declared constraints for this construction.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The byte array supplied to the governed one-argument `IvParameterSpec` constructor has randomized provenance.**
  The rule requires `randomized[iv]` for the input array. The reviewed source passes `sk.getEncoded()` to `IvParameterSpec`; `sk` is built from `R.string.key_lastLegalityUpdate`. The constant-material analysis establishes that this compiled resource remains constant through `substring`, `getBytes`, `SecretKeySpec`, and `getEncoded`, rather than being randomized or read back from processed data.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Replace the key-derived fixed IV design with a per-encryption cryptographically random IV that is retained with each ciphertext in a versioned, self-describing representation; decryption must recover that associated IV rather than generate a new IV at decryption time. This requires identifying and changing the ciphertext producer and every representation consumer before a compatible edit can be written.

- `MarketPriceFetcher.fetch` constructs a `SecretKeySpec` from the UTF-8 bytes of the first 16 characters of `R.string.key_lastLegalityUpdate`, then passes `sk.getEncoded()` to a one-argument `IvParameterSpec` construction.
- The IV-constructor argument is derived from `R.string.key_lastLegalityUpdate`, a value compiled into the application, through the local `SecretKeySpec` assignment.
- The verified `IvParameterSpecSpec` rule requires `randomized[iv]` for the input array to either governed constructor event and ensures `preparedIV[this]` for the constructed object.
- The constructed IV is used by source calls to `decrypt`, whose implementation initializes a cipher with `Cipher.DECRYPT_MODE` using the supplied key and IV.
- The supplied rule does not itself establish the cipher transformation, provider requirements, encryption-versus-decryption use, IV reuse, or security impact of a constructor event.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C-001, C-002, C-003, C-005, C-006

**Strategy:** Replace the key-derived fixed IV design with a per-encryption cryptographically random IV that is retained with each ciphertext in a versioned, self-describing representation; decryption must recover that associated IV rather than generate a new IV at decryption time. This requires identifying and changing the ciphertext producer and every representation consumer before a compatible edit can be written.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/IvParameterSpec.html) — `IvParameterSpec` represents an IV; its constructors copy input bytes; `getIV()` returns a new array; the class is available since Java 1.4.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/crypto/Cipher.html) — For encryption/key wrapping without needed parameters, a provider is to generate them; for decryption/key unwrapping, absent required parameters cause an exception.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — The same parameters used for encryption must be used for decryption.
- [official](https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-38a.pdf) — CBC/CFB encryption IVs must be unpredictable; OFB IVs must be unique per encryption execution; IVs need not be secret and may be transmitted with ciphertext.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/IvParameterSpec.crysl) — The rule is scoped to `javax.crypto.spec.IvParameterSpec`, declares the `IvParameterSpec(iv)` and `IvParameterSpec(iv, offset, len)` events, requires `randomized[iv]`, and ensures `preparedIV[this]`.
