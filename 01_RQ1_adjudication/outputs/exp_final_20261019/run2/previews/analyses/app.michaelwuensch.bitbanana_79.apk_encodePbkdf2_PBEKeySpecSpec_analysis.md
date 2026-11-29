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

The resolved four-argument javax.crypto.spec.PBEKeySpec construction receives an iteration-count value of 5000 at execution, below the rule's required minimum of 10000.

## Confirmed facts

- UtilFunctions.encodePbkdf2 constructs a javax.crypto.spec.PBEKeySpec with password, salt, iterations, and bytes * 8.
- The PBEKeySpec specification requires iterationCount >= 10000 for its accepted four-argument construction event; this is a CrySL rule threshold rather than a documented Java API minimum.
- A runtime execution reaching the reviewed governed call used iteration count 5000, which is below the CrySL threshold.
- The reviewed method does not invoke clearPassword() on its locally constructed PBEKeySpec before returning.
- The reviewed method selects SecretKeyFactory algorithm PBKDF2WithHmacSHA1 and generates an encoded secret from the constructed PBEKeySpec.
- The source establishes a SecureRandom-based normal path contributing to salt material, but it does not establish that every salt reaching the constructor satisfies the specification's randomized[salt] predicate.
- The output derived from appLockDataHash is used for persisted password/PIN hash values and for comparisons during access-data checks.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the salt supplied on every relevant execution has recognized randomized[salt] provenance under the applicable CrySL/detector semantics.
- Whether every value that can reach appLockDataHash satisfies notHardCoded[password] under the applicable CrySL/detector semantics.
- Whether the effective iteration count can vary on executions other than the two measured runs.
- Whether any persisted password/PIN representation, protocol, remote service, or external format requires a particular iteration count or defines compatibility behavior for changed derivation parameters.
- Which provider implements the selected PBKDF2WithHmacSHA1 SecretKeyFactory at runtime.

## Predicate assessment

### `The reviewed construction resolves to the four-argument javax.crypto.spec.PBEKeySpec constructor.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. UtilFunctions imports javax.crypto.spec.PBEKeySpec and constructs it with password, salt, iterations, and bytes * 8. The specification defines this as construct4 when the type resolves to javax.crypto.spec.PBEKeySpec.

### `The iteration count reaching the reviewed PBEKeySpec construction is at least 10000.` — violated (the requirement does not hold)

Evidence IDs: RUN-001, SRC-001, SPEC-001. Runtime measurement at UtilFunctions.java:93 recorded an iteration-count value of 5000 at the governed call, below the specification floor of 10000.

### `The password argument to the reviewed PBEKeySpec construction is not a java.lang.String.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, CALL-001, SPEC-001. The constructor argument is the char[] parameter password. Its only local producer is data.toCharArray() in appLockDataHash, and encodePbkdf2 declares password as char[].

### `The password argument to the reviewed PBEKeySpec construction is not hard-coded material under the specification's notHardCoded predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source shows the password argument comes from an appLockDataHash input through toCharArray(), but the supplied evidence does not define the predicate's data-flow semantics or establish provenance for every value that can reach that public helper.

### `The salt argument to the reviewed PBEKeySpec construction carries the specification's randomized[salt] predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, RUN-001, SPEC-001. The source has a normal-path SecureRandom-derived preference value that contributes to getAppSalt(), and the measured byte-material fingerprint varied across two runs. However, the specification does not define recognition semantics for randomized[salt], and the supplied source does not establish this predicate for all paths reaching the constructor.

### `The reviewed PBEKeySpec instance is followed by clearPassword() after construction.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The local spec instance is constructed, supplied to SecretKeyFactory.generateSecret(spec), and the method returns without any clearPassword() invocation. The specification requires clearPassword() after accepted construct4.

### `The reviewed PBEKeySpec construction does not use either forbidden constructor signature.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The construction has four arguments. The specification identifies only the one-argument password-only and three-argument fixed-size constructors as forbidden signatures.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The iteration count reaching the reviewed PBEKeySpec construction is at least 10000.**
  Runtime measurement at UtilFunctions.java:93 recorded an iteration-count value of 5000 at the governed call, below the specification floor of 10000.

- **The reviewed PBEKeySpec instance is followed by clearPassword() after construction.**
  The local spec instance is constructed, supplied to SecretKeyFactory.generateSecret(spec), and the method returns without any clearPassword() invocation. The specification requires clearPassword() after accepted construct4.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Raise the PBEKeySpec iteration count to at least 10000 for newly written derivations and clear the local PBEKeySpec only after key derivation has consumed it. Preserve verification of existing persisted password/PIN hashes through the compatibility behavior selected during review; do not silently invalidate existing access data.

- UtilFunctions.encodePbkdf2 constructs a javax.crypto.spec.PBEKeySpec with password, salt, iterations, and bytes * 8.
- The PBEKeySpec specification requires iterationCount >= 10000 for its accepted four-argument construction event; this is a CrySL rule threshold rather than a documented Java API minimum.
- A runtime execution reaching the reviewed governed call used iteration count 5000, which is below the CrySL threshold.
- The reviewed method does not invoke clearPassword() on its locally constructed PBEKeySpec before returning.
- The output derived from appLockDataHash is used for persisted password/PIN hash values and for comparisons during access-data checks.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-007

**Strategy:** Raise the PBEKeySpec iteration count to at least 10000 for newly written derivations and clear the local PBEKeySpec only after key derivation has consumed it. Preserve verification of existing persisted password/PIN hashes through the compatibility behavior selected during review; do not silently invalidate existing access data.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/crypto/spec/PBEKeySpec.html) — The four-argument constructor's third parameter is `iterationCount`, which must be positive; `PBEKeySpec` does not document a 10,000 minimum. It documents `char[]` password handling, copying, and clearing behavior.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/SecretKeyFactory.html) — A `SecretKeyFactory` derives secret keys from key specifications, with algorithm/provider support determining whether a particular specification is accepted.
- [primary](https://www.rfc-editor.org/rfc/rfc8018.html) — PBKDF2 parameters include salt and iteration count, and PBES2 can convey the relevant derivation parameters to a decrypting party.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/PBEKeySpec.crysl) — The rule scopes itself to `javax.crypto.spec.PBEKeySpec`, declares `PBEKeySpec(password, salt, iterationCount, keyLength)` and `clearPassword()` events, and evaluates `iterationCount >= 10000` with additional declared predicates.
- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/javax/crypto/spec/PBEKeySpec.html) — The third constructor argument is iterationCount, the number of iterations used to derive the key.
