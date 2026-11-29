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
- **Runtime security impact:** `not_established`
- **Scope:** `incomplete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the second argument was not observed to come from a randomized source

## Confirmed cause

The unknown-user path passes the constant string "0".repeat(48) as salt to the four-argument PBEKeySpec constructor, contrary to randomized[salt] (C1, C3; SRC-001, CALL-003, SPEC-001). The observed runtime reports cannot be attributed to that path (C2; RUN-001).

## Confirmed facts

- derive constructs javax.crypto.spec.PBEKeySpec with four arguments and clears the same object in a finally block.
- The salt material reaching the monitored call had two distinct fingerprints across two reporting runs; the measurement does not identify its source expression.
- The constant fallback salt is used for dummy work before an unknown-user login is rejected, rather than being stored as that user's verifier.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which call site and salt source produced the values observed in the two reported runs?
- What are the origins of salts loaded from accounts_v2 in the relevant deployed data?
- Do all production password sources reaching derive avoid hard-coded material?

## Predicate assessment

### `Every salt supplied to the four-argument PBEKeySpec constructor is derived from randomized material.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, CALL-003, SPEC-001. For an unknown username, login passes "0".repeat(48), whose bytes are constant, to derive. That login is rejected after derivation, so the evidence does not show that the constant salt is stored for an account. This source path is not established as the path observed in the reported runs.

### `Salts generated for new, migrated, and reset accounts originate from a secure random source.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, CALL-001, CALL-002, CALL-004, CALL-005, WEB-004. These paths call random(), which fills a 24-byte array using SecureRandom and converts it to a hexadecimal string before derive converts it to bytes.

### `A salt loaded from accounts_v2 was originally generated from randomized material.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The source reads the saved salt from preferences, but does not establish the provenance of every possible saved value.

### `The PBEKeySpec iteration count is at least 10000.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The constructor receives the literal 210000.

### `The PBEKeySpec password argument is not a java.lang.String.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The argument is the char array returned by password.toCharArray(), although its source is a String.

### `Passwords reaching the constructor on production paths are not hard-coded.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, TEST-001, TEST-002, SPEC-001. Production values include caller-supplied and preference-loaded strings, whose complete origins are not established. Supplied instrumentation tests use explicitly test-only password literals.

### `After successful construction, clearPassword is invoked on the same PBEKeySpec instance after its use.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The constructed spec is passed to generateSecret and cleared in the finally block, including when the try body throws.

### `The reviewed method avoids the one-argument and three-argument PBEKeySpec constructors.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. Its only PBEKeySpec construction has four arguments.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **Every salt supplied to the four-argument PBEKeySpec constructor is derived from randomized material.**
  For an unknown username, login passes "0".repeat(48), whose bytes are constant, to derive. That login is rejected after derivation, so the evidence does not show that the constant salt is stored for an account. This source path is not established as the path observed in the reported runs.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `False`

**Safe strategy:** Randomize only the unknown-user dummy salt using the existing secure-random generator. Preserve stored account salts and verifier derivation so existing accounts remain readable.

- derive constructs javax.crypto.spec.PBEKeySpec with four arguments and clears the same object in a finally block.
- The salt material reaching the monitored call had two distinct fingerprints across two reporting runs; the measurement does not identify its source expression.
- The constant fallback salt is used for dummy work before an unknown-user login is rejected, rather than being stored as that user's verifier.
- The security impact of the constant fallback salt is not established by the supplied evidence.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C1, C2, C3, C4

**Strategy:** Randomize only the unknown-user dummy salt using the existing secure-random generator. Preserve stored account salts and verifier derivation so existing accounts remain readable.

## External sources

- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/javax/crypto/spec/PBEKeySpec.html) — PBEKeySpec documents password-based key specification and its constructors and clearPassword method.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/PBEKeySpec.crysl) — The rule declares PBEKeySpec events and includes randomized[salt] and an iteration-count constraint.
- [official](https://docs.oracle.com/en/java/javase/17/security/java-cryptography-architecture-jca-reference-guide.html) — The guide illustrates generating salt with SecureRandom and describes retaining PBE parameters for decryption.
- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/security/SecureRandom.html) — SecureRandom.nextBytes fills an array with random bytes.
- [primary](https://datatracker.ietf.org/doc/html/rfc8018) — RFC 8018 defines PBKDF2 parameters including salt and iteration count, with optional key length and a PRF.
- [official](https://pages.nist.gov/800-63-4/sp800-63b.html) — NIST recommends retaining information that facilitates migration of password-verifier schemes and cost factors.
- [official](https://developer.android.com/reference/javax/crypto/spec/PBEKeySpec) — Android documents PBEKeySpec and its constructors from API level 1.
