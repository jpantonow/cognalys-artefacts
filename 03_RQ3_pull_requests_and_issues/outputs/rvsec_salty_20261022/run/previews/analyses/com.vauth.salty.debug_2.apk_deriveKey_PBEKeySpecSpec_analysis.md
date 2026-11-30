<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `deriveKey`

**Project:** `com.vauth.salty.debug_2.apk`  
**Class:** `com.vauth.salty.utils.HashUtils`  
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

the second argument was not observed to come from a randomized source

## Confirmed cause

The reported required-predicate violation is confirmed: the second argument to the four-argument javax.crypto.spec.PBEKeySpec construction is combinedSalt, assembled from BuildConfig.APP_SALT and userSalt rather than created from a randomized salt source (CLM-001, CLM-003, CLM-004, CLM-005). Separately, the same local PBEKeySpec is not cleared with clearPassword() after generateSecret(), violating the rule's terminal lifecycle requirement (CLM-005, CLM-008).

## Confirmed facts

- HashUtils.deriveKey constructs a four-argument PBEKeySpec using userSalt.toCharArray(), combinedSalt, ITERATION_COUNT, and KEY_LENGTH.
- ITERATION_COUNT is 600000 and KEY_LENGTH is 256 in HashUtils.
- combinedSalt is formed by concatenating bytes from BuildConfig.APP_SALT with bytes from userSalt.
- BuildConfig.APP_SALT is generated as a BuildConfig string field from APP_SALT or the fallback value Salty@AES-256 and is compiled into the application build.
- The PBEKeySpec CrySL contract requires randomized salt provenance, iterationCount of at least 10000, a non-String and non-hard-coded password, and a subsequent clearPassword() call.
- The reviewed source supplies the PBEKeySpec to SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256") and wraps the resulting encoded bytes in an AES SecretKeySpec.
- The runtime detector measurement observed two distinct byte-array fingerprints at the governed call over two runs; this establishes variation in those observed executions but does not establish the source expression or randomized provenance.
- The reviewed deriveKey method does not invoke clearPassword() on its local PBEKeySpec object.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether all invocations of public HashUtils.encode and HashUtils.decode enforce non-empty salt input outside the reviewed Compose UI path.
- Which installed security provider consumes PBKDF2WithHmacSHA256 at runtime and how that provider handles the supplied PBEKeySpec.
- Whether encrypted-message records persist a salt, algorithm identifier, KDF parameters, or version marker, and whether another implementation must reproduce the same derived key.
- Whether any deployment-specific external contract constrains changes to the protected-message representation.

## Predicate assessment

### `The governed key-specification construction uses the four-argument javax.crypto.spec.PBEKeySpec constructor.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. HashUtils imports javax.crypto.spec.PBEKeySpec and constructs PBEKeySpec with password, salt, iteration count, and key length arguments. The specification requires this constructor form.

### `The iteration count passed to the four-argument PBEKeySpec constructor is at least 10000.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The constructor receives ITERATION_COUNT, defined as the constant 600000.

### `The password argument passed to the four-argument PBEKeySpec constructor is a char[] rather than a java.lang.String.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The first constructor argument is userSalt.toCharArray(). The specification requires that the password argument not have java.lang.String type.

### `The password argument passed to the four-argument PBEKeySpec constructor is not hard-coded material.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SRC-002, CALL-001, CALL-002, SPEC-001. The password argument derives from the deriveKey method parameter userSalt, which is supplied by the salt parameters of encode and decode. The reviewed UI supplies those parameters from mutable key-input state rather than a literal.

### `The salt argument passed to the four-argument PBEKeySpec constructor has randomized provenance.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SRC-004, CONST-001, SPEC-001. The salt argument is combinedSalt. Its construction includes appSalt, which is made from BuildConfig.APP_SALT, a compiled application value. CONST-001 records this compiled-value flow into the PBEKeySpec salt argument. The reviewed source does not show the salt bytes being read back from processed data. Material built from compiled application values does not satisfy a randomized-material requirement.

### `The same PBEKeySpec instance is cleared with clearPassword() after construction.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, SUP-002. The local spec instance is constructed, supplied to factory.generateSecret(spec), and is not subsequently cleared. No clearPassword() invocation occurs in the complete reviewed HashUtils source, and the spec instance is local to deriveKey.

### `No password-only PBEKeySpec constructor is used in the reviewed construction path.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The sole reviewed PBEKeySpec construction has four arguments. The forbidden password-only constructor has one argument.

### `No fixed-size three-argument PBEKeySpec constructor is used in the reviewed construction path.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The sole reviewed PBEKeySpec construction has four arguments. The forbidden fixed-size constructor has three arguments.

### `The PBEKeySpec salt supplied at construction is non-empty on every reachable invocation.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-002, SRC-004, SPEC-001. The UI prevents its encode and decode buttons from invoking their ViewModel methods with blank key-input state, but the supplied source does not establish non-emptiness for every possible invocation of the public encode and decode methods or every build-time APP_SALT value.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The salt argument passed to the four-argument PBEKeySpec constructor has randomized provenance.**
  The salt argument is combinedSalt. Its construction includes appSalt, which is made from BuildConfig.APP_SALT, a compiled application value. CONST-001 records this compiled-value flow into the PBEKeySpec salt argument. The reviewed source does not show the salt bytes being read back from processed data. Material built from compiled application values does not satisfy a randomized-material requirement.

- **The same PBEKeySpec instance is cleared with clearPassword() after construction.**
  The local spec instance is constructed, supplied to factory.generateSecret(spec), and is not subsequently cleared. No clearPassword() invocation occurs in the complete reviewed HashUtils source, and the spec instance is local to deriveKey.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Use a fresh cryptographically random KDF salt for each newly encrypted record, serialize it in an unambiguous versioned ciphertext envelope, and have decryption select the KDF salt from that envelope. Preserve a legacy decoding path for the current IV-prefixed representation unless review establishes that no previously produced records or peers must remain compatible. Clear the local PBEKeySpec password copy after key derivation on all completion paths.

- HashUtils.deriveKey constructs a four-argument PBEKeySpec using userSalt.toCharArray(), combinedSalt, ITERATION_COUNT, and KEY_LENGTH.
- combinedSalt is formed by concatenating bytes from BuildConfig.APP_SALT with bytes from userSalt.
- BuildConfig.APP_SALT is generated as a BuildConfig string field from APP_SALT or the fallback value Salty@AES-256 and is compiled into the application build.
- The PBEKeySpec CrySL contract requires randomized salt provenance, iterationCount of at least 10000, a non-String and non-hard-coded password, and a subsequent clearPassword() call.
- The reviewed source supplies the PBEKeySpec to SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256") and wraps the resulting encoded bytes in an AES SecretKeySpec.
- The reviewed deriveKey method does not invoke clearPassword() on its local PBEKeySpec object.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-003, CLM-004, CLM-005, CLM-006, CLM-008

**Strategy:** Use a fresh cryptographically random KDF salt for each newly encrypted record, serialize it in an unambiguous versioned ciphertext envelope, and have decryption select the KDF salt from that envelope. Preserve a legacy decoding path for the current IV-prefixed representation unless review establishes that no previously produced records or peers must remain compatible. Clear the local PBEKeySpec password copy after key derivation on all completion paths.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/PBEKeySpec.html) — PBEKeySpec is a password-based-encryption key specification; its four-argument constructor takes password, salt, iteration count, and key length in that order; it supports clearing its internal password copy.
- [official](https://docs.oracle.com/javase/8/docs/api/javax/crypto/spec/PBEKeySpec.html) — The Java SE 8 reference also documents the four-argument PBEKeySpec constructor.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/SecureRandom.html) — SecureRandom is a cryptographically strong random-number generator and provides nextBytes(byte[]) to fill a byte array.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/SecretKeyFactory.html) — SecretKeyFactory converts between secret keys and key specifications, with supported specifications dependent on the provider.
- [primary](https://www.rfc-editor.org/rfc/rfc8018.html) — PKCS #5 recommends sufficiently random salts, describes random salt components, and defines PBKDF2/PBES2 parameter structures and use.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/PBEKeySpec.crysl) — The rule is scoped to javax.crypto.spec.PBEKeySpec, matches the four-parameter constructor and clearPassword event, and requires randomized[salt].
