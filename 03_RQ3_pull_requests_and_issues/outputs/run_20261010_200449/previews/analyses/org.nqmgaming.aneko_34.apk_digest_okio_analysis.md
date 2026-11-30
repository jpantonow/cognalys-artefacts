<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `digest$okio`

**Project:** `org.nqmgaming.aneko_34.apk`  
**Class:** `okio.ByteString`  
**Specification:** `MessageDigestSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `UNCONFIRMED_FINDING`

## Interpretation

No root cause was confirmed. This may be a false positive, but it can also mean that required runtime or source evidence is missing.

## Evidence status

- **Cause:** `unknown`
- **Detector violation:** `unknown`
- **Runtime security impact:** `unknown`
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

No source-level cause is confirmed in the reviewed application. The cached candidate implementation invokes the governed MessageDigest factory, but its algorithm parameter is dynamic; neither its resolution by this application nor an application path supplying MD5 is established [CLM-001, CLM-004, CLM-005].

## Confirmed facts

- The supplied cached artifact bytecode for com.squareup.okio:okio-jvm:3.6.0 contains okio.ByteString.digest$okio(String), which calls java.security.MessageDigest.getInstance(String), update(byte[], int, int), and digest().
- Within the cached method, the MessageDigest factory call precedes update(byte[], int, int), which precedes digest() on the stored factory result.
- The published CrySL MessageDigest specification governs java.security.MessageDigest and constrains the getInstance algorithm parameter to SHA-256, SHA-384, or SHA-512.
- No caller of the named method was found in the examined checkout scope.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the reviewed application resolves any Okio artifact containing this cached implementation, and if so its exact version and dependency path.
- Which values application execution supplies to digest$okio(String)'s algorithm parameter.
- Whether the exact detector-bundled CrySL rule revision is the supplied published source; the detector message's accepted spellings differ from the cited source's displayed allow-list.
- Whether this.size() is always positive and always bounded by the length of this.data for the cached update call.
- Whether returned digest values are persisted, transmitted, externally compared, used as identifiers, or otherwise subject to cross-release or interoperability contracts.
- Which Java/Android runtime, provider configuration, and algorithm restrictions apply at deployment.

## Predicate assessment

### `The reviewed application resolves an artifact containing the reported okio.ByteString.digest$okio(String) implementation at an exact declared version.` — unknown (the evidence does not decide)

Evidence IDs: DEP-001, BYTE-001. The supplied repository dependency graph is unavailable. A cached Okio bytecode artifact exists, but its requested version and alignment with the application's resolved dependency are explicitly unconfirmed.

### `The cached okio.ByteString.digest$okio(String) method invokes java.security.MessageDigest.getInstance(String).` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. The cached artifact disassembly shows an invocation of java/security/MessageDigest.getInstance:(Ljava/lang/String;)Ljava/security/MessageDigest; in this method.

### `The algorithm argument passed by the cached method to MessageDigest.getInstance(String) belongs to the published CrySL allow-list of SHA-256, SHA-384, or SHA-512.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-007, SUP-001. The disassembly loads the method's String parameter immediately before the factory invocation. No supplied application caller or value-flow evidence establishes the values supplied to that parameter. The published CrySL source defines the stated allow-list, but the exact detector-bundled rule revision is not established.

### `The cached method invokes MessageDigest.update(byte[], int, int) on the MessageDigest instance obtained by its factory call.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. The bytecode stores the factory result in local variable 3, then loads that same variable as the receiver of MessageDigest.update([BII).

### `The offset passed to the cached update(byte[], int, int) invocation is non-negative.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. The cached bytecode pushes iconst_0 as the update offset.

### `The length passed to the cached update(byte[], int, int) invocation is greater than zero.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001. The length is the result of this.size(). The supplied bytecode does not establish that this value is positive for every invocation.

### `The byte-array input length passed to the cached update(byte[], int, int) invocation is at least offset plus length.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001. The bytecode obtains the byte array from the data field and the length from size(), but the supplied evidence does not establish their required relationship.

### `The cached method invokes MessageDigest.digest() after its MessageDigest.update(byte[], int, int) invocation on the same MessageDigest instance.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. After the update invocation, the bytecode reloads local variable 3 and invokes MessageDigest.digest:()[B. This establishes the factory, update, then digest call order within the cached method.

### `The reviewed application's reported method has a complete MessageDigest event sequence conforming to the applicable detector rule.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, BYTE-001, DEP-001. The cached artifact shows a factory, update, and digest sequence, but application resolution to that artifact and the required algorithm predicate are not established. The supplied target source is empty.

### `The returned digest value is used only as an internal, in-process recomputed discriminator and has no persistence, network, protocol, identity, or security sink.` — unknown (the evidence does not decide)

Evidence IDs: SUP-001, DEP-001. No application caller or returned-value consumer inventory was supplied. The checkout search records no callers in its examined scope, which does not establish the complete consumer set or the behavior of consumers outside that scope.

### `A governed replacement algorithm is supported by the reviewed application's deployed runtime and configured provider set.` — unknown (the evidence does not decide)

Evidence IDs: WEB-001, WEB-003, WEB-005. The supplied external documentation describes Java and Oracle-provider behavior, but no evidence identifies the deployed Android/JVM runtime or configured provider set for this application.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not edit, force, or constrain an Okio version from this finding. First establish the resolved Okio coordinate, version, and dependency path; then a dependency change would require authoritative Okio release, advisory, or fix-commit evidence that identifies an affected version and a later non-affected version. If Okio is transitive, any future proposal must update its resolved parent rather than independently pinning Okio.

- The supplied cached artifact bytecode for com.squareup.okio:okio-jvm:3.6.0 contains okio.ByteString.digest$okio(String), which calls java.security.MessageDigest.getInstance(String), update(byte[], int, int), and digest().
- The published CrySL MessageDigest specification governs java.security.MessageDigest and constrains the getInstance algorithm parameter to SHA-256, SHA-384, or SHA-512.
- The supplied evidence does not establish the algorithm value supplied to the cached method's String parameter during reviewed-application execution.
- The supplied repository evidence does not establish that the reviewed application resolves the cached Okio artifact or any exact Okio version containing the reported implementation.
- The supplied evidence does not classify the returned digest value's application consumers or establish compatibility with persisted, transmitted, or externally compared values.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-003, CLM-004, CLM-005, CLM-007

**Strategy:** Do not edit, force, or constrain an Okio version from this finding. First establish the resolved Okio coordinate, version, and dependency path; then a dependency change would require authoritative Okio release, advisory, or fix-commit evidence that identifies an affected version and a later non-affected version. If Okio is transitive, any future proposal must update its resolved parent rather than independently pinning Okio.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` is used by obtaining an implementation through `getInstance`, processing input with `update` or `digest(byte[])`, and completing with `digest`; unsupported requested algorithms cause `NoSuchAlgorithmException`.
- [official](https://docs.oracle.com/en/java/javase/22/security/java-cryptography-architecture-jca-reference-guide.html) — Message digests produce fixed-length values from arbitrary input; algorithm selection should be based on a current reference and evaluated for the intended task.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html) — `MD5`, `SHA-256`, `SHA-384`, and `SHA-512` are standard message-digest names; standard names are preferable to provider aliases.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Java SE 8 required MD5, SHA-1, and SHA-256 support for `MessageDigest`.
- [official](https://docs.oracle.com/en/java/javase/11/security/oracle-providers.html) — The Oracle JDK 11 SUN provider lists SHA-256, SHA-384, and SHA-512 `MessageDigest` implementations.
- [official](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-131Ar2.pdf) — SHA-2 family hash functions, including SHA-256, SHA-384, and SHA-512, are acceptable for all hash-function applications.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule declares `SPEC java.security.MessageDigest`, matches `getInstance(algorithm)` and `getInstance(algorithm, _)` as `Get`, and constrains `algorithm` to `SHA-256`, `SHA-384`, or `SHA-512`.
- [primary](https://www.rfc-editor.org/info/rfc1321/) — MD5 produces a 128-bit message digest.
