<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `hashCode`

**Project:** `net.gaast.giggity_769.apk`  
**Class:** `net.gaast.giggity.Schedule$Item`  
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

The constraint reported by the rule is violated: Schedule.Item.hashCode invokes the governed java.security.MessageDigest.getInstance factory with the literal algorithm "MD5", which is outside the rule allow-list of SHA-256, SHA-384, and SHA-512 (C-002, C-004, C-005).

## Confirmed facts

- Schedule.Item.hashCode is an Object.hashCode override that returns an int derived from an MD5 MessageDigest result when the MD5 acquisition succeeds.
- The reviewed factory invocation is MessageDigest.getInstance("MD5") for the imported java.security.MessageDigest type.
- The MD5-derived byte array is folded from bytes 0 through 3 into the returned int value.
- The verified MessageDigest specification governs java.security.MessageDigest and admits SHA-256, SHA-384, and SHA-512 at the factory algorithm constraint.
- The reviewed MD5 factory argument does not satisfy the verified specification's algorithm-membership constraint.
- The method has a NoSuchAlgorithmException path that returns super.hashCode() rather than a digest-derived value.

## Unsupported hypotheses

- The digest's observed purpose is a hashCode-derived runtime discriminator, including a compareTo tie-breaker; a security purpose is not established by the supplied evidence.

## Missing evidence

- Whether Reminder.java's item.hashCode() invocation resolves to Schedule.Item.hashCode and, if so, whether its resulting identifier has persistence or cross-process requirements.
- Whether any consumer outside the bounded static flow persists, transmits, exports, or compares this hashCode value across releases or against externally produced values.
- Whether Item's URL-derived hash remains consistent with the applicable equality and object-lifetime contract under all reachable state transitions.
- Whether the production Android runtime reaches this path and provides the requested MD5 implementation.
- Which exact CrySL rule revision generated the diagnostic and why its displayed allow-list includes non-hyphenated SHA-2 spellings.

## Predicate assessment

### `The MessageDigest factory call resolves to java.security.MessageDigest.getInstance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. Schedule.java imports java.security.MessageDigest and invokes MessageDigest.getInstance("MD5") in Schedule.Item.hashCode(). The verified specification governs java.security.MessageDigest.

### `The selected MessageDigest algorithm belongs to the specification allow-list of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The factory argument is the literal "MD5", while the verified specification admits only SHA-256, SHA-384, and SHA-512.

### `The digest computation calls occur in the required source order of factory acquisition, update, and digest completion on the md5 receiver.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001, SEQ-001. The reviewed method assigns the factory result to md5, calls md5.update(getUrl().getBytes()), and then calls md5.digest(). This is the update-then-digest branch modeled by the specification. This finding does not make the overall CrySL path conform because the factory algorithm predicate is violated.

### `The update input is supplied to the MessageDigest instance before the zero-argument digest completion call.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The source passes getUrl().getBytes() to md5.update(), then assigns the result of md5.digest() to raw.

### `The derived digest value remains free of persistence, transmission, protocol, identity, and security sinks throughout the repository and external consumers.` — unknown (the evidence does not decide)

Evidence IDs: FLOW-001. The bounded consumer analysis reports no identified persistence or transmission sink, but its stated lexical and hop limits do not establish the absence of all such consumers. The supplied scope also marks the external contract unknown.

### `The hashCode implementation remains consistent with the applicable equals contract over the same participating state.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The reviewed Item class does not define an equals override, and the supplied evidence does not establish the complete lifetime and mutation conditions needed to decide whether the URL-derived hash remains consistent with all applicable equality uses.

## Migration assessment

**Usage kind:** `runtime_discriminator`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Apply the authorized hashCode-specific migration: remove java.security.MessageDigest usage from Schedule.Item.hashCode and use a non-cryptographic hash over the same URL-derived input, such as the equivalent String.hashCode form. Preserve the method signature, int result type, and the state participating in the hash; remove obsolete digest-specific exception and byte-buffer handling. Add or update unit coverage for equal hashed state and hashCode/equals consistency. The change is generated for review because the bounded analysis does not settle all external or cross-release consumers.

- Schedule.Item.hashCode is an Object.hashCode override that returns an int derived from an MD5 MessageDigest result when the MD5 acquisition succeeds.
- The reviewed factory invocation is MessageDigest.getInstance("MD5") for the imported java.security.MessageDigest type.
- The verified MessageDigest specification governs java.security.MessageDigest and admits SHA-256, SHA-384, and SHA-512 at the factory algorithm constraint.
- The reviewed MD5 factory argument does not satisfy the verified specification's algorithm-membership constraint.
- The digest's observed purpose is a hashCode-derived runtime discriminator, including a compareTo tie-breaker; a security purpose is not established by the supplied evidence.
- The method has a NoSuchAlgorithmException path that returns super.hashCode() rather than a digest-derived value.
- The complete set of persisted, transmitted, external, reflective, and cross-release consumers of this hashCode value is not established.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C-001, C-002, C-004, C-005, C-006, C-007, C-008

**Strategy:** Apply the authorized hashCode-specific migration: remove java.security.MessageDigest usage from Schedule.Item.hashCode and use a non-cryptographic hash over the same URL-derived input, such as the equivalent String.hashCode form. Preserve the method signature, int result type, and the state participating in the hash; remove obsolete digest-specific exception and byte-buffer handling. Add or update unit coverage for equal hashed state and hashCode/equals consistency. The change is generated for review because the bounded analysis does not settle all external or cross-release consumers.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest is the JCA digest engine API; `getInstance`, `update`, and `digest` govern its normal use, and `digest(byte[])` performs a final update followed by completion.
- [official](https://docs.oracle.com/en/java/javase/22/security/java-cryptography-architecture-jca-reference-guide.html) — Applications should use standard names because aliases are not consistently available across providers.
- [official](https://docs.oracle.com/en/java/javase/17/docs/specs/security/standard-names.html) — MD5, SHA-256, SHA-384, and SHA-512 have 128-, 256-, 384-, and 512-bit digest outputs, respectively, and standard names are case-insensitive while aliases are provider-specific.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Java SE 8 required MD5, SHA-1, and SHA-256 MessageDigest implementations.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is declared as `SPEC java.security.MessageDigest`, declares the listed `getInstance`, `update`, and `digest` events, and constrains `algorithm` to the three hyphenated SHA-2 names.
