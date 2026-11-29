<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `encodePbkdf2`

**Project:** `app.michaelwuensch.bitbanana_79.apk`  
**Class:** `app.michaelwuensch.bitbanana.util.UtilFunctions`  
**Specification:** `PBEKeySpecSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `confirmed`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the third argument should be >= 10000

## Confirmed cause

The private encodePbkdf2 method constructs the governed four-argument PBEKeySpec, and its iterationCount argument receives RefConstants.NUM_HASH_ITERATIONS with the established value 5000. This violates the reported rule constraint requiring iterationCount >= 10000 (CLM-001, CLM-002, CLM-003).

## Confirmed facts

- UtilFunctions.encodePbkdf2 constructs a javax.crypto.spec.PBEKeySpec with four arguments: password, salt, iterations, and bytes * 8.
- The iteration count reaching the reviewed PBEKeySpec construction through appLockDataHash is 5000.
- The CrySL PBEKeySpec requirement for the four-argument construction includes an iteration count of at least 10000 and a later clearPassword call.
- The reviewed code obtains a SecretKeyFactory using the PBKDF2WithHmacSHA1 algorithm string and derives bytes with generateSecret(spec).getEncoded().
- The derived value is persisted in encrypted preferences for app-lock password, PIN, emergency-password, and emergency-PIN verifier keys.
- Supplied app-lock entry code recomputes the derived value from entered credentials and compares it with persisted verifier values.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether every relevant stored RANDOM_SOURCE value was produced by the SecureRandom initialization path and satisfies the CrySL randomized[salt] predicate.
- Whether every reachable appLockDataHash caller supplies non-hard-coded credential material under the CrySL predicate semantics.
- Which cryptographic provider implements the selected PBKDF2WithHmacSHA1 SecretKeyFactory at runtime.
- Whether an external server, protocol, backup format, or other application depends on the current verifier derivation parameters.

## Predicate assessment

### `The reviewed PBEKeySpec construction resolves to the four-argument javax.crypto.spec.PBEKeySpec constructor.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. UtilFunctions imports javax.crypto.spec.PBEKeySpec and constructs it with password, salt, iterations, and bytes * 8.

### `The iteration count passed to the reviewed four-argument PBEKeySpec construction is at least 10000.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SUP-001, SPEC-001. The only call to the private encodePbkdf2 method passes RefConstants.NUM_HASH_ITERATIONS as iterations, and that constant is 5000. Therefore the construction receives 5000, below the CrySL floor of 10000.

### `The password argument at the reviewed PBEKeySpec construction is not a java.lang.String.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The constructor receives the char[] parameter password. Its immediate producer in appLockDataHash is data.toCharArray(), rather than a String object.

### `The password material passed to the reviewed PBEKeySpec construction has a non-hard-coded origin on all relevant paths.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-002, SRC-004, SRC-005, SRC-007, SPEC-001. The target receives a char[] derived from the String parameter of appLockDataHash, and supplied app-lock paths show UI-entered passwords and PINs. However, the supplied evidence does not establish complete value origins for every reachable appLockDataHash invocation or the CrySL notHardCoded predicate semantics.

### `The salt passed to the reviewed PBEKeySpec construction has the required randomized provenance.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. getAppSalt conditionally creates a stored RANDOM_SOURCE value with SecureRandom.nextInt() and constructs a salt string from the stored value. The supplied source does not establish the provenance of every pre-existing stored RANDOM_SOURCE value, successful execution of initialization and retrieval, or satisfaction of CrySL's randomized[salt] predicate.

### `The key-length argument passed to the reviewed PBEKeySpec construction is positive.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The private encodePbkdf2 method is called with bytes equal to 32, and the construction passes bytes * 8, yielding 256.

### `A clearPassword call on the reviewed PBEKeySpec instance follows its four-argument construction.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The locally scoped spec instance is constructed, passed to generateSecret, and the method returns without invoking spec.clearPassword(). The required CrySL lifecycle is construct4 followed by clearPassword().

### `The reviewed construction uses neither the password-only nor the three-argument fixed-size forbidden PBEKeySpec constructor.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The sole PBEKeySpec construction in the complete reviewed target source has four arguments: password, salt, iterations, and bytes * 8.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The iteration count passed to the reviewed four-argument PBEKeySpec construction is at least 10000.**
  The only call to the private encodePbkdf2 method passes RefConstants.NUM_HASH_ITERATIONS as iterations, and that constant is 5000. Therefore the construction receives 5000, below the CrySL floor of 10000.

- **A clearPassword call on the reviewed PBEKeySpec instance follows its four-argument construction.**
  The locally scoped spec instance is constructed, passed to generateSecret, and the method returns without invoking spec.clearPassword(). The required CrySL lifecycle is construct4 followed by clearPassword().

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Use a versioned, self-describing app-lock verifier representation. New verifiers must use named, non-caller-controlled PBKDF2 settings with an iteration constant of at least 100000. Retain the PBKDF2WithHmacSHA1/5000 derivation exclusively as a legacy verification path: after a successful legacy verification, recompute from the same entered credential using the new settings and rewrite the verifier with its version or parameters marker. New verifier checks select parameters from that marker. Also clear the locally constructed PBEKeySpec after derivation without changing the derived bytes returned to callers.

- UtilFunctions.encodePbkdf2 constructs a javax.crypto.spec.PBEKeySpec with four arguments: password, salt, iterations, and bytes * 8.
- The iteration count reaching the reviewed PBEKeySpec construction through appLockDataHash is 5000.
- The CrySL PBEKeySpec requirement for the four-argument construction includes an iteration count of at least 10000 and a later clearPassword call.
- The reviewed code obtains a SecretKeyFactory using the PBKDF2WithHmacSHA1 algorithm string and derives bytes with generateSecret(spec).getEncoded().
- The derived value is persisted in encrypted preferences for app-lock password, PIN, emergency-password, and emergency-PIN verifier keys.
- Supplied app-lock entry code recomputes the derived value from entered credentials and compares it with persisted verifier values.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005, CLM-006

**Strategy:** Use a versioned, self-describing app-lock verifier representation. New verifiers must use named, non-caller-controlled PBKDF2 settings with an iteration constant of at least 100000. Retain the PBKDF2WithHmacSHA1/5000 derivation exclusively as a legacy verification path: after a successful legacy verification, recompute from the same entered credential using the new settings and rewrite the verifier with its version or parameters marker. New verifier checks select parameters from that marker. Also clear the locally constructed PBEKeySpec after derivation without changing the derived bytes returned to callers.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/crypto/spec/PBEKeySpec.html) — The four-argument constructor's third parameter is `iterationCount`, which must be positive; `PBEKeySpec` does not document a 10,000 minimum. It documents `char[]` password handling, copying, and clearing behavior.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/SecretKeyFactory.html) — A `SecretKeyFactory` derives secret keys from key specifications, with algorithm/provider support determining whether a particular specification is accepted.
- [primary](https://www.rfc-editor.org/rfc/rfc8018.html) — PBKDF2 parameters include salt and iteration count, and PBES2 can convey the relevant derivation parameters to a decrypting party.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/PBEKeySpec.crysl) — The rule scopes itself to `javax.crypto.spec.PBEKeySpec`, declares `PBEKeySpec(password, salt, iterationCount, keyLength)` and `clearPassword()` events, and evaluates `iterationCount >= 10000` with additional declared predicates.
- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/javax/crypto/spec/PBEKeySpec.html) — The third constructor argument is iterationCount, the number of iterations used to derive the key.
