<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `sha1`

**Project:** `com.orgzlyrevived.debug_292.apk`  
**Class:** `com.orgzly.android.util.MiscUtils`  
**Specification:** `MessageDigestSpec`  
**Decision:** `MULTI_FILE_FIX_SUPPORTED`  
**Review status:** `MULTI_FILE_FIX_SUPPORTED`

## Interpretation

The evidence supports generating a code correction.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `non_security`
- **Scope:** `complete`
- **Generation:** `supported`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA-1

## Confirmed cause

MiscUtils.sha1 calls java.security.MessageDigest.getInstance("SHA-1"), which violates MessageDigestSpec's required algorithm allow-list. The factory target is the governed java.security.MessageDigest API, and the source ordering otherwise conforms to the update-then-digest branch.

## Confirmed facts

- MiscUtils.sha1 invokes java.security.MessageDigest.getInstance with the literal algorithm value "SHA-1".
- The SHA-1 factory argument does not satisfy the verified MessageDigestSpec algorithm-membership condition.
- A runtime measurement recorded SHA-1 reaching the governed factory call at MiscUtils.java:193 during two reported application runs.
- The sha1 result is a 64-bit value formed by folding only the first eight bytes of the MessageDigest output.
- The identified use of the sha1 result is an ephemeral runtime discriminator for note modifications.
- The complete bounded repository scan identified no persistence, transmission, identity/security, cache, or protocol sink for the derived value.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether note-modification detection is intended to provide a security guarantee against an adversary rather than ordinary in-process change detection.
- Whether any requirement outside the supplied repository imposes an exact SHA-1-derived value or algorithm contract, despite no such sink or caller being identified in the examined repository scope.
- Whether deployment-specific provider behavior beyond the two observed runs affects MessageDigest algorithm availability or execution behavior.

## Predicate assessment

### `The MessageDigest factory algorithm belongs to the MessageDigestSpec allow-list of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The resolved java.security.MessageDigest factory call uses the literal "SHA-1". SHA-1 is outside the verified specification allow-list; runtime measurement also recorded SHA-1 at this governed call in two runs.

### `The governed MessageDigest operations follow the required factory, update, and completion ordering.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The reviewed method acquires a MessageDigest, invokes update on that instance with UTF-8 bytes, and subsequently invokes the no-argument digest overload. This matches the update-then-digest branch's source ordering.

### `The factory invocation is resolved to the java.security.MessageDigest type governed by MessageDigestSpec.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. MiscUtils imports java.security.MessageDigest and invokes MessageDigest.getInstance; the specification applies to java.security.MessageDigest.

### `The returned long is derived from the first eight bytes of the completed digest.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. After md.digest(), the method iterates from index 0 through 7, shifts the long by eight bits, and folds in each digest byte before returning the long.

### `The expected comparison value is produced internally by the same notePayloadHash computation path.` — confirmed (the requirement holds)

Evidence IDs: SRC-002, FLOW-001, FLOW-002. NoteViewModel assigns originalHash from notePayloadHash(payload) and compares a newly computed notePayloadHash(payload) against originalHash in isNoteModified().

### `The derived digest value serves a security-sensitive purpose.` — unknown (the evidence does not decide)

Evidence IDs: SRC-002, FLOW-001, FLOW-002. The supplied source and bounded value-flow analysis establish modification detection through an in-process comparison, but they do not establish authentication, adversarial integrity protection, password handling, identity, or another security-sensitive purpose.

## Migration assessment

**Usage kind:** `runtime_discriminator`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Replace the SHA-1 factory literal with SHA-256, rename the misleading sha1 helper to a SHA-256-accurate name, and update its sole resolved caller. Preserve the String-to-bytes-to-MessageDigest flow, the long return type, and folding of exactly the first eight completed-digest bytes; only the digest algorithm and accurately named call boundary change.

- MiscUtils.sha1 invokes java.security.MessageDigest.getInstance with the literal algorithm value "SHA-1".
- The SHA-1 factory argument does not satisfy the verified MessageDigestSpec algorithm-membership condition.
- A runtime measurement recorded SHA-1 reaching the governed factory call at MiscUtils.java:193 during two reported application runs.
- The sha1 result is a 64-bit value formed by folding only the first eight bytes of the MessageDigest output.
- The identified use of the sha1 result is an ephemeral runtime discriminator for note modifications.
- The complete bounded repository scan identified no persistence, transmission, identity/security, cache, or protocol sink for the derived value.

## Forward compatibility

**Status:** `preserved`

Claim IDs: MD-001, MD-002, MD-003, MD-004, MD-005, MD-006

**Strategy:** Replace the SHA-1 factory literal with SHA-256, rename the misleading sha1 helper to a SHA-256-accurate name, and update its sole resolved caller. Preserve the String-to-bytes-to-MessageDigest flow, the long return type, and folding of exactly the first eight completed-digest bytes; only the digest algorithm and accurately named call boundary change.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; `digest(byte[])` performs a final update then completes; completion resets the object; `getInstance` selects an implementation through providers.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Documents standard SHA algorithm names, case-insensitive naming, output sizes, and Java SE required-algorithm information.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Oracle provider documentation lists SHA-256, SHA-384, and SHA-512 among MessageDigest algorithms.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Supports the distinction between Java SE requirements and individual provider support on older platforms.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — NIST directs federal agencies to transition away from SHA-1 and use SHA-2 or SHA-3 alternatives, and encourages at least SHA-256 where hash interoperability is required.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — Declares `SPEC java.security.MessageDigest`, the `getInstance`, `update`, and `digest` event patterns, the event protocol, and the SHA-256/SHA-384/SHA-512 membership condition.
