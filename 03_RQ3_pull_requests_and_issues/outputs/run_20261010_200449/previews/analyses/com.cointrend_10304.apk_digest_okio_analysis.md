<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `digest$okio`

**Project:** `com.cointrend_10304.apk`  
**Class:** `okio.ByteString`  
**Specification:** `MessageDigestSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_FINDING_NO_SAFE_FIX`

## Interpretation

The detector violation was confirmed, but the available evidence does not support a safe automatic code change. This is not classified as a false positive.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `unknown`
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

The reported constraint is an MD5 algorithm selection for a java.security.MessageDigest acquisition in third-party okio.ByteString.digest$okio. MD5 is outside the verified rule's SHA-256/SHA-384/SHA-512 allow-list. The inspected bytecode confirms the MessageDigest acquisition, update, digest, and returned ByteString flow; the rendered MD5 diagnostic supplies the constrained algorithm attribution for the reported event.

## Confirmed facts

- The examined cached implementation of okio.ByteString.digest$okio(java.lang.String) obtains a java.security.MessageDigest using its algorithm parameter, updates it with ByteString data, completes it with digest(), and returns a ByteString constructed from the resulting bytes.
- The supplied primary CrySL rule governs java.security.MessageDigest and requires its bound factory algorithm argument to be one of SHA-256, SHA-384, or SHA-512.
- The repository metadata supplies a cached transitive path from androidx.datastore:datastore-preferences:1.1.7 to com.squareup.okio:okio:3.4.0.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which algorithm values are supplied to okio.ByteString.digest$okio(java.lang.String) on relevant application paths?
- Does every invocation provide a positive ByteString.size() value and an input length satisfying the CrySL update range predicate?
- Which Okio coordinate and version are actually resolved and packaged in the analyzed APK?
- Does the analyzed APK package the same ByteString implementation as cached okio-jvm-3.4.0?
- Are returned digest values persisted, transmitted, protocol-visible, externally compared, or otherwise subject to a cross-release compatibility contract?
- Which detector type-resolution and value-flow trace links the reported external method to the MessageDigest specification?
- Which exact CrySL rule revision was bundled with the detector, and how does it account for any algorithm-name normalization?
- Is there an official Okio fixed version or supported replacement relevant to this finding?

## Predicate assessment

### `The cached implementation of okio.ByteString.digest$okio(java.lang.String) invokes APIs on a java.security.MessageDigest receiver governed by the supplied MessageDigest specification.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-005. The cached Okio bytecode invokes java.security.MessageDigest.getInstance(String), then invokes update(byte[], int, int) and digest() on the resulting stored receiver. The supplied primary rule declares SPEC java.security.MessageDigest.

### `The MessageDigest factory acquisition occurs before update(byte[], int, int), and that update occurs before digest(), on the same stored MessageDigest receiver.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. The bytecode stores the getInstance result in local 3, invokes update on local 3, then invokes digest() on local 3.

### `The factory algorithm argument supplied by digest$okio is one of SHA-256, SHA-384, or SHA-512.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, SUP-001. The factory argument is the method's algorithm parameter. The supplied bytecode does not determine that parameter's values, and no resolved callers or argument-value flow establish them.

### `The update(byte[], int, int) offset supplied by digest$okio is non-negative.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. The bytecode supplies constant integer 0 as the update offset.

### `The update(byte[], int, int) length supplied by digest$okio is greater than zero.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001. The update length is obtained by invoking ByteString.size(). The supplied bytecode does not establish that this value is positive for every invocation.

### `The byte-array input passed to update(byte[], int, int) has length at least offset plus length.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001. The supplied bytecode passes the ByteString data field, offset 0, and the result of size(), but does not provide the implementation or invariant needed to establish their required relationship.

### `The cached digest$okio invocation sequence conforms completely to the supplied MessageDigest CrySL protocol and predicates.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-005. The acquisition-update-digest ordering is established, but complete conformance also depends on the unresolved factory-algorithm membership and update range predicates.

### `The analyzed APK resolves and packages the same Okio ByteString implementation as the examined cached okio-jvm-3.4.0 artifact.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, DEP-001. The bytecode is explicitly bounded to a local Gradle-cache artifact, and its evidence states that the analyzed APK may ship a different version. No resolved dependency graph or packaged-artifact inventory was supplied.

### `The digest value returned by digest$okio has no persisted, transmitted, protocol, identity, or security-relevant consumer.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, SUP-001. The method returns a newly constructed ByteString containing the digest bytes, but the supplied scope does not establish consumers of that returned value in the packaged application or outside the examined checkout.

### `An official Okio release note, advisory, or migration guide establishes a fixed version or supported replacement for this dependency finding.` — unknown (the evidence does not decide)

Evidence IDs: . No official Okio release or migration source is supplied. The examined evidence therefore does not establish a target version or replacement.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not upgrade or constrain Okio from this finding. First establish the resolved and packaged Okio coordinate/version and obtain an authoritative Okio advisory, release note, or fix commit showing that the resolved version is defective and that a later version remediates this specific behavior. If such evidence exists, upgrade the project-declared direct dependency; if Okio is transitive, upgrade its resolved parent rather than forcing an Okio version. Any supported replacement must preserve digest-output compatibility unless the consumer inventory satisfies the supplied in-process recomputation policy.

- The examined cached implementation of okio.ByteString.digest$okio(java.lang.String) obtains a java.security.MessageDigest using its algorithm parameter, updates it with ByteString data, completes it with digest(), and returns a ByteString constructed from the resulting bytes.
- The supplied primary CrySL rule governs java.security.MessageDigest and requires its bound factory algorithm argument to be one of SHA-256, SHA-384, or SHA-512.
- The repository metadata supplies a cached transitive path from androidx.datastore:datastore-preferences:1.1.7 to com.squareup.okio:okio:3.4.0.
- The supplied evidence does not establish that the analyzed APK packages the examined cached Okio implementation or version.
- The supplied evidence does not establish whether returned digest values participate in persisted, transmitted, cross-release, or external interoperability contracts.
- The supplied evidence does not establish an official Okio fixed version or supported replacement for this finding.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-005, CLM-006, CLM-007

**Strategy:** Do not upgrade or constrain Okio from this finding. First establish the resolved and packaged Okio coordinate/version and obtain an authoritative Okio advisory, release note, or fix commit showing that the resolved version is defective and that a later version remediates this specific behavior. If such evidence exists, upgrade the project-declared direct dependency; if Okio is transitive, upgrade its resolved parent rather than forcing an Okio version. Any supported replacement must preserve digest-output compatibility unless the consumer inventory satisfies the supplied in-process recomputation policy.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` is acquired by algorithm name and used through `update`/`digest`; `digest(byte[])` performs a final update and completion.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html) — MD5 has a 128-bit output; SHA-256, SHA-384, and SHA-512 have 256-, 384-, and 512-bit outputs, respectively.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — SHA-2 variants, including SHA-256, SHA-384, and SHA-512, are acceptable for hash-function applications; SHA-256 is encouraged at a minimum where interoperability is needed.
- [official](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-131Ar2.pdf) — NIST discusses transition planning and cryptographic agility at policy level, rather than defining a Java API migration procedure.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule declares `SPEC java.security.MessageDigest`, `getInstance(algorithm)` / `getInstance(algorithm, _)`, and `algorithm in {"SHA-256", "SHA-384", "SHA-512"};`.
