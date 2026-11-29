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

The missing-user path supplies a fixed 48-character zero fallback, converted to bytes, to the four-argument PBEKeySpec constructor. That path violates the randomized-salt predicate, although the supplied runtime reports cannot be bound to it. [C1, C2, C3, SRC-001, CALL-003, SPEC-001]

## Confirmed facts

- The reviewed constructor is javax.crypto.spec.PBEKeySpec with four arguments; the reported second argument is salt.toByteArray().
- The runtime monitor reported the call in two runs and measured two distinct salt-byte fingerprints; it did not identify the source expression for either value.
- The fixed fallback salt is used before rejecting a login for which no account was found; it is not persisted by that path.
- The supplied source shows PBKDF2WithHmacSHA256 as the requested SecretKeyFactory algorithm, but does not identify the selected provider.
- The supplied caller enumeration lists five derive call sites, all in WebAccessUsers.kt.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which caller and salt-producing expression supplied the constructor argument in each of the two reported runs?
- What are the origins of any accounts_v2 salts already present before the examined creation and reset paths?
- What is the origin of every production password supplied through parameters or previously stored preferences?

## Predicate assessment

### `The salt supplied to each PBEKeySpec construction originates from randomized material or is the previously stored salt for the verifier being checked.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, CALL-003, SPEC-001. The missing-user login path passes 48 repetitions of the literal "0" through salt.toByteArray(). That fixed fallback is neither randomized nor a stored verifier salt. The derived value is discarded when the null user is rejected. This source-level path does not establish that it produced either reported runtime measurement.

### `New account and password-reset salts originate from randomized material.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, CALL-001, CALL-002, CALL-004, CALL-005, WEB-004. These paths call random(), which fills 24 bytes with SecureRandom and encodes them as hexadecimal; derive converts that string to bytes.

### `Every previously saved account salt was originally generated from randomized material.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The source reads saved salt strings from accounts_v2 without establishing the provenance of every value that may already be stored there.

### `PBEKeySpec is constructed with four arguments.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The resolved constructor receives a character array, salt bytes, 210000 iterations and key length 256.

### `The iteration count is at least 10000.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The constructor receives 210000.

### `The constructor's password argument is a character array rather than a String.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The direct argument is password.toCharArray(); the derive parameter from which it is made is itself a String.

### `Password material used by application derivations is not hard-coded.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, TEST-001, TEST-002, SPEC-001. Production call sites receive passwords from parameters or preferences, or generate an initial password, but the supplied scope does not establish the origin of every parameter or stored value. Instrumentation tests separately supply literal test passwords.

### `After successful construction, clearPassword is called on the same PBEKeySpec on normal and exceptional exits from the derivation.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The spec is constructed before the try block, and its clearPassword call is in finally.

### `The reviewed method does not invoke the password-only or three-argument PBEKeySpec constructors.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. Its only PBEKeySpec construction has four arguments.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The salt supplied to each PBEKeySpec construction originates from randomized material or is the previously stored salt for the verifier being checked.**
  The missing-user login path passes 48 repetitions of the literal "0" through salt.toByteArray(). That fixed fallback is neither randomized nor a stored verifier salt. The derived value is discarded when the null user is rejected. This source-level path does not establish that it produced either reported runtime measurement.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `False`

**Safe strategy:** Generate a fresh SecureRandom-backed fallback salt only when no user exists. Keep stored salts and the existing verifier format unchanged.

- The reviewed constructor is javax.crypto.spec.PBEKeySpec with four arguments; the reported second argument is salt.toByteArray().
- The runtime monitor reported the call in two runs and measured two distinct salt-byte fingerprints; it did not identify the source expression for either value.
- The fixed fallback salt is used before rejecting a login for which no account was found; it is not persisted by that path.
- The supplied caller enumeration lists five derive call sites, all in WebAccessUsers.kt.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C1, C2, C3, C5

**Strategy:** Generate a fresh SecureRandom-backed fallback salt only when no user exists. Keep stored salts and the existing verifier format unchanged.

## External sources

- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/javax/crypto/spec/PBEKeySpec.html) — PBEKeySpec documents password-based key specification and its constructors and clearPassword method.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/PBEKeySpec.crysl) — The rule declares PBEKeySpec events and includes randomized[salt] and an iteration-count constraint.
- [official](https://docs.oracle.com/en/java/javase/17/security/java-cryptography-architecture-jca-reference-guide.html) — The guide illustrates generating salt with SecureRandom and describes retaining PBE parameters for decryption.
- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/security/SecureRandom.html) — SecureRandom.nextBytes fills an array with random bytes.
- [primary](https://datatracker.ietf.org/doc/html/rfc8018) — RFC 8018 defines PBKDF2 parameters including salt and iteration count, with optional key length and a PRF.
- [official](https://pages.nist.gov/800-63-4/sp800-63b.html) — NIST recommends retaining information that facilitates migration of password-verifier schemes and cost factors.
- [official](https://developer.android.com/reference/javax/crypto/spec/PBEKeySpec) — Android documents PBEKeySpec and its constructors from API level 1.
