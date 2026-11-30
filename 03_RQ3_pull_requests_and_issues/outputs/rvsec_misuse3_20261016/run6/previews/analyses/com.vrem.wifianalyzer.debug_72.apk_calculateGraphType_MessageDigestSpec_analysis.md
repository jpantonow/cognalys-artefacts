<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `calculateGraphType`

**Project:** `com.vrem.wifianalyzer.debug_72.apk`  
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

the observed call sequence is not one MessageDigestSpec accepts, after a creation the specification refused

## Confirmed cause

The reported order predicate is violated because the source's MD5 factory invocation fails the rule's required algorithm predicate and therefore is not a qualifying Get event; the following update(byte[]) and digest() calls have no modeled qualifying Get predecessor. The source also independently violates the algorithm-membership constraint by selecting MD5.

## Confirmed facts

- GraphWrapper.calculateGraphType() imports java.security.MessageDigest and invokes MessageDigest.getInstance with the literal algorithm value "MD5".
- The reviewed source structurally presents the specification's update-then-digest branch: acquisition, update(byte[]), then digest().
- MD5 does not satisfy the verified MessageDigestSpec algorithm constraint, which accepts only SHA-256, SHA-384, and SHA-512.
- The reviewed digest output is used to derive an Int that selects graph sizing behavior through comparisons with internal fixed TYPE constants.
- The supplied evidence classifies this digest use as a runtime discriminator rather than establishing a security use.
- The verified MessageDigestSpec governs java.security.MessageDigest and permits an update-plus-digest branch after acquisition, while separately imposing an algorithm allow-list constraint.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether MD5 is supported by the actual Android runtime and configured security provider when this code executes.
- Whether calculateGraphType() executes on a feasible production path, despite source-level callers and a test declaration invoking it.
- Whether the returned graph-type value has consumers outside the supplied static-flow scope, including persistence, transmission, or external interoperability.
- Whether any external behavior requires the current digest-derived integer to match the fixed TYPE constants.
- Why the reporting detector emitted an order diagnostic, because the supplied verified protocol and reviewed source establish an update before digest but do not provide the detector engine's receiver/event trace or exact bundled CrySL revision.
- Whether this runtime discriminator has a security-sensitive role outside the supplied source and static consumer evidence.

## Predicate assessment

### `The MessageDigest factory algorithm belongs to the MessageDigestSpec allow-list {SHA-256, SHA-384, SHA-512}.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The reviewed factory invocation uses the literal "MD5", which is outside the verified specification's stated allow-list.

### `The reviewed MessageDigest calls follow a modeled acquisition, update, and completion order.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. Within the with(MessageDigest.getInstance("MD5")) scope, the source invokes update(byte[]) before digest(). The verified protocol permits Get followed by one or more Update events and digest().

### `The reviewed MessageDigest usage satisfies all applicable MessageDigestSpec requirements.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. Although the source presents the permitted update-then-digest call order, its literal MD5 algorithm fails the specification's algorithm-membership constraint.

### `The digest result is used as a security mechanism such as authentication, integrity verification, password storage, signature processing, or key derivation.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, FLOW-001, CALL-001, CALL-002. The supplied source shows the digest is converted with contentHashCode() and used to select a graph-related size value. It does not establish whether other unsupplied consumers or an external contract give this value a security role.

### `The deployed Android runtime and configured provider support the MD5 MessageDigest request on each relevant execution path.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-001. The source requests MD5 without selecting a provider, but the supplied evidence does not identify the deployed provider configuration or establish production execution outcomes.

### `Changing the derived graph-type value preserves the fixed comparisons used by GraphWrapper.size().` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-004, FLOW-001. The source compares the calculated value against fixed TYPE1, TYPE2, and TYPE3 constants before choosing SIZE_MAX or SIZE_MIN. No evidence establishes that a changed derivation would continue to produce the expected fixed values.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The MessageDigest factory algorithm belongs to the MessageDigestSpec allow-list {SHA-256, SHA-384, SHA-512}.**
  The reviewed factory invocation uses the literal "MD5", which is outside the verified specification's stated allow-list.

- **The reviewed MessageDigest usage satisfies all applicable MessageDigestSpec requirements.**
  Although the source presents the permitted update-then-digest call order, its literal MD5 algorithm fails the specification's algorithm-membership constraint.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Replace the MD5 factory algorithm with SHA-256 in GraphWrapper.calculateGraphType and the confirmed parallel discriminator, then recompute the shared TYPE discriminator constants from the SHA-256-derived values so each supported package identifier retains its existing SIZE_MAX/SIZE_MIN classification. Retain the update(byte[])-then-digest() lifecycle and add regression coverage for the preserved classifications.

- GraphWrapper.calculateGraphType() imports java.security.MessageDigest and invokes MessageDigest.getInstance with the literal algorithm value "MD5".
- The reviewed source structurally presents the specification's update-then-digest branch: acquisition, update(byte[]), then digest().
- MD5 does not satisfy the verified MessageDigestSpec algorithm constraint, which accepts only SHA-256, SHA-384, and SHA-512.
- The reviewed digest output is used to derive an Int that selects graph sizing behavior through comparisons with internal fixed TYPE constants.
- The supplied evidence classifies this digest use as a runtime discriminator rather than establishing a security use.
- The verified MessageDigestSpec governs java.security.MessageDigest and permits an update-plus-digest branch after acquisition, while separately imposing an algorithm allow-list constraint.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: MD-001, MD-002, MD-003, MD-004, MD-005, MD-006

**Strategy:** Replace the MD5 factory algorithm with SHA-256 in GraphWrapper.calculateGraphType and the confirmed parallel discriminator, then recompute the shared TYPE discriminator constants from the SHA-256-derived values so each supported package identifier retains its existing SIZE_MAX/SIZE_MIN classification. Retain the update(byte[])-then-digest() lifecycle and add regression coverage for the preserved classifications.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` is the JCA message-digest engine and documents factory/update/digest semantics, including completion/reset and final-input digest behavior.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — The JCA guide documents digest creation, input updates, and finalization, including use of `digest(byte[])` for final input.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — The standard-names specification distinguishes standard names and implementation requirements, lists digest output sizes, and states that requirements are not a measure of algorithm strength or application security.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Java SE 8 listed MD5, SHA-1, and SHA-256 as required MessageDigest algorithms.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is scoped as `SPEC java.security.MessageDigest` and declares the quoted `EVENTS`, `ORDER`, and `CONSTRAINTS` clauses.
