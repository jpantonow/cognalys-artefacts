<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `decryptDeterministically`

**Project:** `de.jepfa.yapm.debug_202006.apk`  
**Class:** `com.google.crypto.tink.subtle.AesSiv`  
**Specification:** `IvParameterSpecSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_CAUSE_ONLY_NO_SAFE_FIX`

## Interpretation

Repository behavior and a root cause were confirmed, but the detector violation itself remains unconfirmed or unknown. No safe automatic code change is authorized.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `not_confirmed`
- **Runtime security impact:** `non_security`
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

no randomized source of the iv given to IvParameterSpec(byte[]) was observed

## Confirmed cause

The reported missing randomized[iv] condition is a documented CrySL false-positive shape: the IvParameterSpec argument is derived from the first 16 bytes of the input processed by decryptDeterministically, with the remaining input passed to Cipher.doFinal. This is input-derived IV handling for decryption, not evidence that this method must generate a fresh encryption IV [CLM-001, CLM-002, CLM-003, CLM-004].

## Confirmed facts

- The shipped APK bytecode for decryptDeterministically contains a javax.crypto.spec.IvParameterSpec(byte[]) construction.
- The constructed IV parameter is based on a 16-byte prefix of method parameter v9, with the high bit cleared at positions 8 and 12 before construction.
- The method requests a Cipher instance for AES/CTR/NoPadding, initializes it with the constructed IvParameterSpec and an AES SecretKeySpec, and calls doFinal on the bytes after the first 16 input bytes.
- IvParameterSpecSpec declares randomized[iv] as a required predicate for its two governed IvParameterSpec constructor events and declares preparedIV[this] as an ensured predicate.
- The IvParameterSpec API documents copying of supplied IV bytes, but does not prescribe random-IV generation for every constructor invocation.

## Unsupported hypotheses

- The supplied dependency analysis identifies com.google.crypto.tink:tink-android:1.8.0 as the likely transitive dependency path for the external AesSiv class, through androidx.security:security-crypto.

## Missing evidence

- What is the origin of method parameter v9 at actual call sites, including whether the first 16 bytes originate from encryption output, storage, a message format, or another source?
- Which analyzer configuration, generator models, dataflow summaries, and byte transformations establish randomized[iv] for the detector that reported the finding?
- How are offset and len evaluated for c1 in the CrySL rule when c1 binds only iv?
- Which Cipher provider does EngineFactory.CIPHER select at runtime, and what IV length and parameter requirements does that provider impose for AES/CTR/NoPadding?
- Whether the observed Cipher.init integer mode denotes a particular operation direction and whether the IV fulfills that operation's mode-specific requirements.
- Which exact resolved Maven artifact and version supplied the packaged AesSiv bytecode.
- Whether an official advisory, release note, or migration guide identifies a fixed version or compatible replacement for the likely Tink dependency.

## Predicate assessment

### `The observed constructor invocation resolves to javax.crypto.spec.IvParameterSpec(byte[]), one of the constructor events governed by IvParameterSpecSpec.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-004. The complete, non-truncated method disassembly creates Ljavax/crypto/spec/IvParameterSpec; and invokes its ([B)V constructor. The primary rule declares IvParameterSpec(iv) as event c1 for the governed type.

### `The byte-array argument passed to the observed IvParameterSpec(byte[]) invocation has the randomized[iv] provenance required by IvParameterSpecSpec.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, SUP-001, WEB-004. The array supplied to the constructor is derived from method parameter v9 through copyOfRange, clone, and two byte-mask writes. The supplied method body and the supplied caller record do not establish the origin of v9, and the rule source does not define which provenance operations establish randomized[iv]. The detector diagnostic is not used as evidence for this predicate.

### `The rule-wide length, offset, and selected-length constraints declared for event c1 are satisfied by the observed c1 invocation.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-004. On the normal path, the constructor argument is a clone of the first 16 bytes of v9, after a check that v9 has at least 16 bytes. However, c1 binds only iv, while the rule-wide expressions also reference offset and len. The supplied rule source does not define how those unbound identifiers are evaluated for c1, so the complete set of declared constraints cannot be assessed.

### `The IvParameterSpecSpec c1 event establishes preparedIV for the constructed IvParameterSpec object according to the declared rule.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-004. The observed invocation matches c1, and the primary rule declares preparedIV[this] in its ENSURES clause for the governed constructor events.

### `The observed IvParameterSpec object is supplied to Cipher.init after its construction within decryptDeterministically.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. The bytecode constructs the IvParameterSpec into v6 at offsets 0035–0037 and subsequently invokes Cipher.init with v6 at offset 003b.

### `The observed Cipher.init operation accepts the AES/CTR/NoPadding parameter set and satisfies all provider- and mode-specific IV requirements.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-002, WEB-004. The method requests AES/CTR/NoPadding and calls Cipher.init, but the supplied evidence does not establish which provider EngineFactory.CIPHER selects or that provider's parameter requirements. The IvParameterSpec rule itself does not establish cipher compatibility, operation direction, IV uniqueness, or later runtime behavior.

### `The reported external class is mapped to one exact resolved dependency artifact and version in the supplied evidence.` — unknown (the evidence does not decide)

Evidence IDs: DEP-001, BYTE-001. The dependency analysis identifies com.google.crypto.tink:tink-android:1.8.0 as the likely transitive dependency, reached through androidx.security:security-crypto. It does not supply artifact metadata that conclusively attributes the packaged AesSiv class to that exact artifact and version.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not alter this decryption path, synthesize a new IV, or propose a dependency upgrade. Preserve the existing input interpretation: the 16-byte input prefix is transformed into the IV parameter and the remaining bytes are supplied to Cipher.doFinal; changing that layout would require separately established upstream remediation and compatibility authority.

- The shipped APK bytecode for decryptDeterministically contains a javax.crypto.spec.IvParameterSpec(byte[]) construction.
- The constructed IV parameter is based on a 16-byte prefix of method parameter v9, with the high bit cleared at positions 8 and 12 before construction.
- The method requests a Cipher instance for AES/CTR/NoPadding, initializes it with the constructed IvParameterSpec and an AES SecretKeySpec, and calls doFinal on the bytes after the first 16 input bytes.
- IvParameterSpecSpec declares randomized[iv] as a required predicate for its two governed IvParameterSpec constructor events and declares preparedIV[this] as an ensured predicate.
- The supplied dependency analysis identifies com.google.crypto.tink:tink-android:1.8.0 as the likely transitive dependency path for the external AesSiv class, through androidx.security:security-crypto.
- The IvParameterSpec API documents copying of supplied IV bytes, but does not prescribe random-IV generation for every constructor invocation.

## Forward compatibility

**Status:** `preserved`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-006, CLM-007

**Strategy:** Do not alter this decryption path, synthesize a new IV, or propose a dependency upgrade. Preserve the existing input interpretation: the 16-byte input prefix is transformed into the IV parameter and the remaining bytes are supplied to Cipher.doFinal; changing that layout would require separately established upstream remediation and compatibility authority.

## External sources

- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/javax/crypto/spec/IvParameterSpec.html) — `IvParameterSpec` represents an IV; constructors use supplied bytes or an indicated subrange and copy them; `getIV()` returns a new array; the class is available since Java 1.4.
- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/javax/crypto/Cipher.html) — For encryption or key wrapping, a provider generates required unspecified parameters using provider-specific defaults or random values; for decryption or key unwrapping, omitted required parameters cause an exception; encryption parameters must be available for decryption.
- [official](https://docs.oracle.com/en/java/javase/17/security/java-cryptography-architecture-jca-reference-guide.html) — JCA documents encoding `AlgorithmParameters` with `getEncoded()` and later initializing `AlgorithmParameters` from encoded data for use in decryption.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/IvParameterSpec.crysl) — The rule declares `SPEC javax.crypto.spec.IvParameterSpec`, events `IvParameterSpec(iv)` and `IvParameterSpec(iv, offset, len)`, requires `randomized[iv]`, and ensures `preparedIV[this]`.
