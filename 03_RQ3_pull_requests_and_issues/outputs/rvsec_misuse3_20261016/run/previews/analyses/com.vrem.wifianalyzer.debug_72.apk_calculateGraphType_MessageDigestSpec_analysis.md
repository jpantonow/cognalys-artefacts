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
- **Runtime security impact:** `not_established`
- **Scope:** `incomplete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the observed call sequence is not one MessageDigestSpec accepts, after a creation the specification refused

## Confirmed cause

The factory uses the literal MD5, which violates the verified algorithm allow-list. Under the rule, acquisition is a Get event only when that predicate holds; therefore this creation does not begin an accepted MessageDigest sequence and the following update(byte[]) and digest() calls produce the reported order-sequence violation. Separately, the MD5 argument is itself a confirmed constraint violation.

## Confirmed facts

- GraphWrapper.calculateGraphType creates a java.security.MessageDigest using the literal algorithm name MD5, updates it with the main activity package name bytes, completes it with digest(), and returns the digest byte array's contentHashCode(), with TYPE1 as the caught-failure default.
- The verified MessageDigestSpec governs java.security.MessageDigest and permits the update-then-digest branch after acquisition, while requiring the factory algorithm to be SHA-256, SHA-384, or SHA-512.
- The reviewed call order conforms to the verified update-then-digest branch, but the MD5 factory argument does not meet the verified algorithm allow-list.
- The calculation result is used to select a graph configuration size during both channel-graph and time-graph GraphWrapper construction.

## Unsupported hypotheses

- The established local usage is a runtime discriminator based on the application package name, rather than an established security digest use.

## Missing evidence

- Which exact MessageDigestSpec/CrySL revision and detector event interpretation produced the informational order diagnostic.
- Whether MD5 is supported by the security provider on each deployed Android runtime and whether the fallback path executes.
- Whether configuration.size or the package-name-derived discriminator has persistence, interoperability, or other external compatibility requirements.
- Whether the application treats the graph configuration discriminator as security-relevant outside the supplied source scope.

## Predicate assessment

### `The reviewed digest receiver is a java.security.MessageDigest instance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. GraphWrapper imports java.security.MessageDigest and invokes MessageDigest.getInstance within calculateGraphType; update and digest are invoked in the with block on that created receiver.

### `The MessageDigest factory algorithm belongs to the verified MessageDigestSpec allow-list of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The reviewed factory call uses the literal "MD5", while the verified specification permits only SHA-256, SHA-384, and SHA-512.

### `The reviewed MessageDigest calls follow the verified update-then-digest protocol branch after acquisition.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source creates the MessageDigest, performs update(byte[]) within the same with receiver scope, and then invokes digest(). The verified protocol permits Get followed by one or more Update events and digest().

### `The update and digest calls operate on the MessageDigest instance created by the reviewed factory call.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. Kotlin's with(MessageDigest.getInstance("MD5")) establishes the created digest as the receiver for the enclosed update and digest calls.

### `A deployed provider supports the requested MD5 MessageDigest algorithm on every relevant runtime path.` — unknown (the evidence does not decide)

Evidence IDs: . The source requests MD5 and catches failures with runCatching, but the supplied evidence does not identify deployed Android providers or demonstrate runtime availability.

### `The digest result serves a security-sensitive function.` — unknown (the evidence does not decide)

Evidence IDs: . The established local flow derives an integer used by size() and assigned to configuration.size during graph-wrapper construction. The supplied scope does not establish the broader security relevance of that configuration value.

### `A change to this digest can be made solely in this client without compatibility effects on persisted values, peers, or external consumers.` — unknown (the evidence does not decide)

Evidence IDs: . No supplied evidence establishes whether the calculated value, its dependent configuration, or the package-name-derived behavior has compatibility requirements outside the reviewed scope.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The MessageDigest factory algorithm belongs to the verified MessageDigestSpec allow-list of SHA-256, SHA-384, or SHA-512.**
  The reviewed factory call uses the literal "MD5", while the verified specification permits only SHA-256, SHA-384, and SHA-512.

## Migration assessment

**Usage kind:** `runtime_discriminator`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Replace the MD5 factory algorithm with SHA-256, which satisfies the verified MessageDigestSpec allow-list, while preserving the existing update(byte[])-then-digest() lifecycle and caught-failure TYPE1 fallback. The resulting graph-size discriminator changes, so publication requires compatibility review rather than automatic release.

- GraphWrapper.calculateGraphType creates a java.security.MessageDigest using the literal algorithm name MD5, updates it with the main activity package name bytes, completes it with digest(), and returns the digest byte array's contentHashCode(), with TYPE1 as the caught-failure default.
- The verified MessageDigestSpec governs java.security.MessageDigest and permits the update-then-digest branch after acquisition, while requiring the factory algorithm to be SHA-256, SHA-384, or SHA-512.
- The reviewed call order conforms to the verified update-then-digest branch, but the MD5 factory argument does not meet the verified algorithm allow-list.
- The calculation result is used to select a graph configuration size during both channel-graph and time-graph GraphWrapper construction.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004

**Strategy:** Replace the MD5 factory algorithm with SHA-256, which satisfies the verified MessageDigestSpec allow-list, while preserving the existing update(byte[])-then-digest() lifecycle and caught-failure TYPE1 fallback. The resulting graph-size discriminator changes, so publication requires compatibility review rather than automatic release.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` is the JCA message-digest engine and documents factory/update/digest semantics, including completion/reset and final-input digest behavior.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — The JCA guide documents digest creation, input updates, and finalization, including use of `digest(byte[])` for final input.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — The standard-names specification distinguishes standard names and implementation requirements, lists digest output sizes, and states that requirements are not a measure of algorithm strength or application security.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Java SE 8 listed MD5, SHA-1, and SHA-256 as required MessageDigest algorithms.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is scoped as `SPEC java.security.MessageDigest` and declares the quoted `EVENTS`, `ORDER`, and `CONSTRAINTS` clauses.
