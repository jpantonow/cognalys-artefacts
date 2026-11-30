<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `calculateGraphType`

**Project:** `com.vrem.wifianalyzer_71.apk`  
**Class:** `com.vrem.wifianalyzer.wifi.graphutils.GraphWrapper`  
**Specification:** `MessageDigestSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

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

GraphWrapper.calculateGraphType passes the literal "MD5" to the resolved java.security.MessageDigest.getInstance(String) factory. MD5 is outside MessageDigestSpec's required SHA-256/SHA-384/SHA-512 allow-list [C-001, C-002].

## Confirmed facts

- GraphWrapper.calculateGraphType imports java.security.MessageDigest and obtains an instance using the literal algorithm argument "MD5".
- MD5 does not satisfy the verified MessageDigestSpec algorithm predicate, which permits SHA-256, SHA-384, and SHA-512.
- The target method hashes the current main activity package name, reduces the resulting byte array with contentHashCode(), and returns that Int, falling back to TYPE1 if the runCatching block fails.
- Resolved production call sites use the graph-type Int only by passing it to GraphWrapper.size and assigning the resulting size to configuration.size during channel-graph and time-graph wrapper construction.
- The existing GraphWrapper test invokes calculateGraphType and asserts only that its result is positive; it does not assert behavior for modified versus unmodified discriminator inputs.

## Unsupported hypotheses

- The shown source structure supports classification as a runtime discriminator for graph sizing rather than establishing a security use.

## Missing evidence

- Whether the digest-derived Int or configuration.size is persisted, transmitted, exported, or consumed by code outside the supplied scope.
- Whether any earlier release, another application, backend, protocol, or packaged component depends on the current MD5-derived graph-type values.
- Whether calculateGraphType executes on a feasible deployed path and whether MD5 is available from the configured Android security provider at runtime.
- Whether the graph-sizing discriminator has a security-sensitive role not visible in the supplied target and resolved callers.
- Whether a governed replacement algorithm is available in all deployment environments.

## Predicate assessment

### `The factory call in calculateGraphType resolves to java.security.MessageDigest.getInstance(String).` — confirmed (the requirement holds)

Evidence IDs: SRC-001. GraphWrapper imports java.security.MessageDigest and calls MessageDigest.getInstance with one String argument; no conflicting declaration appears in the supplied target source.

### `The algorithm supplied to the MessageDigest factory is one of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source passes the literal "MD5". The verified specification admits only the three listed SHA-2 literals, so this required algorithm-membership predicate does not hold.

### `The successful local computation path invokes a modeled update operation after acquiring the MessageDigest instance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. Inside the with block whose receiver is the MessageDigest returned by getInstance, the source invokes update with the package-name byte array after the factory call.

### `The successful local computation path invokes a modeled digest completion operation after the update operation on the same scoped MessageDigest receiver.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The no-argument digest call follows update in the same with(MessageDigest.getInstance(...)) block. This is the update-then-digest branch modeled by the specification.

### `The digest-derived graph-type value is consumed only through internal, non-persisted, non-transmitted, non-security consumers.` — unknown (the evidence does not decide)

Evidence IDs: . The supplied target and resolved callers show an internal graph-sizing flow, but the supplied scope is incomplete for the complete derived-value consumer inventory and explicitly leaves any external contract unresolved.

### `The graph-type comparison values used for sizing are defined within this repository.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SRC-004. GraphWrapper.size compares the returned Int with TYPE1, TYPE2, and TYPE3, and those constants are defined in GraphConstants.kt in the repository.

### `The deployed Android runtime and configured provider support the selected replacement-class algorithm.` — unknown (the evidence does not decide)

Evidence IDs: SRC-002, BUILD-001. The build establishes minSdkVersion 24 but does not establish the deployed provider configuration or algorithm availability for a candidate replacement algorithm.

### `The digest participates in an authentication, integrity, password, signature, key-derivation, or other security-sensitive function.` — unknown (the evidence does not decide)

Evidence IDs: . The supplied source establishes graph-sizing use, but it does not establish the broader security purpose of this digest or all of its consumers.

## Migration assessment

**Usage kind:** `runtime_discriminator`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Replace the MD5 literal with SHA-256, update the repository-defined discriminator comparison values needed to preserve the existing graph-sizing classifications, and add behavior tests. Preserve calculateGraphType's signature, Int return type, fallback behavior, and the number of digest bytes folded into the returned value. Do not introduce persistence or transmission of the derived value.

- GraphWrapper.calculateGraphType imports java.security.MessageDigest and obtains an instance using the literal algorithm argument "MD5".
- MD5 does not satisfy the verified MessageDigestSpec algorithm predicate, which permits SHA-256, SHA-384, and SHA-512.
- The target method hashes the current main activity package name, reduces the resulting byte array with contentHashCode(), and returns that Int, falling back to TYPE1 if the runCatching block fails.
- Resolved production call sites use the graph-type Int only by passing it to GraphWrapper.size and assigning the resulting size to configuration.size during channel-graph and time-graph wrapper construction.
- The shown source structure supports classification as a runtime discriminator for graph sizing rather than establishing a security use.
- The existing GraphWrapper test invokes calculateGraphType and asserts only that its result is positive; it does not assert behavior for modified versus unmodified discriminator inputs.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C-001, C-002, C-003, C-004, C-005, C-007

**Strategy:** Replace the MD5 literal with SHA-256, update the repository-defined discriminator comparison values needed to preserve the existing graph-sizing classifications, and add behavior tests. Preserve calculateGraphType's signature, Int return type, fallback behavior, and the number of digest bytes folded into the returned value. Do not introduce persistence or transmission of the derived value.

## External sources

- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is declared as `SPEC java.security.MessageDigest`; it models specified `getInstance`, `update`, and `digest` forms and requires `algorithm in {"SHA-256", "SHA-384", "SHA-512"}` among other constraints.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` provides message-digest functionality; `digest(byte[])` is equivalent to `update(input)` followed by `digest()`, and completion resets the digest.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5, SHA-256, SHA-384, and SHA-512 are standard `MessageDigest` names, with output sizes of 128, 256, 384, and 512 bits respectively.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Java SE 8 listed MD5, SHA-1, and SHA-256 as required `MessageDigest` implementations.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — NIST states that SHA-2 algorithms may be used for applications employing secure hash algorithms and encourages SHA-256 support at minimum where interoperability is needed.
