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

The governed four-argument javax.crypto.spec.PBEKeySpec construction received an iteration count of 5000 in measured executions, while the applicable rule requires iterationCount >= 10000. [CLM-001, CLM-002, CLM-003]

## Confirmed facts

- The reviewed method constructs a four-argument javax.crypto.spec.PBEKeySpec using password, salt, iterations, and bytes * 8.
- The four-argument PBEKeySpec event is governed by a CrySL iteration-count requirement of at least 10000.
- The governed call received iteration count 5000 in the measured runs.
- The target method requests PBKDF2WithHmacSHA1 from SecretKeyFactory and returns the encoded generated secret.
- The derivation result is used as a stored app-lock verifier and is recomputed for comparison during access checks.
- The reviewed local PBEKeySpec instance is not cleared with clearPassword() in encodePbkdf2.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the salt supplied on every relevant execution satisfies CrySL randomized[salt].
- Whether all reachable password inputs are non-hard-coded under the CrySL predicate semantics.
- Whether the iteration count can differ from 5000 on other executions or deployments.
- Which provider services PBKDF2WithHmacSHA1 at runtime and how it interprets the requested derivation.
- Whether any external system or format outside the examined repository expects the existing derived-value parameters.
- Whether stored verifier records contain any explicit derivation-version or parameter marker.

## Predicate assessment

### `The constructed javax.crypto.spec.PBEKeySpec instance uses the required four-argument constructor.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. UtilFunctions imports javax.crypto.spec.PBEKeySpec and constructs it with password, salt, iterations, and bytes * 8, which is four arguments. The specification defines this as the accepted construction event.

### `The iteration count reaching the governed PBEKeySpec construction is at least 10000.` — violated (the requirement does not hold)

Evidence IDs: RUN-001, SPEC-001. A runtime measurement at the governed call recorded an iteration-count value of 5000, below the specification threshold of 10000.

### `The salt passed to the PBEKeySpec construction carries the specification's randomized[salt] predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The salt expression is getAppSalt().getBytes(). The examined source shows a SecureRandom-generated integer can be stored under PrefsUtil.RANDOM_SOURCE and later incorporated into the returned salt string, but it does not establish the CrySL randomized[salt] predicate for every value returned from encrypted preferences, including exception paths and pre-existing values.

### `The password argument passed to the PBEKeySpec construction is not a java.lang.String.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, CALL-001, SPEC-001. The constructor receives the char[] parameter password. Its resolved caller passes data.toCharArray(), rather than passing the String data directly.

### `The password argument passed to the PBEKeySpec construction is not hard-coded material.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, CALL-001, SPEC-001. The constructor receives a char[] derived from the appLockDataHash data parameter, but the supplied target and direct-caller evidence does not establish the origin of that parameter on every reachable invocation.

### `The PBEKeySpec instance is followed by clearPassword() after accepted construction.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The complete encodePbkdf2 method constructs the local PBEKeySpec, passes it to generateSecret, and returns without invoking clearPassword(). The specification requires clearPassword() after accepted four-argument construction.

### `The reviewed PBEKeySpec construction does not use either forbidden constructor overload.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The reviewed construction has four arguments. The specification identifies only the one-argument password-only and three-argument fixed-size overloads as forbidden.

### `The requested derived-key length passed to the four-argument PBEKeySpec constructor is positive.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, CALL-001, SPEC-001. The resolved caller passes bytes as 32, and encodePbkdf2 computes the requested bit length as bytes * 8, yielding 256.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The iteration count reaching the governed PBEKeySpec construction is at least 10000.**
  A runtime measurement at the governed call recorded an iteration-count value of 5000, below the specification threshold of 10000.

- **The PBEKeySpec instance is followed by clearPassword() after accepted construction.**
  The complete encodePbkdf2 method constructs the local PBEKeySpec, passes it to generateSecret, and returns without invoking clearPassword(). The specification requires clearPassword() after accepted four-argument construction.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Use a versioned verifier representation. Keep the existing PBKDF2WithHmacSHA1/5000-iteration derivation solely for checking unmarked legacy stored verifiers. For newly created verifiers, and after a successful legacy verification, derive with named compliant parameters using an iteration count of at least 10000, store a derivation marker with the new verifier, and use that marker to select the correct verification path. Update every identified app-lock verifier persistence and comparison path together; do not change the existing derivation in place. Clear each PBEKeySpec password after use, including on exceptional paths. This preserves known legacy records while ensuring new or migrated records use the compliant derivation.

- The reviewed method constructs a four-argument javax.crypto.spec.PBEKeySpec using password, salt, iterations, and bytes * 8.
- The four-argument PBEKeySpec event is governed by a CrySL iteration-count requirement of at least 10000.
- The governed call received iteration count 5000 in the measured runs.
- The derivation result is used as a stored app-lock verifier and is recomputed for comparison during access checks.
- The reviewed local PBEKeySpec instance is not cleared with clearPassword() in encodePbkdf2.
- The evidence does not establish a server, protocol, or other external consumer that requires the existing derived-value parameters.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-005, CLM-006, CLM-008

**Strategy:** Use a versioned verifier representation. Keep the existing PBKDF2WithHmacSHA1/5000-iteration derivation solely for checking unmarked legacy stored verifiers. For newly created verifiers, and after a successful legacy verification, derive with named compliant parameters using an iteration count of at least 10000, store a derivation marker with the new verifier, and use that marker to select the correct verification path. Update every identified app-lock verifier persistence and comparison path together; do not change the existing derivation in place. Clear each PBEKeySpec password after use, including on exceptional paths. This preserves known legacy records while ensuring new or migrated records use the compliant derivation.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/crypto/spec/PBEKeySpec.html) — The four-argument constructor's third parameter is `iterationCount`, which must be positive; `PBEKeySpec` does not document a 10,000 minimum. It documents `char[]` password handling, copying, and clearing behavior.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/SecretKeyFactory.html) — A `SecretKeyFactory` derives secret keys from key specifications, with algorithm/provider support determining whether a particular specification is accepted.
- [primary](https://www.rfc-editor.org/rfc/rfc8018.html) — PBKDF2 parameters include salt and iteration count, and PBES2 can convey the relevant derivation parameters to a decrypting party.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/PBEKeySpec.crysl) — The rule scopes itself to `javax.crypto.spec.PBEKeySpec`, declares `PBEKeySpec(password, salt, iterationCount, keyLength)` and `clearPassword()` events, and evaluates `iterationCount >= 10000` with additional declared predicates.
- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/javax/crypto/spec/PBEKeySpec.html) — The third constructor argument is iterationCount, the number of iterations used to derive the key.
