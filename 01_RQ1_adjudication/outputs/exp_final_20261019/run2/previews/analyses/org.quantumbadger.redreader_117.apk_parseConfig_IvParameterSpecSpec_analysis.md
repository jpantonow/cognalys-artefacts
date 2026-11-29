<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `parseConfig`

**Project:** `org.quantumbadger.redreader_117.apk`  
**Class:** `org.quantumbadger.redreader.common.General`  
**Specification:** `IvParameterSpecSpec`  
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

no randomized source of the iv given to IvParameterSpec(byte[]) was observed

## Confirmed cause

The governed javax.crypto.spec.IvParameterSpec(byte[]) call receives a newly allocated 16-byte zero-filled array that has no write or randomized source before the call, violating the CrySL required randomized[iv] predicate.

## Confirmed facts

- General.parseConfig invokes the imported javax.crypto.spec.IvParameterSpec constructor with one argument, ByteArray(16).
- The IV argument at the constructor site is a newly allocated 16-byte zero-filled array that is not written before it is passed to IvParameterSpec.
- The verified CrySL specification requires randomized[iv] for either governed IvParameterSpec constructor event and ensures preparedIV[this] for the constructed object.
- The newly constructed IvParameterSpec object is passed to cipher.init together with Cipher.DECRYPT_MODE, an AES SecretKeySpec built from b1, and a Cipher obtained for AES/CBC/PKCS5PADDING.
- The runtime detector measured a single IV-material fingerprint across 99 reporting executions at the governed constructor site.
- initAppConfig reads configuration bytes, partitions them into buf arrays, and invokes parseConfig(id, buf) for every id produced by appIds(context).
- The resulting decrypted plaintext is decoded as two UTF strings and supplied to an action callback; the supplied caller uses that callback to set a GlobalConfig field reflectively.

## Unsupported hypotheses

None reported.

## Missing evidence

- What code or data format produces the configuration bytes passed as b2 to parseConfig?
- What IV and cipher parameters, if any, were used when those b2 bytes were encrypted?
- Does the configuration format require a fixed IV for legacy compatibility, carry an IV with ciphertext, or obtain it from another source?
- How does the CrySL implementation apply its offset and len constraints to the one-argument c1 constructor event, for which those variables are not syntactically bound?
- Whether any ciphertext records outside the observed runs use a different IV-related format or parameter convention.

## Predicate assessment

### `The byte-array argument to the governed IvParameterSpec(byte[]) constructor has randomized provenance, as required by the CrySL rule.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The constructor argument is a directly allocated ByteArray(16). The supplied source states that no write occurs before it is passed, and the runtime measurement observed one IV-material fingerprint in all 99 reporting runs. This fixed zero-filled array cannot have randomized provenance.

### `The byte array passed to the one-argument IvParameterSpec constructor contains 16 bytes.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The source directly constructs ByteArray(16) as the constructor argument.

### `The constructed IvParameterSpec object receives the CrySL preparedIV[this] predicate after the constructor event.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The verified specification declares preparedIV[this] as an ENSURES predicate for the governed constructor, and the source invokes the imported javax.crypto.spec.IvParameterSpec one-argument constructor.

### `The CrySL offset and len constraints are satisfied for the one-argument constructor event.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The specification declares offset and len constraints for c1 but does not bind offset or len in that event and does not state how they are evaluated. The supplied source provides only the one ByteArray argument.

### `The IV used for Cipher.DECRYPT_MODE corresponds to the parameters used when the processed ciphertext was encrypted.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-003. The source establishes AES/CBC decryption of b2 with the zero-filled IV, but it does not provide the producer, encryption parameters, or format contract for b2. The supplied external contract states that decryption requires the same parameters used for encryption, but does not establish whether that condition holds here.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The byte-array argument to the governed IvParameterSpec(byte[]) constructor has randomized provenance, as required by the CrySL rule.**
  The constructor argument is a directly allocated ByteArray(16). The supplied source states that no write occurs before it is passed, and the runtime measurement observed one IV-material fingerprint in all 99 reporting runs. This fixed zero-filled array cannot have randomized provenance.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not replace the decryption IV with a newly generated random value: decryption must use the parameters associated with its ciphertext. A safe remediation requires identifying the configuration ciphertext producer and format, then using a per-record IV carried with or otherwise reliably associated with each ciphertext, with a compatibility path for already produced records if they use the fixed-IV convention.

- General.parseConfig invokes the imported javax.crypto.spec.IvParameterSpec constructor with one argument, ByteArray(16).
- The IV argument at the constructor site is a newly allocated 16-byte zero-filled array that is not written before it is passed to IvParameterSpec.
- The verified CrySL specification requires randomized[iv] for either governed IvParameterSpec constructor event and ensures preparedIV[this] for the constructed object.
- The newly constructed IvParameterSpec object is passed to cipher.init together with Cipher.DECRYPT_MODE, an AES SecretKeySpec built from b1, and a Cipher obtained for AES/CBC/PKCS5PADDING.
- The runtime detector measured a single IV-material fingerprint across 99 reporting executions at the governed constructor site.
- The evidence does not establish the encryption-time IV, the producer of b2, or whether the zero IV corresponds to the ciphertext processed by parseConfig.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005, CLM-008

**Strategy:** Do not replace the decryption IV with a newly generated random value: decryption must use the parameters associated with its ciphertext. A safe remediation requires identifying the configuration ciphertext producer and format, then using a per-record IV carried with or otherwise reliably associated with each ciphertext, with a compatibility path for already produced records if they use the fixed-IV convention.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/IvParameterSpec.html) — `IvParameterSpec` represents an IV; its constructors copy input bytes; `getIV()` returns a new array; the class is available since Java 1.4.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/crypto/Cipher.html) — For encryption/key wrapping without needed parameters, a provider is to generate them; for decryption/key unwrapping, absent required parameters cause an exception.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — The same parameters used for encryption must be used for decryption.
- [official](https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-38a.pdf) — CBC/CFB encryption IVs must be unpredictable; OFB IVs must be unique per encryption execution; IVs need not be secret and may be transmitted with ciphertext.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/IvParameterSpec.crysl) — The rule is scoped to `javax.crypto.spec.IvParameterSpec`, declares the `IvParameterSpec(iv)` and `IvParameterSpec(iv, offset, len)` events, requires `randomized[iv]`, and ensures `preparedIV[this]`.
