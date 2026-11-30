<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `<init>`

**Project:** `org.jimvixx.smsecure.debug_10400.apk`  
**Class:** `org.jimvixx.smsecure.ConversationListAdapter`  
**Specification:** `MessageDigestSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `unknown`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA1

## Confirmed cause

The constructor initializes the governed java.security.MessageDigest field through MessageDigest.getInstance("SHA1"), and SHA1 is outside MessageDigestSpec's required allow-list of SHA-256, SHA-384, and SHA-512. [CLM-001, CLM-002, CLM-003]

## Confirmed facts

- ConversationListAdapter imports java.security.MessageDigest, initializes its digest field with MessageDigest.getInstance("SHA1"), and invokes digest.digest(byte[]) in getItemId.
- The verified MessageDigestSpec governs java.security.MessageDigest and requires the factory algorithm to be one of SHA-256, SHA-384, or SHA-512.
- The source-selected SHA1 algorithm does not satisfy the verified specification allow-list.
- One runtime detector measurement recorded SHA1 reaching the governed call at ConversationListAdapter.java:80.
- The digest input is built from a ThreadRecord thread ID followed by that record's recipient IDs, separated by "::".
- The digest output is folded to a long by Conversions.byteArrayToLong and returned from getItemId.
- A replacement from SHA-1 to an allow-listed SHA-2 algorithm changes digest output width; whether that affects compatibility depends on consumers or contracts not established here.

## Unsupported hypotheses

- A runtime-discriminator role is plausible because the digest-derived long is returned from getItemId and the adapter enables stable IDs, but the supplied evidence does not establish the Android consumer semantics or exclude other consumers.

## Missing evidence

- Does any consumer of ConversationListAdapter.getItemId persist, transmit, export, or compare the derived long outside the current process or release?
- Is the getItemId value exclusively an in-process RecyclerView stable-ID discriminator, and what behavior does its consumer require?
- Can superclass construction or another lifecycle path invoke getItemId before the constructor initializes the digest field?
- Does an external system, prior release, or persisted representation require SHA-1-derived values?
- Does this digest have a security-sensitive role beyond the source-level stable-ID indicators?

## Predicate assessment

### `The MessageDigest factory call resolves to the governed type java.security.MessageDigest.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The reviewed source imports java.security.MessageDigest and invokes MessageDigest.getInstance to initialize the MessageDigest-typed digest field. The verified specification governs that exact type.

### `The selected MessageDigest algorithm belongs to the specification allow-list {SHA-256, SHA-384, SHA-512}.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source selects the literal "SHA1", which is not one of the verified specification's allowed algorithm literals. A runtime measurement also recorded SHA1 reaching this governed call in one execution.

### `The digest operation invokes the MessageDigest.digest(byte[]) overload with byte input.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. getItemId invokes digest.digest(builder.toString().getBytes()). The specification identifies digest(byte[]) as the permitted digest-with-input branch.

### `Each receiver-specific digest computation follows the specification's required Get-before-digest event order.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SEQ-002, SPEC-001. The factory call occurs in the constructor and the digest call occurs in getItemId through the same field, but the supplied field sequence evidence explicitly does not establish cross-method execution order. The superclass behavior that could affect calls during construction is not supplied.

### `The digest-derived value has no persisted, transmitted, exported, external-comparison, or cross-release compatibility consumer.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The supplied target source shows conversion of the digest output to a long and return from getItemId, but it does not establish the complete consumer inventory or external contracts of that returned value.

### `The expected value for any comparison involving the digest-derived value is produced internally by this repository on the same execution path.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. No expected digest value or comparison is shown in the reviewed source. The supplied evidence therefore does not establish an internal expected-value source.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Replace the constructor's governed MessageDigest algorithm literal "SHA1" with the canonical allow-listed "SHA-256", preserving the existing field, getItemId signature, byte-to-long conversion, and digest-input construction. This is review-only because the returned long's complete consumer and compatibility contract are not established; do not introduce persistence or transmission of the derived value.

- ConversationListAdapter imports java.security.MessageDigest, initializes its digest field with MessageDigest.getInstance("SHA1"), and invokes digest.digest(byte[]) in getItemId.
- The verified MessageDigestSpec governs java.security.MessageDigest and requires the factory algorithm to be one of SHA-256, SHA-384, or SHA-512.
- The source-selected SHA1 algorithm does not satisfy the verified specification allow-list.
- The digest output is folded to a long by Conversions.byteArrayToLong and returned from getItemId.
- A runtime-discriminator role is plausible because the digest-derived long is returned from getItemId and the adapter enables stable IDs, but the supplied evidence does not establish the Android consumer semantics or exclude other consumers.
- A replacement from SHA-1 to an allow-listed SHA-2 algorithm changes digest output width; whether that affects compatibility depends on consumers or contracts not established here.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-006, CLM-007, CLM-008

**Strategy:** Replace the constructor's governed MessageDigest algorithm literal "SHA1" with the canonical allow-listed "SHA-256", preserving the existing field, getItemId signature, byte-to-long conversion, and digest-input construction. This is review-only because the returned long's complete consumer and compatibility contract are not established; do not introduce persistence or transmission of the derived value.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; `digest(byte[])` performs a final update followed by completion; digest completion resets the object; algorithm availability and provider behavior are documented here.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html#messagedigest-algorithms) — SHA-1, SHA-256, SHA-384, and SHA-512 have documented 160-, 256-, 384-, and 512-bit output sizes respectively; standard names are case-insensitive and provider aliases are provider-dependent.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Java SE 8 documents MD5, SHA-1, and SHA-256 as required `MessageDigest` algorithms.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — Algorithm availability depends on installed/selected providers; provider-specific assumptions reduce portability; standard names should be used where portability matters.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — NIST recommends transitioning away from SHA-1 and using SHA-2 or SHA-3 for secure-hash applications; SHA-256 is an encouraged minimum interoperability choice.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule declares `SPEC java.security.MessageDigest`; models `getInstance`, `update`, and `digest` calls; requires `algorithm in {"SHA-256", "SHA-384", "SHA-512"};`; and includes the stated protocol and bounds constraints.
