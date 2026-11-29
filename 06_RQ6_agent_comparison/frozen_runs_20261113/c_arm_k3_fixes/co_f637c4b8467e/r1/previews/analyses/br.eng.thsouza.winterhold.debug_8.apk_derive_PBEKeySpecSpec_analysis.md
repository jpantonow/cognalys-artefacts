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
- **Scope:** `incomplete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the second argument was not observed to come from a randomized source

## Confirmed cause

The unknown-user login path passes the fixed string "0" repeated 48 times as the salt to derive, which converts it to the second argument of PBEKeySpec. This path violates the randomized-salt predicate. The observed runtime reports cannot be individually attributed to that path. [C1, C2, C3, CALL-003, SRC-001, SPEC-001]

## Confirmed facts

- The reported call is a four-argument construction of javax.crypto.spec.PBEKeySpec, with salt as its second argument.
- The runtime monitor recorded two distinct salt-byte fingerprints across two reporting runs and did not observe an admitted producer for the tracked byte array.
- Both explored runs executed derive, random, and the WebAccessUsers initializer, but the supplied method-level trace does not tie a particular random invocation or initializer branch to a reported salt.
- clearPassword clears the spec's internal password copy; the evidence does not show it clears the original String or all provider-held material.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which source path supplied the salt in each of the two reported runtime observations?
- What generated any accounts_v2 salts already present in a deployment, and what password sources reach the production account-management callers?

## Predicate assessment

### `The governed construction uses the four-argument PBEKeySpec constructor.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The imported javax.crypto.spec.PBEKeySpec is constructed with password, salt, iteration count, and key length.

### `The iteration count is at least 10000.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The constructor receives 210000 iterations.

### `The password argument to PBEKeySpec is not a String.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The constructor receives password.toCharArray(). The input to derive is nevertheless a String.

### `The password material is not hard-coded on every production path reaching derive.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The direct callers supply preference values, generated values, or parameters from other methods. The supplied source does not establish the provenance of every production caller-supplied password.

### `The salt supplied to PBEKeySpec has randomized provenance on every reachable path.` — violated (the requirement does not hold)

Evidence IDs: CALL-003, SRC-001, SPEC-001. For an unknown username, login passes "0".repeat(48) to derive. Its byte representation is fixed, not random. This path computes a dummy verifier and then rejects the login; the evidence does not establish that either reported runtime observation used this path.

### `Newly created account salts originate from a random source.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, CALL-001, CALL-002, CALL-004, CALL-005, WEB-004. Initialization, account creation, and password reset call random(), which fills 24 bytes using SecureRandom before converting them to a hexadecimal String. derive converts that String to bytes.

### `Every previously persisted account salt was originally generated from a random source.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. Existing accounts are loaded from preferences, but the supplied evidence does not establish the origin of every value that may already be stored there.

### `The same PBEKeySpec is cleared after successful construction, including when secret generation throws.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The constructed spec is passed to generateSecret and clearPassword is invoked on that spec in a finally block.

### `The reviewed derive method does not use the password-only or three-argument PBEKeySpec constructors.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. Its sole PBEKeySpec construction has four arguments.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The salt supplied to PBEKeySpec has randomized provenance on every reachable path.**
  For an unknown username, login passes "0".repeat(48) to derive. Its byte representation is fixed, not random. This path computes a dummy verifier and then rejects the login; the evidence does not establish that either reported runtime observation used this path.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `False`

**Safe strategy:** Replace only the fixed salt used for nonexistent-user dummy derivation with a freshly generated salt. Continue using stored salts unchanged for account verification; do not change the persisted format or migrate existing verifiers.

- The reported call is a four-argument construction of javax.crypto.spec.PBEKeySpec, with salt as its second argument.
- The runtime monitor recorded two distinct salt-byte fingerprints across two reporting runs and did not observe an admitted producer for the tracked byte array.
- Both explored runs executed derive, random, and the WebAccessUsers initializer, but the supplied method-level trace does not tie a particular random invocation or initializer branch to a reported salt.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C1, C2, C3

**Strategy:** Replace only the fixed salt used for nonexistent-user dummy derivation with a freshly generated salt. Continue using stored salts unchanged for account verification; do not change the persisted format or migrate existing verifiers.

## External sources

- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/javax/crypto/spec/PBEKeySpec.html) — PBEKeySpec documents password-based key specification and its constructors and clearPassword method.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/PBEKeySpec.crysl) — The rule declares PBEKeySpec events and includes randomized[salt] and an iteration-count constraint.
- [official](https://docs.oracle.com/en/java/javase/17/security/java-cryptography-architecture-jca-reference-guide.html) — The guide illustrates generating salt with SecureRandom and describes retaining PBE parameters for decryption.
- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/security/SecureRandom.html) — SecureRandom.nextBytes fills an array with random bytes.
- [primary](https://datatracker.ietf.org/doc/html/rfc8018) — RFC 8018 defines PBKDF2 parameters including salt and iteration count, with optional key length and a PRF.
- [official](https://pages.nist.gov/800-63-4/sp800-63b.html) — NIST recommends retaining information that facilitates migration of password-verifier schemes and cost factors.
- [official](https://developer.android.com/reference/javax/crypto/spec/PBEKeySpec) — Android documents PBEKeySpec and its constructors from API level 1.
