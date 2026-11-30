<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `digest$okio`

**Project:** `com.flxrs.dankchat_40038.apk`  
**Class:** `okio.ByteString`  
**Specification:** `MessageDigestSpec`  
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

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA-1

## Confirmed cause

The cached okio.ByteString.digest$okio(String) implementation passes its caller-supplied String parameter directly to java.security.MessageDigest.getInstance(String) (CLM-001, CLM-002). The rendered detector message identifies that argument as SHA-1; SHA-1 violates the verified MessageDigest algorithm-membership constraint (CLM-004).

## Confirmed facts

- The cached com.squareup.okio:okio-jvm:3.9.1 artifact contains okio.ByteString.digest$okio(String), whose bytecode invokes java.security.MessageDigest.getInstance(String), update(byte[], int, int), and digest().
- In the cached method, the algorithm passed to MessageDigest.getInstance is the method's String parameter rather than a literal defined within the displayed bytecode.
- The inspected primary CrySL specification is scoped to java.security.MessageDigest and declares an algorithm allow-list of SHA-256, SHA-384, and SHA-512.
- The supplied repository scope found no direct source callers of okio.ByteString.digest$okio(java.lang.String).

## Unsupported hypotheses

None reported.

## Missing evidence

- Which Okio coordinate and version are selected, packaged, and executed by the analyzed application after Gradle dependency resolution.
- Which values can reach the digest$okio algorithm parameter, including whether SHA-1 reaches the cached factory invocation.
- Whether the returned digest-derived ByteString has persisted, network, protocol, identity, security, external-producer, or cross-release consumers.
- Whether ByteString.size() equals the data-array length and is positive for every cached-method invocation.
- Which exact CrySL rule archive and scanner version produced the diagnostic, including why its reported allow-list includes no-hyphen spellings absent from the inspected current primary rule.
- Whether the detector-reported target corresponds to the cached artifact implementation rather than a different resolved, shaded, or packaged ByteString class.

## Predicate assessment

### `The cached implementation of okio.ByteString.digest$okio invokes java.security.MessageDigest.getInstance(String).` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. The disassembly contains an invokestatic to java/security/MessageDigest.getInstance:(Ljava/lang/String;)Ljava/security/MessageDigest;.

### `The algorithm argument supplied to the cached implementation's MessageDigest.getInstance call belongs to the inspected CrySL allow-list {SHA-256, SHA-384, SHA-512}.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, SRC-001, SUP-001, WEB-005. The bytecode passes the method's String parameter directly to getInstance, but the supplied repository source contains no callers or parameter-value flow that establishes the possible argument values. The detector diagnostic is not decision evidence.

### `A MessageDigest acquisition call occurs before update(byte[], int, int) and digest() calls on the same local receiver in the cached method implementation.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. The disassembly stores the getInstance result in local 3, invokes update on local 3, and subsequently invokes digest() on local 3.

### `The byte range supplied to update(byte[], int, int) satisfies the inspected CrySL bounds length[input] >= offset + len, offset >= 0, and len > 0.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-005. The bytecode supplies ByteString.data, offset 0, and ByteString.size(), but the supplied evidence does not establish the relationship between data length and size() or that size() is positive for every invocation.

### `The digest result produced by the cached method is wrapped in a new okio.ByteString and returned.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. After digest() returns a byte array, the method invokes the okio.ByteString byte-array constructor and returns that object.

### `The inspected CrySL MessageDigest specification governs calls resolved to java.security.MessageDigest.` — confirmed (the requirement holds)

Evidence IDs: WEB-005. The primary rule source declares SPEC java.security.MessageDigest and defines getInstance, update, and digest event shapes for that governed type.

### `The reporting detector used the same CrySL rule revision and algorithm allow-list as the inspected current primary rule source.` — unknown (the evidence does not decide)

Evidence IDs: WEB-005. The inspected rule source lists three hyphenated algorithm spellings, whereas the diagnostic context reports six accepted spellings. The detector's bundled rule archive and scanner version were not supplied.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not change or upgrade Okio from this finding. The reviewed implementation is a generic third-party digest helper whose algorithm is supplied by its caller; the packet does not establish a resolved, packaged target or an authority identifying an Okio version defect and a later non-defective version. Any later remediation must preserve the selected digest's byte length and all persisted, transmitted, external, or cross-release digest contracts unless their consumers are established as absent or self-compatible.

- The cached com.squareup.okio:okio-jvm:3.9.1 artifact contains okio.ByteString.digest$okio(String), whose bytecode invokes java.security.MessageDigest.getInstance(String), update(byte[], int, int), and digest().
- In the cached method, the algorithm passed to MessageDigest.getInstance is the method's String parameter rather than a literal defined within the displayed bytecode.
- The inspected primary CrySL specification is scoped to java.security.MessageDigest and declares an algorithm allow-list of SHA-256, SHA-384, and SHA-512.
- The reviewed application is confirmed to resolve and package the cached Okio JVM artifact version 3.9.1 containing the examined method.
- The supplied scope does not establish how the digest-derived ByteString return value is consumed, including whether it is persisted, transmitted, or compared across process or release boundaries.
- The exact CrySL rule revision and algorithm spellings used by the reporting scanner are not established by the inspected current primary rule source.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-004, CLM-005, CLM-007, CLM-008

**Strategy:** Do not change or upgrade Okio from this finding. The reviewed implementation is a generic third-party digest helper whose algorithm is supplied by its caller; the packet does not establish a resolved, packaged target or an authority identifying an Okio version defect and a later non-defective version. Any later remediation must preserve the selected digest's byte length and all persisted, transmitted, external, or cross-release digest contracts unless their consumers are established as absent or self-compatible.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; `getInstance` selects the requested algorithm; `digest(byte[])` includes a final update; and digest completion resets the object.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — SHA-1, SHA-256, SHA-384, and SHA-512 are standard `MessageDigest` names; their digest lengths are 160, 256, 384, and 512 bits.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Java SE 8 requires MD5, SHA-1, and SHA-256 `MessageDigest` implementations.
- [official](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-131Ar2.pdf) — SHA-1 restrictions differ by application purpose; SHA-2 functions including SHA-256, SHA-384, and SHA-512 are acceptable for all hash-function applications under the publication's guidance.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The source declares `SPEC java.security.MessageDigest`, the listed `getInstance`/`update`/`digest` event shapes, protocol `Get, (DWOU | (Update+, Digest))+`, and the three-value hyphenated algorithm allow-list.
