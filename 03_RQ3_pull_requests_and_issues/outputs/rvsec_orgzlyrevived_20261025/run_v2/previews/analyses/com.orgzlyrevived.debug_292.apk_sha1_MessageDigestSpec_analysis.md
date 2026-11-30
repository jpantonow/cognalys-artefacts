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
- **Runtime security impact:** `non_security`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA-1

## Confirmed cause

MiscUtils.sha1 invokes java.security.MessageDigest.getInstance with the literal algorithm "SHA-1", which violates MessageDigestSpec's required algorithm allow-list of SHA-256, SHA-384, or SHA-512. The result feeds the established in-process note-modification comparison in the examined scope. [MD-CLAIM-001, MD-CLAIM-003, MD-CLAIM-004, MD-CLAIM-005, MD-CLAIM-006]

## Confirmed facts

- MiscUtils.sha1 requests the SHA-1 algorithm from java.security.MessageDigest, updates the digest with UTF-8 bytes of its String parameter, and calls digest().
- The method returns a long formed by folding the first eight bytes of the computed digest; if its try block throws, it returns the initialized value 0L after printing the exception stack trace.
- The verified MessageDigestSpec allow-list admits SHA-256, SHA-384, and SHA-512, not SHA-1.
- The SHA-1 result is used through NoteViewModel.notePayloadHash to retain an original note-payload value and compare it with a recomputed value when determining whether a note is modified.
- The examined bounded repository analysis classifies this use as an ephemeral runtime discriminator and identifies no persistence, cache, identity/security, or network/protocol sink for the derived value within that analysis scope.
- The governed call received SHA-1 in two recorded application runs.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether any consumer outside the examined repository scope, an earlier release, persisted state, or an external protocol requires the existing SHA-1-derived long value.
- Whether the digest serves any security-sensitive purpose beyond the established in-process note-modification comparison.
- Whether all relevant production execution paths reach this call; the supplied runtime evidence establishes two observed runs, not universal reachability.

## Predicate assessment

### `The MessageDigest factory algorithm is a member of the MessageDigestSpec allow-list.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The target source passes the literal "SHA-1" to MessageDigest.getInstance, while the verified specification allows only SHA-256, SHA-384, and SHA-512. Runtime measurement also recorded SHA-1 at this governed call in two runs.

### `The governed MessageDigest invocation resolves to java.security.MessageDigest.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The target source imports java.security.MessageDigest and invokes getInstance, update, and digest on a MessageDigest-typed value; the verified specification governs that type.

### `The modeled digest computation follows acquisition with getInstance, followed by update, followed by digest completion.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001, SEQ-001. The target method obtains the MessageDigest instance, updates it with s.getBytes("UTF-8"), and then invokes digest(). This is the update-then-digest branch described by the specification.

## Migration assessment

**Usage kind:** `runtime_discriminator`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Subject to a rename-safety authorization, replace the SHA-1 helper with a correctly named SHA-256 helper, migrate the complete resolved internal callers to it, and preserve the existing long-return derivation shape, including folding the same number of digest bytes. This keeps the discriminator recomputed entirely in-process while eliminating the governed SHA-1 factory request; the weak-named helper must not remain as a function that computes SHA-256.

- MiscUtils.sha1 requests the SHA-1 algorithm from java.security.MessageDigest, updates the digest with UTF-8 bytes of its String parameter, and calls digest().
- The verified MessageDigestSpec allow-list admits SHA-256, SHA-384, and SHA-512, not SHA-1.
- The SHA-1 result is used through NoteViewModel.notePayloadHash to retain an original note-payload value and compare it with a recomputed value when determining whether a note is modified.
- The examined bounded repository analysis classifies this use as an ephemeral runtime discriminator and identifies no persistence, cache, identity/security, or network/protocol sink for the derived value within that analysis scope.
- The governed call received SHA-1 in two recorded application runs.

## Forward compatibility

**Status:** `preserved`

Claim IDs: MD-CLAIM-001, MD-CLAIM-003, MD-CLAIM-004, MD-CLAIM-005, MD-CLAIM-006

**Strategy:** Subject to a rename-safety authorization, replace the SHA-1 helper with a correctly named SHA-256 helper, migrate the complete resolved internal callers to it, and preserve the existing long-return derivation shape, including folding the same number of digest bytes. This keeps the discriminator recomputed entirely in-process while eliminating the governed SHA-1 factory request; the weak-named helper must not remain as a function that computes SHA-256.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest computes digests; getInstance selects an algorithm/provider; update and digest implement the documented digest lifecycle; digest(byte[]) performs final update plus completion; and current Java SE documentation specifies platform-support information.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html) — SHA-1, SHA-256, SHA-384, and SHA-512 are standard MessageDigest names; standard names are case-insensitive; the listed digest lengths differ; and additional provider aliases are provider-specific.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — NIST states that federal agencies should transition from SHA-1 to SHA-2 or SHA-3 and identifies a planned SHA-1 transition completion date of December 31, 2030.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is declared for `java.security.MessageDigest`, models the stated getInstance/update/digest signatures and ordering, and contains the literal condition `algorithm in {"SHA-256", "SHA-384", "SHA-512"};`.
