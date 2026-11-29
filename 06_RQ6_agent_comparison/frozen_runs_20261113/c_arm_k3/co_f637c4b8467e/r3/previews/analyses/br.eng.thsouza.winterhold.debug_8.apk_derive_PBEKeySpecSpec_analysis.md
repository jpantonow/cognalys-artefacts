<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `derive`

**Project:** `br.eng.thsouza.winterhold.debug_8.apk`  
**Class:** `br.eng.thsouza.winterhold.WebAccessUsers$Companion`  
**Specification:** `PBEKeySpecSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `INCOMPLETE_MULTI_FILE_SCOPE`

## Interpretation

The analysis JSON is valid and the cause may be confirmed, but one or more generation-blocking local code relations were not resolved. External backend or deployed-client uncertainty alone should be recorded as a publication blocker for review-only work.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `non_security`
- **Scope:** `incomplete`
- **Generation:** `supported_for_review`
- **Publication:** `eligible_after_validation`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the second argument was not observed to come from a randomized source

## Confirmed cause

The four-argument PBEKeySpec receives salt.toByteArray(); on the unknown-user login path that salt derives from a fixed literal, violating the rule's randomized-salt predicate. This source-confirmed path is distinct from the two reported runtime samples, which did not execute login. [C1, C2, C3; SRC-001, CALL-003, SPEC-001]

## Confirmed facts

- The reported constructor is javax.crypto.spec.PBEKeySpec with four arguments; its second argument is salt.toByteArray().
- The runtime monitor reported the call in two runs and measured two distinct salt-byte fingerprints; it did not record an admitted producer for those byte arrays.
- Neither exploration run executed WebAccessUsers.login, so the source-level fallback finding does not explain those observed login executions.
- The selected key-factory algorithm is PBKDF2WithHmacSHA256; the source does not explicitly select a provider.
- The instrumentation test source supplies fixed test passwords to account operations; it is evidence of test inputs, not proof of a hard-coded production password.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which exact source call and salt expression produced each of the two reported runtime samples?
- What are the origins of salts in any existing accounts_v2 records beyond the newly generated records shown in the source?
- What password sources reach add, resetPassword and login in production?

## Predicate assessment

### `PBEKeySpec is constructed with the required four arguments.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The imported javax.crypto.spec.PBEKeySpec constructor receives password characters, salt bytes, 210000 and 256.

### `The iteration count is at least 10000.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The constructor receives 210000.

### `Every salt passed to PBEKeySpec has randomized provenance.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, CALL-003, SPEC-001. For a login whose username is not found, the code passes bytes derived from the fixed literal "0" repeated 48 times. The derived result is discarded when the absent user is rejected; the evidence does not establish a stored verifier using that fallback salt.

### `New account and reset salts originate from a random source.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, CALL-001, CALL-002, CALL-004, CALL-005, WEB-004. The initialization, add and reset paths call random(), which fills 24 bytes with SecureRandom.nextBytes and hex-encodes them before derive converts the string to bytes.

### `Every salt loaded from an existing accounts_v2 record has randomized provenance.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The source reloads the salt string from preferences and also shows how newly generated salts are persisted, but it does not establish the origin of every possible existing record.

### `The password argument passed to PBEKeySpec is not a String.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The argument is the char array returned by password.toCharArray(); the source password parameter itself is a String.

### `Production passwords passed to the constructor are not hard-coded.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, TEST-002, SUP-003, SPEC-001. The reviewed method receives a String parameter; its callers include account-operation parameters and values read from preferences. The supplied production caller evidence does not establish the provenance of all such inputs. Instrumentation tests use fixed test passwords, which alone do not establish a production defect.

### `The same successfully constructed PBEKeySpec is cleared after use.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. generateSecret(spec) runs inside a try whose finally calls spec.clearPassword(), including when the body throws.

### `The reviewed method uses neither the one-argument nor the three-argument PBEKeySpec constructor.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The complete reviewed method contains only the four-argument construction.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **Every salt passed to PBEKeySpec has randomized provenance.**
  For a login whose username is not found, the code passes bytes derived from the fixed literal "0" repeated 48 times. The derived result is discarded when the absent user is rejected; the evidence does not establish a stored verifier using that fallback salt.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `False`

**Safe strategy:** Randomize only the dummy salt used for an unknown username. Preserve the existing salt encoding, stored verifiers, and verification of existing accounts.

- The reported constructor is javax.crypto.spec.PBEKeySpec with four arguments; its second argument is salt.toByteArray().
- The runtime monitor reported the call in two runs and measured two distinct salt-byte fingerprints; it did not record an admitted producer for those byte arrays.
- Neither exploration run executed WebAccessUsers.login, so the source-level fallback finding does not explain those observed login executions.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C1, C2, C3

**Strategy:** Randomize only the dummy salt used for an unknown username. Preserve the existing salt encoding, stored verifiers, and verification of existing accounts.

## External sources

- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/javax/crypto/spec/PBEKeySpec.html) — PBEKeySpec documents password-based key specification and its constructors and clearPassword method.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/PBEKeySpec.crysl) — The rule declares PBEKeySpec events and includes randomized[salt] and an iteration-count constraint.
- [official](https://docs.oracle.com/en/java/javase/17/security/java-cryptography-architecture-jca-reference-guide.html) — The guide illustrates generating salt with SecureRandom and describes retaining PBE parameters for decryption.
- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/security/SecureRandom.html) — SecureRandom.nextBytes fills an array with random bytes.
- [primary](https://datatracker.ietf.org/doc/html/rfc8018) — RFC 8018 defines PBKDF2 parameters including salt and iteration count, with optional key length and a PRF.
- [official](https://pages.nist.gov/800-63-4/sp800-63b.html) — NIST recommends retaining information that facilitates migration of password-verifier schemes and cost factors.
- [official](https://developer.android.com/reference/javax/crypto/spec/PBEKeySpec) — Android documents PBEKeySpec and its constructors from API level 1.
