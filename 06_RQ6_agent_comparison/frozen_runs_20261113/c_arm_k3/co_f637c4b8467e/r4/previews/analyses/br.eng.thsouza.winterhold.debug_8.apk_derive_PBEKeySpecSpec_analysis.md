<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `derive`

**Project:** `br.eng.thsouza.winterhold.debug_8.apk`  
**Class:** `br.eng.thsouza.winterhold.WebAccessUsers$Companion`  
**Specification:** `PBEKeySpecSpec`  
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

the second argument was not observed to come from a randomized source

## Confirmed cause

The unknown-user path passes a fixed string as the salt to the four-argument PBEKeySpec constructor, violating the rule's randomized-salt predicate. The resulting dummy derivation is followed by rejection and does not establish a compromised account verifier. [C3, C4; SRC-001, CALL-003, SPEC-001]

## Confirmed facts

- The runtime measurement reports two distinct salt-byte fingerprints across two runs, but does not identify their source expressions.
- Both exploration traces list WebAccessUsers initialization, derive and random as executed methods; these method lists do not establish a call stack for the reported constructor invocations.
- The fixed fallback is used for a dummy derivation when login finds no matching user; that path does not authenticate the missing user.
- The supplied source establishes a fixed-salt path, but does not establish that this path produced either runtime-reported value or that a real account verifier used the fallback.
- The finally block clears the PBEKeySpec's internal password copy; it does not establish erasure of the original String or other copies.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which call site and salt source produced each of the two reported runtime observations?
- What are the upstream production origins of all passwords supplied to add, resetPassword and login?
- What generated salts in any pre-existing accounts_v2 records not created by the supplied current code?

## Predicate assessment

### `The PBEKeySpec salt supplied on an unknown-user login originates from randomized material.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, CALL-003, SPEC-001. When no user matches, login passes "0".repeat(48) to derive, which converts that fixed string to the constructor's salt bytes. The call occurs before the unknown user is rejected.

### `Salts for newly created, migrated and password-reset accounts originate from randomized material.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, CALL-001, CALL-002, CALL-004, CALL-005. Those call sites use random(), which fills 24 bytes with SecureRandom.nextBytes and encodes them as a string before derive converts it to bytes.

### `The PBEKeySpec iteration count is at least 10000.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The constructor receives the literal 210000.

### `The constructor receives a non-String password argument.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The argument is password.toCharArray(), although the derive parameter itself is a String.

### `Production password material passed to the constructor is not hard-coded on every reachable call path.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, TEST-001, TEST-002, SPEC-001. The immediate callers use preferences, generated values or caller-supplied strings; the supplied production caller evidence does not establish every upstream password origin. Instrumentation tests separately use literal test passwords.

### `A successfully constructed PBEKeySpec is followed by clearPassword on the same instance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The constructor result is assigned to spec, and the finally block calls spec.clearPassword() after the key-generation attempt, including exceptional exits from the try block.

### `Construction in derive uses the four-argument overload rather than the password-only or three-argument overload.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The imported javax.crypto.spec.PBEKeySpec is constructed with four arguments.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The PBEKeySpec salt supplied on an unknown-user login originates from randomized material.**
  When no user matches, login passes "0".repeat(48) to derive, which converts that fixed string to the constructor's salt bytes. The call occurs before the unknown user is rejected.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `False`

**Safe strategy:** Replace only the fixed unknown-user fallback salt with a salt from the existing SecureRandom-backed random() helper. Continue using each existing account's stored salt for verification; do not change or migrate stored verifiers.

- The fixed fallback is used for a dummy derivation when login finds no matching user; that path does not authenticate the missing user.
- The supplied source establishes a fixed-salt path, but does not establish that this path produced either runtime-reported value or that a real account verifier used the fallback.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C3, C4

**Strategy:** Replace only the fixed unknown-user fallback salt with a salt from the existing SecureRandom-backed random() helper. Continue using each existing account's stored salt for verification; do not change or migrate stored verifiers.

## External sources

- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/javax/crypto/spec/PBEKeySpec.html) — PBEKeySpec documents password-based key specification and its constructors and clearPassword method.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/PBEKeySpec.crysl) — The rule declares PBEKeySpec events and includes randomized[salt] and an iteration-count constraint.
- [official](https://docs.oracle.com/en/java/javase/17/security/java-cryptography-architecture-jca-reference-guide.html) — The guide illustrates generating salt with SecureRandom and describes retaining PBE parameters for decryption.
- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/security/SecureRandom.html) — SecureRandom.nextBytes fills an array with random bytes.
- [primary](https://datatracker.ietf.org/doc/html/rfc8018) — RFC 8018 defines PBKDF2 parameters including salt and iteration count, with optional key length and a PRF.
- [official](https://pages.nist.gov/800-63-4/sp800-63b.html) — NIST recommends retaining information that facilitates migration of password-verifier schemes and cost factors.
- [official](https://developer.android.com/reference/javax/crypto/spec/PBEKeySpec) — Android documents PBEKeySpec and its constructors from API level 1.
