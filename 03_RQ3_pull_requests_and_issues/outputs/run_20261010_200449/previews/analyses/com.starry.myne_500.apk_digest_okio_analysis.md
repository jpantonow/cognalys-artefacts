<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `digest$okio`

**Project:** `com.starry.myne_500.apk`  
**Class:** `okio.ByteString`  
**Specification:** `MessageDigestSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_FINDING_NO_SAFE_FIX`

## Interpretation

The detector violation was confirmed, but the available evidence does not support a safe automatic code change. This is not classified as a false positive.

## Evidence status

- **Cause:** `inferred`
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

The detector reports the constraint predicate as an MD5 binding, and MD5 is outside the verified MessageDigest rule allow-list (C1). The corresponding call and binding are not corroborated in the application's actual packaged Okio implementation because only an unverified cached candidate was examined (C3, C4, C7).

## Confirmed facts

- The supplied CrySL rule governs java.security.MessageDigest and constrains its algorithm binding to SHA-256, SHA-384, or SHA-512.
- The cached com.squareup.okio:okio-jvm:3.6.0 ByteString.digest$okio(String) bytecode invokes java.security.MessageDigest.getInstance(String), then update(byte[], int, int), then digest().
- The cached implementation passes its String method parameter to MessageDigest.getInstance rather than containing a statically visible MD5 literal in digest$okio.
- The cached okio-jvm version 3.6.0 is not confirmed as the requested, resolved, analyzed, or packaged version for this application.
- The repository declares several dependencies whose cached metadata can carry Okio, but the supplied dependency graph is unavailable and does not establish which artifact and exact version provide the reported class in the application.
- No callers of the reported method name were found in the examined repository scope.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which artifact and exact resolved version provide okio.ByteString in the analyzed application?
- Whether cached com.squareup.okio:okio-jvm:3.6.0 is the implementation reported by the detector or packaged in the application.
- Which values callers supply as the digest$okio algorithm parameter, including whether MD5 can be supplied.
- Whether the cached update range is always valid and has a positive length under the CrySL predicates.
- How the digest value is consumed, including any persisted, transmitted, protocol, identity, or security-sensitive contracts.
- Which exact CrySL rule revision and algorithm spelling normalization were used by the detector.

## Predicate assessment

### `The actual packaged implementation of okio.ByteString.digest$okio invokes java.security.MessageDigest.getInstance on the reported execution path.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, DEP-001. A cached okio-jvm 3.6.0 class contains such an invocation, but the cached artifact is explicitly not confirmed as the version packaged or analyzed for this application.

### `The algorithm argument supplied to the MessageDigest.getInstance invocation is one of SHA-256, SHA-384, or SHA-512.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-006. In the cached method, the factory argument is the method's String parameter. No supplied caller or value-flow evidence determines values supplied to that parameter, and the raw detector diagnostic is not decision evidence.

### `Within the cached okio-jvm 3.6.0 implementation, the MessageDigest factory invocation occurs before the update(byte[], int, int) invocation and digest() invocation on the local MessageDigest receiver.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. The disassembly stores the result of java.security.MessageDigest.getInstance in a local, invokes update([BII) on that local, and then invokes digest() on the same local in that order.

### `The cached update(byte[], int, int) invocation satisfies the CrySL input-range and positive-length predicates.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-006. The cached method passes the ByteString data field, offset 0, and the result of size(). The supplied evidence does not establish that size() equals the array length or that it is positive for all executions.

### `The digest value returned by the actual packaged target is used only for an internal, in-process recomputed comparison and has no persistence, network, protocol, identity, or security sink.` — unknown (the evidence does not decide)

Evidence IDs: SUP-001, DEP-001. The supplied repository has no resolved callers for this external method, and no digest-result consumer inventory or packaged-artifact inventory was supplied.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not alter or force a version for the reported Okio class. First resolve the artifact that actually packages `okio.ByteString` and its effective version, then obtain an authoritative Okio advisory, release note, or fix commit identifying an affected and fixed release. Only if that evidence supports a remediation may the declared direct dependency be updated; if Okio is transitive, the parent dependency—not an independently forced Okio version—must be the upgrade target. Any MD5-to-SHA-256 behavior change additionally requires evidence that the returned bytes are solely recomputed and compared in-process, because SHA-256 changes both digest contents and output length.

- The supplied CrySL rule governs java.security.MessageDigest and constrains its algorithm binding to SHA-256, SHA-384, or SHA-512.
- The cached okio-jvm version 3.6.0 is not confirmed as the requested, resolved, analyzed, or packaged version for this application.
- The repository declares several dependencies whose cached metadata can carry Okio, but the supplied dependency graph is unavailable and does not establish which artifact and exact version provide the reported class in the application.
- No callers of the reported method name were found in the examined repository scope.
- The supplied evidence does not establish that MD5 is supplied to the factory invocation in the actual packaged target.

## Forward compatibility

**Status:** `unknown`

Claim IDs: C1, C4, C5, C6, C7

**Strategy:** Do not alter or force a version for the reported Okio class. First resolve the artifact that actually packages `okio.ByteString` and its effective version, then obtain an authoritative Okio advisory, release note, or fix commit identifying an affected and fixed release. Only if that evidence supports a remediation may the declared direct dependency be updated; if Okio is transitive, the parent dependency—not an independently forced Okio version—must be the upgrade target. Any MD5-to-SHA-256 behavior change additionally requires evidence that the returned bytes are solely recomputed and compared in-process, because SHA-256 changes both digest contents and output length.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; instances are acquired through `getInstance`; `update`/`digest` define the documented processing lifecycle.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — Application developers should use the MessageDigest API and select algorithms using current cryptographic guidance.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5 is a 128-bit MessageDigest algorithm; SHA-256, SHA-384, and SHA-512 have 256-, 384-, and 512-bit outputs; Java SE 25's required MessageDigest row includes SHA-1, SHA-256, and SHA-384.
- [official](https://docs.oracle.com/javase/6/docs/technotes/guides/security/StandardNames.html) — SHA-256, SHA-384, and SHA-512 were documented MessageDigest standard names in Java SE 6.
- [official](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-131Ar2.pdf) — SHA-2, including SHA-256, SHA-384, and SHA-512, is acceptable for hash-function applications under the cited guidance.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule governs `java.security.MessageDigest`, models specified getInstance/update/digest forms, and restricts `algorithm` to `SHA-256`, `SHA-384`, or `SHA-512`.
