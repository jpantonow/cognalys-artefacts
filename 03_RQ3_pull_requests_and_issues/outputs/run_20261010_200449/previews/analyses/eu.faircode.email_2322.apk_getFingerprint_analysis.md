<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `getFingerprint`

**Project:** `eu.faircode.email_2322.apk`  
**Class:** `eu.faircode.email.Helper`  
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

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA1

## Confirmed cause

The rendered constraint finding identifies SHA-1 as the algorithm supplied to a governed java.security.MessageDigest factory acquisition, and SHA-1 is outside the verified rule allow-list. The reviewed wrapper delegates with the literal "SHA1", corroborating the reported constrained value. [SRC-001; SPEC-001; WEB-006]

## Confirmed facts

- The supplied getFingerprint(Context) source delegates with the literal argument "SHA1" to another getFingerprint overload.
- The verified MessageDigest specification governs java.security.MessageDigest and requires the factory algorithm value to be SHA-256, SHA-384, or SHA-512.
- A resolved caller displays a Helper.getFingerprint result in tvFingerprint.
- The supplied consumer analysis records getFingerprint results as operands in equality comparisons.

## Unsupported hypotheses

None reported.

## Missing evidence

- What is the source and body of the delegated getFingerprint(Context, String) overload?
- Does the "SHA1" literal reach java.security.MessageDigest.getInstance, and if so, which exact overload and receiver-specific call sequence are used?
- What values are compared against the computed fingerprint, and are they generated internally, packaged as resources, persisted from an earlier release, or supplied externally?
- Is the returned fingerprint persisted, transmitted, used as an identifier or key, or used by a security-sensitive decision outside the supplied comparison observations?
- Is the reported path reachable under deployed Android providers, and does the selected provider resolve the requested algorithm?

## Predicate assessment

### `The algorithm argument of the governed java.security.MessageDigest.getInstance call belongs to the specification allow-list.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The verified specification requires SHA-256, SHA-384, or SHA-512 for a governed factory call. The supplied target excerpt shows only delegation to getFingerprint(context, "SHA1") and does not include the delegated overload or a MessageDigest factory invocation that would establish the actual algorithm argument at a governed call.

### `The receiver of the relevant factory call is java.security.MessageDigest.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The specification governs exactly java.security.MessageDigest. Although the target file imports that type, the supplied target-method excerpt does not contain a getInstance call or the body of the delegated overload.

### `The receiver-specific digest computation follows the specified Get-then-permitted-digest event order.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The specification requires Get followed by either digest(byte[]) or one-or-more update calls followed by a permitted digest completion. No receiver-specific factory, update, or digest calls are included in the supplied target-method excerpt.

### `The derived fingerprint value remains unpersisted and untransmitted throughout its relevant consumer scope.` — unknown (the evidence does not decide)

Evidence IDs: FLOW-001. The supplied consumer analysis identifies comparison consumers, but explicitly bounds its negative persistence and transmission observations to recognized lexical flows. It does not establish absence of other consumers or sinks.

### `The expected value used to compare the fingerprint is produced internally by the same repository and code path.` — unknown (the evidence does not decide)

Evidence IDs: FLOW-001, CALL-002, CALL-003. A getFingerprint result is recorded as reaching equality comparisons, but the supplied evidence does not establish the provenance of the other comparison operand or whether it represents an external or cross-release contract.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Propose a review-gated replacement of the wrapper's SHA1 algorithm literal with SHA-256 while preserving the method signature, return type, and digest-value derivation shape. Do not publish until review establishes that every comparison operand and any unexamined consumer is recomputed internally rather than persisted, transmitted, or supplied by another program or release.

- The supplied getFingerprint(Context) source delegates with the literal argument "SHA1" to another getFingerprint overload.
- The verified MessageDigest specification governs java.security.MessageDigest and requires the factory algorithm value to be SHA-256, SHA-384, or SHA-512.
- A resolved caller displays a Helper.getFingerprint result in tvFingerprint.
- The supplied consumer analysis records getFingerprint results as operands in equality comparisons.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004

**Strategy:** Propose a review-gated replacement of the wrapper's SHA1 algorithm literal with SHA-256 while preserving the method signature, return type, and digest-value derivation shape. Do not publish until review establishes that every comparison operand and any unexamined consumer is recomputed internally rather than persisted, transmitted, or supplied by another program or release.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest computes message digests; `digest(byte[])` is a final update followed by completion, and finalization resets the object.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — Standard names should be preferred to aliases for portability; algorithm names are case-insensitive and aliases may be provider-specific.
- [official](https://docs.oracle.com/en/java/javase/20/docs/specs/security/standard-names.html) — SHA-1, SHA-256, SHA-384, and SHA-512 are distinct digest algorithms with distinct output lengths.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — NIST recommends transitioning away from SHA-1 and identifies SHA-2/SHA-3 alternatives; at least SHA-256 is encouraged where interoperability is needed.
- [official](https://developer.android.com/reference/java/security/MessageDigest) — The Android reference lists SHA-256, SHA-384, and SHA-512 as supported from Android API level 1.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule governs `java.security.MessageDigest`, binds the first `getInstance` argument as `algorithm`, and constrains it to `SHA-256`, `SHA-384`, or `SHA-512`, alongside offset/length predicates and an event-order condition.
