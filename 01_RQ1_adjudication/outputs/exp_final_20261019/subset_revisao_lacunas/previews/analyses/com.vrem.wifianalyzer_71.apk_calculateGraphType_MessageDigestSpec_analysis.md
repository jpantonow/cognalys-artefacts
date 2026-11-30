<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `calculateGraphType`

**Project:** `com.vrem.wifianalyzer_71.apk`  
**Class:** `com.vrem.wifianalyzer.wifi.graphutils.GraphWrapper`  
**Specification:** `MessageDigestSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_FINDING_NO_SAFE_FIX`

## Interpretation

The detector violation was confirmed, but the available evidence does not support a safe automatic code change. This is not classified as a false positive.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `non_security`
- **Scope:** `incomplete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

GraphWrapper.calculateGraphType calls java.security.MessageDigest.getInstance with the literal "MD5", which is outside the MessageDigestSpec factory-algorithm allow-list of SHA-256, SHA-384, and SHA-512. The update/digest call order is separately conforming; the confirmed cause is the reported constraint violation.

## Confirmed facts

- GraphWrapper.calculateGraphType explicitly acquires java.security.MessageDigest with the literal algorithm value "MD5".
- MD5 reached the governed call at GraphWrapper.kt:167 in the reported runtime measurements.
- The method digests the current main activity package name bytes and returns the digest ByteArray's contentHashCode(), falling back to TYPE1 if the runCatching block fails.
- The immediate consumers identified for calculateGraphType use its result in an in-process graph-size selection based on fixed TYPE constants.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether TYPE1, TYPE2, and TYPE3 encode expected MD5-derived values for particular package names or derive from another source.
- Whether any unexamined consumer, persisted representation, prior-release value, or external component depends on the returned discriminator value.
- Whether the graph-size classification has required outcomes beyond the existing test assertion that calculateGraphType() returns a positive value.
- Whether the digest has a security purpose outside the supplied source and bounded consumer analysis.

## Predicate assessment

### `The MessageDigest factory algorithm is one of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The reviewed method passes the literal "MD5" to MessageDigest.getInstance, while the verified MessageDigestSpec allow-list contains only SHA-256, SHA-384, and SHA-512. Runtime measurement also recorded MD5 reaching the governed call in 47 runs.

### `A java.security.MessageDigest instance is acquired before digest computation in calculateGraphType.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The method imports java.security.MessageDigest and obtains an instance with MessageDigest.getInstance("MD5") before entering the with block that contains update and digest operations.

### `A modeled update operation occurs after MessageDigest acquisition and before a zero-argument digest operation.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. Inside the with(MessageDigest.getInstance(...)) block, the source calls update(packageName.toByteArray()), then calls digest(). This matches the source-level Get → Update → DigestAfterUpdate order required by the specification for the applicable overloads.

### `The MessageDigest update input uses a permitted byte-array update form.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The update argument is MainContext.INSTANCE.mainActivity.packageName.toByteArray(), which is a ByteArray expression. The offset/length constraints do not apply to this one-argument update form.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** For review, migrate the governed factory from MD5 to SHA-256 only together with any source-controlled discriminator expectations required to preserve GraphWrapper.size classifications. Preserve calculateGraphType's signature, Int return type, fallback behavior, and the existing reduction of the complete digest to contentHashCode(); do not introduce persistence or transmission. The reviewer must establish whether TYPE1, TYPE2, and TYPE3 are values derived from this same live package-name computation. If they are, regenerate or update the in-repository expectations and add classification tests; if they encode a prior-release or external value, do not publish a client-only migration.

- GraphWrapper.calculateGraphType explicitly acquires java.security.MessageDigest with the literal algorithm value "MD5".
- MD5 reached the governed call at GraphWrapper.kt:167 in the reported runtime measurements.
- The method digests the current main activity package name bytes and returns the digest ByteArray's contentHashCode(), falling back to TYPE1 if the runCatching block fails.
- The immediate consumers identified for calculateGraphType use its result in an in-process graph-size selection based on fixed TYPE constants.
- The supplied source does not establish that the TYPE constants were produced from the current MD5 computation, from another algorithm, from an earlier release, or from an external producer.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005

**Strategy:** For review, migrate the governed factory from MD5 to SHA-256 only together with any source-controlled discriminator expectations required to preserve GraphWrapper.size classifications. Preserve calculateGraphType's signature, Int return type, fallback behavior, and the existing reduction of the complete digest to contentHashCode(); do not introduce persistence or transmission. The reviewer must establish whether TYPE1, TYPE2, and TYPE3 are values derived from this same live package-name computation. If they are, regenerate or update the in-repository expectations and add classification tests; if they encode a prior-release or external value, do not publish a client-only migration.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; callers obtain an instance, update it or use `digest(byte[])`, and complete it with `digest`. Provider availability affects `getInstance`; SHA-256 and SHA-384 are required platform algorithms while SHA-512 is not stated as universally required.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5, SHA-256, SHA-384, and SHA-512 have documented output sizes of 128, 256, 384, and 512 bits, respectively.
- [official](https://docs.oracle.com/en/java/javase/25/security/security-developer-guide.pdf) — Use standard algorithm names because provider aliases may differ; algorithm choice should be based on current guidance and task appropriateness.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Oracle JDK 25 documents MD5, SHA-256, SHA-384, and SHA-512 among SUN-provider `MessageDigest` algorithms.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is scoped as `SPEC java.security.MessageDigest`; it models specified `getInstance`, `update`, and `digest` patterns and constrains `algorithm` to `SHA-256`, `SHA-384`, or `SHA-512`.
- [official](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-131Ar2.pdf) — NIST SP 800-131A Rev. 2 identifies SHA-2-family hash functions, including SHA-256, SHA-384, and SHA-512, as acceptable for hash-function applications within its stated guidance.
- [official](https://www.rfc-editor.org/rfc/rfc1321.html) — RFC 1321 specifies MD5 as a 128-bit message-digest algorithm.
- [official](https://csrc.nist.gov/files/pubs/fips/180-4/final/docs/fips180-4.pdf) — FIPS PUB 180-4 specifies SHA-256, SHA-384, and SHA-512 and their digest lengths.
- [official](https://docs.oracle.com/en/java/javase/20/docs/specs/security/standard-names.html) — Oracle lists MD5, SHA-256, SHA-384, and SHA-512 as standard MessageDigest algorithm names.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — Oracle documents that providers may use equivalent algorithm-name aliases, including SHA256 and SHA-256.
