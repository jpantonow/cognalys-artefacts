<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `encryptDeterministically`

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
- **Runtime security impact:** `not_established`
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

no randomized source of the iv given to IvParameterSpec(byte[]) was observed

## Confirmed cause

The finding is a documented CrySL false-positive shape: the IV argument is obtained from an unmodeled helper result (`s2v`) and copied/transformed before construction, so static `randomized[iv]` provenance is not established. This confirms the reason the detector result cannot be treated as a confirmed source-level violation, not that the IV is cryptographically safe [C-002, C-003, C-006; BYTE-001, WEB-007].

## Confirmed facts

- The shipped APK's `AesSiv.encryptDeterministically(byte[], byte[])` method requests `AES/CTR/NoPadding`, constructs `javax.crypto.spec.IvParameterSpec` through its one-argument byte-array constructor, and supplies that object to `Cipher.init`.
- The byte array passed to `IvParameterSpec(byte[])` is a clone of the `s2v` return value after bit-masking bytes 8 and 12.
- The CrySL rule scoped to `javax.crypto.spec.IvParameterSpec` declares the one-argument constructor as event `c1`, requires `randomized[iv]`, and ensures `preparedIV[this]`.
- The application build declares `androidx.security:security-crypto:1.1.0`, and the supplied dependency context records `com.google.crypto.tink:tink-android:1.8.0` as a transitive likely dependency reached through that artifact.

## Unsupported hypotheses

- The exact ownership of the reported class by the recorded Tink artifact is inferred rather than demonstrated by supplied resolved artifact contents.

## Missing evidence

- What values and provenance does `AesSiv.s2v(byte[][])` produce for the specific array passed to `IvParameterSpec`?
- Which source APIs, helper methods, interprocedural summaries, and transformations cause the reporting analyzer to recognize `randomized[iv]`?
- How does the CrySL rule resolve `offset` and `len` for its one-argument `c1` event, where those variables are not event-bound?
- Which provider supplies the requested `AES/CTR/NoPadding` cipher, and what IV length and parameter requirements does that provider enforce?
- What semantic operation is intended by the integer mode argument passed to `Cipher.init`, and what IV uniqueness or reuse conditions apply under the relevant key scope?
- Which resolved artifact definitively carries the shipped `AesSiv` implementation, and is an official fixed version or migration path available?

## Predicate assessment

### `The shipped method invokes the governed one-argument constructor `javax.crypto.spec.IvParameterSpec(byte[])`.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-007. The bytecode creates `Ljavax/crypto/spec/IvParameterSpec;` and invokes its `([B)V` constructor with register `v2`. The CrySL rule declares this constructor shape as event `c1`.

### `The byte-array argument supplied to the governed `IvParameterSpec(byte[])` constructor has the CrySL-required `randomized[iv]` predicate.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-007. The supplied bytecode establishes only that `v2` is cloned from the result of `AesSiv.s2v(byte[][])` and then has bytes 8 and 12 masked before construction. The implementation and provenance of `s2v` are not supplied, and the rule does not define which sources or transformations establish `randomized[iv]`.

### `The governed constructor construction produces the CrySL ensured predicate `preparedIV[this]` for the constructed parameter object.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-007. The CrySL rule declares `preparedIV[this]` as an ensured predicate after either constructor event, and the supplied bytecode invokes the one-argument governed constructor.

### `The one-argument constructor event meets all CrySL constraint values applicable to that event.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-007. The rule text declares `length[iv] >= offset + len`, `offset >= 0`, and `len > 0`, but does not bind `offset` or `len` in its one-argument `c1: IvParameterSpec(iv)` event. The supplied bytecode also does not establish the runtime length of `v2`.

### `The IV parameter object is constructed before it is supplied to `Cipher.init` in the shipped method.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. The bytecode invokes `IvParameterSpec.<init>([B)` at offset `003b`, then invokes `Cipher.init(int, Key, AlgorithmParameterSpec)` with that object at offset `003f`.

### `The IV bytes supplied to `Cipher.init` satisfy the applicable transformation- and provider-specific IV requirements.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-001, WEB-003, WEB-007. The bytecode requests `AES/CTR/NoPadding`, but does not identify the provider, establish the operation semantics represented by the integer mode argument, establish the length of `v2`, or establish IV lifecycle properties such as uniqueness or reuse. The `IvParameterSpec` rule does not decide those conditions.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not force or constrain `com.google.crypto.tink:tink-android` transitively. If an authoritative Tink or AndroidX security release later identifies this implementation as defective and supplies a fixed compatible release, change the directly declared parent (`androidx.security:security-crypto`) rather than independently pinning Tink, then validate crypto-data compatibility and the normal module pipeline.

- The shipped APK's `AesSiv.encryptDeterministically(byte[], byte[])` method requests `AES/CTR/NoPadding`, constructs `javax.crypto.spec.IvParameterSpec` through its one-argument byte-array constructor, and supplies that object to `Cipher.init`.
- The byte array passed to `IvParameterSpec(byte[])` is a clone of the `s2v` return value after bit-masking bytes 8 and 12.
- The CrySL rule scoped to `javax.crypto.spec.IvParameterSpec` declares the one-argument constructor as event `c1`, requires `randomized[iv]`, and ensures `preparedIV[this]`.
- The application build declares `androidx.security:security-crypto:1.1.0`, and the supplied dependency context records `com.google.crypto.tink:tink-android:1.8.0` as a transitive likely dependency reached through that artifact.
- The exact ownership of the reported class by the recorded Tink artifact is inferred rather than demonstrated by supplied resolved artifact contents.
- The supplied evidence does not establish whether the constructor argument has static randomized provenance, because the `s2v` implementation and the analyzer's predicate-source and transformation model are unavailable.

## Forward compatibility

**Status:** `unknown`

Claim IDs: C-001, C-002, C-003, C-004, C-005, C-006

**Strategy:** Do not force or constrain `com.google.crypto.tink:tink-android` transitively. If an authoritative Tink or AndroidX security release later identifies this implementation as defective and supplies a fixed compatible release, change the directly declared parent (`androidx.security:security-crypto`) rather than independently pinning Tink, then validate crypto-data compatibility and the normal module pipeline.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/IvParameterSpec.html) — `IvParameterSpec` represents an IV, copies constructor input, returns copied IV data, and is documented since Java 1.4.
- [official](https://docs.oracle.com/en/java/javase/17/security/java-cryptography-architecture-jca-reference-guide.html) — An IV should be random and is not required to be secret; `IvParameterSpec` is used to pass an IV to applicable cipher initializations.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Cipher.html) — Providers may generate required parameters for encryption/wrapping when omitted, but decryption/unwrapping with omitted required parameters fails rather than generating replacements.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/SecureRandom.html) — `SecureRandom` provides a cryptographically strong random-number generator and its output must be non-deterministic.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/AlgorithmParameters.html) — `AlgorithmParameters` provides encoded parameter export through `getEncoded()` and initialization from encoded bytes through `init(byte[])`.
- [official](https://docs.oracle.com/en/java/javase/24/security/security-developer-guide.pdf) — For provider-generated AES/CBC parameters, retrieve and transfer the encoded parameters, reconstruct them for the recipient, and use the same IV for decryption.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/IvParameterSpec.crysl) — The rule is scoped to `javax.crypto.spec.IvParameterSpec`, declares the two constructor-shaped events, requires `randomized[iv]`, and ensures `preparedIV[this]`.
