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

On the unmatched-login path, a fixed 48-character zero string is converted to bytes and passed as the PBEKeySpec salt, violating the randomized-salt predicate. This path was not responsible for either observed report; their individual salt origins remain unresolved. [SRC-001, CALL-003, SPEC-001, C2]

## Confirmed facts

- The runtime monitor reported the salt at the constructor in two runs and measured two distinct fingerprints; it did not log the byte values.
- Neither reporting exploration executed login. Both executed WebAccessUsers initialization, derive and random.
- The fixed fallback salt is used only when no account matches, and the subsequent null-user condition rejects that login before comparing against a stored hash.
- The monitor's not-observed label alone does not establish that the reported runtime salt was constant or identify its source expression.

## Unsupported hypotheses

- Within the enumerated direct callers, the observed method coverage is consistent with an initialization call using a newly generated random-derived salt; it does not identify which initialization call produced a reported value.

## Missing evidence

- What is the provenance of salts in any pre-existing accounts_v2 data that was not produced by the currently shown account-creation paths?
- Which initializer call produced each reported runtime salt? The supplied method coverage does not identify the individual invocation.

## Predicate assessment

### `The four-argument PBEKeySpec constructor is used.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The imported javax.crypto.spec.PBEKeySpec is constructed with password characters, salt bytes, 210000 iterations and a 256-bit requested key length.

### `The iteration count is at least 10000.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The constructor receives the literal 210000.

### `The constructor's password argument is not a String.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The argument is the char array returned by password.toCharArray(). The original method parameter is nevertheless a String.

### `The password material on application paths is not hard-coded.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, TEST-001, TEST-002, SPEC-001. Application inputs include caller-provided strings and values read from preferences; their complete upstream provenance is not supplied. Instrumentation tests separately pass test-only literal passwords.

### `The salt used for a login with no matching user originates from randomized material.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, CALL-003, SPEC-001, SUP-001. When user is null, login passes "0".repeat(48), which derive converts to bytes. This fixed fallback is used before login returns 401; it is not a stored account's salt. The two reported explorations did not execute login, so this branch is not attributed to those observations.

### `Salts generated for account initialization, addition and password reset originate from randomized material.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, CALL-001, CALL-002, CALL-004, CALL-005, WEB-004. Those paths call random(), which fills 24 bytes with SecureRandom.nextBytes, encodes them as hex, and passes that string to derive. The constructor receives a newly encoded byte array, not the original filled array.

### `Every previously persisted account salt used for login originated from randomized material.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, CALL-003, SPEC-001. Login reads the account's salt from the loaded account data. The source shows how current creation paths generate and persist salts, but does not establish the origin of every pre-existing accounts_v2 value.

### `clearPassword is called on the constructed PBEKeySpec after construction.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The same spec is cleared in a finally block after the key factory operation, including when that operation throws. This establishes the call sequence separately from the constructor's argument predicates.

### `The reviewed construction does not use either forbidden one-argument or three-argument overload.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The construction in derive has four arguments.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The salt used for a login with no matching user originates from randomized material.**
  When user is null, login passes "0".repeat(48), which derive converts to bytes. This fixed fallback is used before login returns 401; it is not a stored account's salt. The two reported explorations did not execute login, so this branch is not attributed to those observations.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `False`

**Safe strategy:** Generate a fresh random salt only for the unmatched-login dummy derivation. Continue using each stored account salt unchanged for verification; no stored-format migration is needed.

- The runtime monitor reported the salt at the constructor in two runs and measured two distinct fingerprints; it did not log the byte values.
- Neither reporting exploration executed login. Both executed WebAccessUsers initialization, derive and random.
- Within the enumerated direct callers, the observed method coverage is consistent with an initialization call using a newly generated random-derived salt; it does not identify which initialization call produced a reported value.
- The fixed fallback salt is used only when no account matches, and the subsequent null-user condition rejects that login before comparing against a stored hash.
- The monitor's not-observed label alone does not establish that the reported runtime salt was constant or identify its source expression.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C1, C2, C3, C4, C5

**Strategy:** Generate a fresh random salt only for the unmatched-login dummy derivation. Continue using each stored account salt unchanged for verification; no stored-format migration is needed.

## External sources

- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/javax/crypto/spec/PBEKeySpec.html) — PBEKeySpec documents password-based key specification and its constructors and clearPassword method.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/PBEKeySpec.crysl) — The rule declares PBEKeySpec events and includes randomized[salt] and an iteration-count constraint.
- [official](https://docs.oracle.com/en/java/javase/17/security/java-cryptography-architecture-jca-reference-guide.html) — The guide illustrates generating salt with SecureRandom and describes retaining PBE parameters for decryption.
- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/security/SecureRandom.html) — SecureRandom.nextBytes fills an array with random bytes.
- [primary](https://datatracker.ietf.org/doc/html/rfc8018) — RFC 8018 defines PBKDF2 parameters including salt and iteration count, with optional key length and a PRF.
- [official](https://pages.nist.gov/800-63-4/sp800-63b.html) — NIST recommends retaining information that facilitates migration of password-verifier schemes and cost factors.
- [official](https://developer.android.com/reference/javax/crypto/spec/PBEKeySpec) — Android documents PBEKeySpec and its constructors from API level 1.
