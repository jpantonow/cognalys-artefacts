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
- **Runtime security impact:** `not_established`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA1

## Confirmed cause

ConversationListAdapter's constructor resolves java.security.MessageDigest.getInstance with the literal "SHA1", which is outside MessageDigestSpec's required SHA-256/SHA-384/SHA-512 algorithm allow-list (MD-001, MD-002, MD-003, MD-006).

## Confirmed facts

- ConversationListAdapter imports java.security.MessageDigest and assigns MessageDigest.getInstance("SHA1") to its digest field in its constructor.
- The reviewed MessageDigest factory call is within the declared type scope of MessageDigestSpec, which governs java.security.MessageDigest acquisitions and constrains the selected algorithm.
- The SHA1 factory argument does not satisfy the verified MessageDigestSpec algorithm allow-list.
- The digest input is formed from the current ThreadRecord thread ID and recipient IDs, and the digest bytes are converted to the long returned by getItemId.
- A runtime measurement recorded SHA1 reaching the governed call at ConversationListAdapter.java:80 in one application run.

## Unsupported hypotheses

- The digest-derived value is plausibly used as a runtime adapter-item discriminator because it is returned by getItemId and the adapter enables stable IDs; this classification does not establish that no persisted or external consumer exists.

## Missing evidence

- Whether the digest-derived long is used only during an in-process RecyclerView lifecycle or is also persisted, exported, transmitted, or used as a key outside the shown code.
- Whether any external producer, backend, earlier release, or framework contract expects values derived using SHA-1.
- Whether the resulting adapter IDs participate in a security-sensitive decision or have adversarial integrity requirements.
- Which Android runtime and security provider are deployed, and whether the intended replacement algorithm has the required support there.

## Predicate assessment

### `The algorithm argument to the governed java.security.MessageDigest.getInstance call is a member of the MessageDigestSpec allow-list.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source imports java.security.MessageDigest and assigns MessageDigest.getInstance("SHA1") to the digest field. The verified specification allows SHA-256, SHA-384, or SHA-512; SHA1 is not a member of that set. A runtime measurement also recorded SHA1 reaching the governed call in one run.

### `The field-held MessageDigest instance is acquired before the digest(byte[]) computation that uses that field.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SEQ-002, SPEC-001. The constructor assigns the digest field from MessageDigest.getInstance("SHA1"), and getItemId later invokes digest.digest(builder.toString().getBytes()) on that field. The specification permits digest(byte[]) after acquisition.

### `The governed digest computation uses the digest(byte[]) branch modeled by MessageDigestSpec.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The digest field's invocation has one byte-array argument, builder.toString().getBytes(). The specification identifies digest(byte[]) as its DigestWithInput branch.

### `The derived digest value has no persisted, transmitted, exported, protocol, identity, or security-sensitive consumer.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The supplied target source establishes that a long derived from digest bytes is returned by getItemId, but it does not establish every framework or repository consumer of that returned value. Absence of a shown sink is not evidence that such a consumer is absent.

### `The digest-derived value is compatible with all values produced by external programs, prior releases, or external backends that may consume it.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. No supplied evidence identifies an expected digest value, a protocol, persisted representation, external backend, or cross-release contract for the long returned by getItemId.

### `The digest serves a security function requiring collision resistance or authentication properties.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The source shows derivation of an adapter item ID from a thread ID and recipient IDs, but it does not establish a security purpose, adversarial comparison, authentication, integrity validation, or another security sink.

## Migration assessment

**Usage kind:** `runtime_discriminator`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Replace the constructor's disallowed SHA1 acquisition with detector-accepted SHA-256, preserving the MessageDigest lifecycle, input construction, method signatures, return type, and number of digest bytes folded into the returned stable ID. Treat the resulting stable-ID value change as publication-review-sensitive because the bounded evidence does not establish all persisted, external, or cross-release consumers.

- ConversationListAdapter imports java.security.MessageDigest and assigns MessageDigest.getInstance("SHA1") to its digest field in its constructor.
- The reviewed MessageDigest factory call is within the declared type scope of MessageDigestSpec, which governs java.security.MessageDigest acquisitions and constrains the selected algorithm.
- The SHA1 factory argument does not satisfy the verified MessageDigestSpec algorithm allow-list.
- The digest input is formed from the current ThreadRecord thread ID and recipient IDs, and the digest bytes are converted to the long returned by getItemId.
- The digest-derived value is plausibly used as a runtime adapter-item discriminator because it is returned by getItemId and the adapter enables stable IDs; this classification does not establish that no persisted or external consumer exists.
- A runtime measurement recorded SHA1 reaching the governed call at ConversationListAdapter.java:80 in one application run.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: MD-001, MD-002, MD-003, MD-004, MD-005, MD-006

**Strategy:** Replace the constructor's disallowed SHA1 acquisition with detector-accepted SHA-256, preserving the MessageDigest lifecycle, input construction, method signatures, return type, and number of digest bytes folded into the returned stable ID. Treat the resulting stable-ID value change as publication-review-sensitive because the bounded evidence does not establish all persisted, external, or cross-release consumers.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — Documents MessageDigest acquisition, update/digest lifecycle, `digest(byte[])` semantics, and Java SE 26 algorithm support requirements.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Defines standard algorithm names and digest output lengths.
- [official](https://docs.oracle.com/en/java/javase/26/security/java-cryptography-architecture-jca-reference-guide.html) — Recommends standard names and notes case-insensitive algorithm names.
- [official](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-131Ar2.pdf) — States SHA-1's non-signature acceptability is limited to cases where collision resistance is not required, and SHA-256/384/512 are acceptable for all hash-function applications.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — Declares `SPEC java.security.MessageDigest`, `getInstance` event signatures, update/digest event signatures, and the SHA-256/SHA-384/SHA-512 constraint.
- [official](https://docs.oracle.com/en/java/javase/18/docs/api/java.base/java/security/MessageDigest.html) — Shows that Java SE 18's required MessageDigest support set differed from Java SE 26's.
- [official](https://docs.oracle.com/en/java/javase/26/security/security-developer-guide.pdf) — Lists SHA-256, SHA-384, and SHA-512 support for Oracle's documented SUN provider.
