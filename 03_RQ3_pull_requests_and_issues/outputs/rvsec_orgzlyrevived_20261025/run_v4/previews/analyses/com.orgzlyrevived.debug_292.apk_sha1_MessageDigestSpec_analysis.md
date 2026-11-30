<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `sha1`

**Project:** `com.orgzlyrevived.debug_292.apk`  
**Class:** `com.orgzly.android.util.MiscUtils`  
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
- **Generation:** `supported`
- **Publication:** `eligible_after_validation`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA-1

## Confirmed cause

MiscUtils.sha1 passes the forbidden literal "SHA-1" to java.security.MessageDigest.getInstance; SHA-1 is outside the rule's and detector message's accepted SHA-2 allow-list (C-001, C-002, C-006).

## Confirmed facts

- MiscUtils.sha1 invokes java.security.MessageDigest.getInstance with the literal algorithm value "SHA-1".
- The verified MessageDigestSpec governs java.security.MessageDigest and requires the factory algorithm to be one of SHA-256, SHA-384, or SHA-512.
- The reviewed SHA-1 digest use is an in-process note-modification discriminator: a baseline digest-derived long is compared with a recomputed long.
- The supplied bounded repository analysis found one resolved caller of MiscUtils.sha1 and classified the value's observed use as ephemeral rather than a persistence, network/protocol, identity/security, or cache sink.
- Runtime measurement observed SHA-1 at the governed factory call in two application runs, but does not establish the digest input's producer or security impact.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether any out-of-repository consumer, persisted representation, protocol, backup, or prior release depends on values returned by MiscUtils.sha1.
- Whether this runtime discriminator has any security-relevant role beyond the note-modification comparison established in the supplied code.
- Which exact CrySL revision was used by the reporting detector; the current verified rule lists three hyphenated SHA-2 names, while the runtime report displays six names. This discrepancy does not affect the established rejection of SHA-1.

## Predicate assessment

### `The MessageDigest factory algorithm is an allowed algorithm under the verified MessageDigestSpec allow-list.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. MiscUtils.sha1 passes the literal "SHA-1" to the resolved java.security.MessageDigest.getInstance call. The verified specification permits SHA-256, SHA-384, and SHA-512, not SHA-1. Runtime measurement also recorded SHA-1 reaching this call in two runs.

### `The modeled MessageDigest computation follows a Get, Update, then digest() sequence on the digest instance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The reviewed method obtains a MessageDigest, calls update with UTF-8 bytes, and then calls the zero-argument digest method. This matches the specification's update-then-digest branch at source level.

### `The digest output is used to determine whether the current note payload differs from a baseline computed by the same notePayloadHash helper.` — confirmed (the requirement holds)

Evidence IDs: SRC-002, FLOW-001, FLOW-002. notePayloadHash calls MiscUtils.sha1; originalHash is assigned from notePayloadHash, and isNoteModified compares a newly computed notePayloadHash value with originalHash.

### `Within the examined bounded repository dataflow, the derived digest value has no identified persistence, network/protocol, identity/security, or cache sink.` — confirmed (the requirement holds)

Evidence IDs: FLOW-001, FLOW-002. The bounded forward-slice assessment classifies the value as an ephemeral runtime discriminator and records no blocking or non-blocking sinks in those categories. This is limited to the examined repository slice and is not proof that no unexamined consumer exists.

### `All consumers of the digest-derived value are governed solely by an internal repository contract with no external or prior-release dependency.` — unknown (the evidence does not decide)

Evidence IDs: . The supplied scope identifies an internal runtime comparison, but its external-contract scope is explicitly unknown. The evidence does not establish the absence of external, packaged, reflective, or prior-release consumers outside the examined repository scope.

## Migration assessment

**Usage kind:** `runtime_discriminator`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `True`

**Safe strategy:** Use SHA-256, which is accepted by the detector's rendered allow-list, while preserving the helper's signature, long return shape, and eight-byte folding behavior. Rename the weakly named helper to reflect SHA-256 and update its resolved internal caller.

- MiscUtils.sha1 invokes java.security.MessageDigest.getInstance with the literal algorithm value "SHA-1".
- The verified MessageDigestSpec governs java.security.MessageDigest and requires the factory algorithm to be one of SHA-256, SHA-384, or SHA-512.
- The reviewed SHA-1 digest use is an in-process note-modification discriminator: a baseline digest-derived long is compared with a recomputed long.
- The supplied bounded repository analysis found one resolved caller of MiscUtils.sha1 and classified the value's observed use as ephemeral rather than a persistence, network/protocol, identity/security, or cache sink.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C-001, C-002, C-003, C-004

**Strategy:** Use SHA-256, which is accepted by the detector's rendered allow-list, while preserving the helper's signature, long return shape, and eight-byte folding behavior. Rename the weakly named helper to reflect SHA-256 and update its resolved internal caller.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — Documents MessageDigest creation, update/digest usage, `digest(byte[])` final-update behavior, and digest completion/reset semantics.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html) — Documents SHA-1/SHA-2 standard names and digest lengths and cautions that SHA-1 has cryptanalytic weaknesses.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — Declares `SPEC java.security.MessageDigest`, enumerates modeled `getInstance`, `update`, and `digest` call forms, and constrains `algorithm` to `SHA-256`, `SHA-384`, or `SHA-512`.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — Recommends transitioning away from SHA-1 and identifies SHA-2 and SHA-3 as alternatives.
