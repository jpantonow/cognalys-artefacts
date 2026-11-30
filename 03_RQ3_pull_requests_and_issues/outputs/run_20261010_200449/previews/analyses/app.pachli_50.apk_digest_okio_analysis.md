<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `digest$okio`

**Project:** `app.pachli_50.apk`  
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

The detector-reported java.security.MessageDigest factory acquisition was associated with algorithm MD5, which violates the rule's SHA-256/SHA-384/SHA-512 algorithm constraint. The inspected cached Okio implementation confirms that digest$okio invokes MessageDigest.getInstance, update, and digest, but its algorithm is a parameter and the cache artifact is not tied to the analyzed application artifact. [CLM-001, CLM-002, CLM-003, CLM-005, CLM-006]

## Confirmed facts

- The supplied current CrySL source governs `java.security.MessageDigest` and constrains its `algorithm` variable to `SHA-256`, `SHA-384`, or `SHA-512`.
- The cached `okio-jvm:3.9.1` implementation of `okio.ByteString.digest$okio(String)` calls `java.security.MessageDigest.getInstance(String)`, updates it with the receiver's byte data, completes the digest, and returns a new `ByteString` containing the digest bytes.
- The cached method's algorithm is supplied by its `String` parameter rather than a literal in the supplied method bytecode.
- The repository declares `com.squareup.okio:okio` at version `3.16.4` and includes it through the `libs.okio` dependency alias.
- The supplied cached bytecode does not establish that the algorithm passed to `digest$okio` is MD5 or another value outside the governing allow-list.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which Okio artifact and version are resolved into the analyzed application or packaged APK.
- Which values can reach the `algorithm` parameter of `okio.ByteString.digest$okio(String)` in the relevant artifact.
- Whether the cached method's `data` length and `size()` value satisfy the CrySL update range and positive-length predicates on relevant executions.
- Whether the returned digest-derived `ByteString` is persisted, transmitted, included in a protocol or identity value, or compared with a value from another process or release.
- Whether the detector used the same CrySL revision and algorithm-name normalization as the supplied current CrySL source.

## Predicate assessment

### `The cached `okio.ByteString.digest$okio(String)` invocation resolves its factory call to `java.security.MessageDigest.getInstance(String)`.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. The cached `okio-jvm:3.9.1` bytecode invokes `java/security/MessageDigest.getInstance:(Ljava/lang/String;)Ljava/security/MessageDigest;`.

### `The cached method invokes `MessageDigest.getInstance`, then `MessageDigest.update(byte[], int, int)`, then `MessageDigest.digest()` on the acquired receiver.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. The bytecode stores the result of `getInstance` in a local, invokes `update` on that local, and subsequently invokes `digest()` on the same local.

### `The algorithm argument supplied to the cached method's `MessageDigest.getInstance(String)` call is in the governing rule's stated allow-list of `SHA-256`, `SHA-384`, or `SHA-512`.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-003. The bytecode passes the `digest$okio` method parameter directly to `getInstance`, but the supplied evidence does not establish values passed to that parameter. The detector report cannot establish the value independently.

### `The `update(byte[], 0, size())` invocation in the cached method satisfies the governing rule's input-range and positive-length predicates.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-003. The bytecode establishes an offset of zero and supplies the instance `data` field and `size()` result, but it does not establish that the field length is at least `size()` or that `size()` is positive on all relevant executions.

### `The dependency artifact analyzed by the detector is the same artifact version as the cached `com.squareup.okio:okio-jvm:3.9.1` bytecode supplied for review.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, DEP-001, SUP-002. The repository declares Okio version `3.16.4`, whereas the inspected cache artifact is `okio-jvm:3.9.1`; no resolved dependency graph or packaged-artifact inventory establishes which version supplied the analyzed class.

### `The returned digest-derived `ByteString` has no persisted, transmitted, protocol, identity, or external-comparison consumer.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, SUP-007. The supplied bytecode shows construction and return of a `ByteString`, but no consumer inventory establishes how callers use that returned value. The repository caller record is bounded to calls found in the checkout and does not establish consumers outside that scope.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Classify this as a finding in third-party Okio code rather than propose an application or dependency edit. First resolve the artifact actually analyzed or packaged and obtain its matching source/bytecode and call/value flow. A dependency upgrade is not supported unless an authoritative Okio advisory, changelog, or fix commit identifies the resolved version as defective and a later version as fixed; no such authority is supplied. Do not force or constrain a transitive Okio version, and do not infer an upgrade target from the cached 3.9.1 artifact.

- The supplied current CrySL source governs `java.security.MessageDigest` and constrains its `algorithm` variable to `SHA-256`, `SHA-384`, or `SHA-512`.
- The cached `okio-jvm:3.9.1` implementation of `okio.ByteString.digest$okio(String)` calls `java.security.MessageDigest.getInstance(String)`, updates it with the receiver's byte data, completes the digest, and returns a new `ByteString` containing the digest bytes.
- The cached method's algorithm is supplied by its `String` parameter rather than a literal in the supplied method bytecode.
- The repository declares `com.squareup.okio:okio` at version `3.16.4` and includes it through the `libs.okio` dependency alias.
- The supplied cached bytecode does not establish that the algorithm passed to `digest$okio` is MD5 or another value outside the governing allow-list.
- The analyzed application's resolved or packaged Okio artifact version is not established by the supplied evidence.
- The compatibility significance of the digest output is not established because consumers of the returned `ByteString` are not established in the supplied scope.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005, CLM-006, CLM-007

**Strategy:** Classify this as a finding in third-party Okio code rather than propose an application or dependency edit. First resolve the artifact actually analyzed or packaged and obtain its matching source/bytecode and call/value flow. A dependency upgrade is not supported unless an authoritative Okio advisory, changelog, or fix commit identifies the resolved version as defective and a later version as fixed; no such authority is supplied. Do not force or constrain a transitive Okio version, and do not infer an upgrade target from the cached 3.9.1 artifact.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` provides message-digest functionality; `getInstance` is provider based; update/digest lifecycle semantics apply; `digest(byte[])` is a final update plus completion; and support depends on the documented platform/provider context.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5, SHA-256, SHA-384, and SHA-512 are standard algorithm names, with output lengths of 128, 256, 384, and 512 bits respectively.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is scoped as `SPEC java.security.MessageDigest`; its `getInstance` event shapes bind `algorithm`; and it constrains that variable to SHA-256, SHA-384, or SHA-512.
