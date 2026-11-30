<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `digest$okio`

**Project:** `ua.com.radiokot.photoprism_67.apk`  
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

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

The reported MessageDigest constraint is violated in the reported finding: the detector-associated factory algorithm is MD5, while the verified MessageDigestSpec admits only SHA-256, SHA-384, or SHA-512. Cached Okio bytecode confirms that digest$okio passes its String parameter to java.security.MessageDigest.getInstance (CLM-001; CLM-002).

## Confirmed facts

- Cached com.squareup.okio:okio-jvm:3.6.0 bytecode for okio.ByteString.digest$okio(String) acquires a java.security.MessageDigest from its String parameter, updates it from the ByteString data, completes the digest, and returns a new ByteString containing the resulting bytes.
- The supplied CrySL source declares java.security.MessageDigest as its governed receiver type and admits SHA-256, SHA-384, and SHA-512 as factory algorithm values.
- The supplied repository evidence does not establish the exact Okio artifact and version selected for the application's runtime classpath.
- MD5, SHA-256, SHA-384, and SHA-512 have different documented digest lengths, so a value produced with MD5 cannot have the same byte-array length as a value produced with one of those SHA-2 algorithms.
- The supplied repository caller inventory found no source files calling a method of the reported name.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which com.squareup.okio artifact and version are selected and packaged for the application's affected runtime variant?
- Which values can reach the algorithm parameter of ByteString.digest$okio(String) in the packaged application?
- Whether the cached implementation is the implementation associated with the reported result.
- Whether ByteString.size() is positive and within the MessageDigestSpec modeled input-range predicates for relevant executions.
- Whether returned digest values participate in persisted, transmitted, protocol, externally compared, or cross-release contracts.
- Which deployed provider supports each candidate governed algorithm.

## Predicate assessment

### `The examined implementation invokes java.security.MessageDigest.getInstance(String) before invoking MessageDigest.update(byte[], int, int) and MessageDigest.digest() on the obtained receiver.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. The cached okio-jvm 3.6.0 ByteString.digest$okio(String) bytecode invokes MessageDigest.getInstance with its String parameter, stores the result, invokes update on that result, and then invokes digest on the same stored receiver.

### `The algorithm supplied to the modeled MessageDigest.getInstance call belongs to the MessageDigestSpec allow-list.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-005. The cached method passes its String parameter directly to MessageDigest.getInstance, but the supplied evidence does not establish the values passed to that parameter in the artifact actually selected and packaged by this application.

### `The receiver-specific MessageDigest execution satisfies the MessageDigestSpec sequence and all associated argument predicates.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-005. Although the cached bytecode establishes factory-call, update, and digest invocation order, conformity also requires an allowed factory algorithm and valid modeled update range predicates. The algorithm value and runtime ByteString size are not established.

### `The update(byte[], int, int) invocation satisfies the MessageDigestSpec input-range and positive-length predicates.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-005. The cached bytecode uses offset 0 and obtains the length from ByteString.size(), but the supplied evidence does not establish the relationship between that result and the backing array length or establish that the length is positive for executions of this method.

### `The application runtime resolves and packages the examined okio.ByteString implementation from com.squareup.okio:okio-jvm version 3.6.0.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, DEP-001. The bytecode is from a local Gradle cache and explicitly states that its version is not confirmed for the application. Dependency resolution did not produce a dependency tree, and the packaged application artifact was not supplied.

### `The digest value produced by the affected implementation has no persisted, transmitted, protocol, external-comparison, or cross-release compatibility consumer.` — unknown (the evidence does not decide)

Evidence IDs: SUP-001, BYTE-001. The supplied repository inventory reports no repository call sites for the method, but it does not establish consumers in selected dependency bytecode, packaged artifacts, reflective paths, or external systems. No compatibility contract for the derived value was supplied.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Classify this as a finding in candidate third-party Okio bytecode, not as an application dependency upgrade. Do not force or constrain an Okio version. Reassess only if resolved application dependency evidence identifies the packaged Okio artifact/version and an authoritative Okio advisory, changelog, or fix commit establishes that a later version remedies this specific MD5 use.

- Cached com.squareup.okio:okio-jvm:3.6.0 bytecode for okio.ByteString.digest$okio(String) acquires a java.security.MessageDigest from its String parameter, updates it from the ByteString data, completes the digest, and returns a new ByteString containing the resulting bytes.
- The supplied CrySL source declares java.security.MessageDigest as its governed receiver type and admits SHA-256, SHA-384, and SHA-512 as factory algorithm values.
- The supplied repository evidence does not establish the exact Okio artifact and version selected for the application's runtime classpath.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-003

**Strategy:** Classify this as a finding in candidate third-party Okio bytecode, not as an application dependency upgrade. Do not force or constrain an Okio version. Reassess only if resolved application dependency evidence identifies the packaged Okio artifact/version and an authoritative Okio advisory, changelog, or fix commit establishes that a later version remedies this specific MD5 use.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — Documents `MessageDigest` lifecycle and factory semantics; confirms mandatory SHA-256 and SHA-384 support, while other algorithms require available provider support.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html) — Lists MD5, SHA-256, SHA-384, and SHA-512 as message-digest algorithm names and gives their output lengths.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — Warns that inappropriate algorithm selection can create security problems and directs developers to current information about algorithm status and suitability.
- [official](https://docs.oracle.com/en/java/javase/26/security/oracle-providers.html) — Documents SUN-provider message-digest support including SHA-512 and cautions against unnecessarily specifying a provider in general-purpose applications.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — Declares `SPEC java.security.MessageDigest`, the listed `getInstance`/`update`/`digest` events, `Get, (DWOU | (Update+, Digest))+`, and the three hyphenated SHA-2 algorithm constraint.
