<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `encryptKey`

**Project:** `org.thosp.yourlocalweather.debug_213.apk`  
**Class:** `org.thosp.yourlocalweather.settings.fragments.GeneralPreferenceFragment`  
**Specification:** `SecretKeyFactorySpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of PBKDF2WithHmacSHA512,PBKDF2WithHmacSHA384,PBKDF2WithHmacSHA256,PBKDF2WithHmacSHA224,PBEWithHmacSHA512AndAES_128,PBEWithHmacSHA384AndAES_128,PBEWithHmacSHA224AndAES_128,PBEWithHmacSHA256AndAES_128,PBEWithHmacSHA224AndAES_256,PBEWithHmacSHA256AndAES_256,PBEWithHmacSHA384AndAES_256,PBEWithHmacSHA512AndAES_256 but found PBKDF2WithHmacSHA1

## Confirmed cause

SecretKeyFactory.getInstance receives PBKDF2WithHmacSHA1, which is absent from the reported constraint's allowlist. The same value was observed at the call. [C1, C2, C3; SRC-001, SPEC-001, RUN-001]

## Confirmed facts

- The reviewed call is to javax.crypto.SecretKeyFactory.getInstance with the literal PBKDF2WithHmacSHA1.
- The applicable rule excludes PBKDF2WithHmacSHA1 and does not constrain the PBEKeySpec salt, iteration count, or requested key length.
- The runtime measurement records PBKDF2WithHmacSHA1 at the governed call in one run; it does not establish that factory acquisition or key generation completed normally.
- The source creates a fresh salt for each execution reaching that code, but returns only the derived hash's hexadecimal representation, not the salt.

## Unsupported hypotheses

None reported.

## Missing evidence

- Does the constructed PBEKeySpec satisfy the required speccedKey predicate?
- What consumes the persisted initial token, and does any external system compute or expect the same value?
- Which provider was selected and did the factory and key-generation calls complete normally in the measured run?

## Predicate assessment

### `The SecretKeyFactory algorithm is a member of the rule's allowlist.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source passes PBKDF2WithHmacSHA1, which is absent from the allowlist; the same value was measured at the governed call in one run.

### `Factory acquisition precedes key generation on the same factory.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The one-argument getInstance result is assigned to factory, which is then used for generateSecret.

### `The key specification passed to generateSecret carries speccedKey[spec, _].` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The argument is a constructed PBEKeySpec, but the supplied rule does not define the required predicate or establish its producer.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Use an allowlisted PBKDF2 algorithm while retaining the existing salt generation, iteration count, key length and hexadecimal output format. No verifier or encrypted-data consumer was identified in the examined scope, so the conditional verify-then-migrate strategy is not established as applicable.

- The reviewed call is to javax.crypto.SecretKeyFactory.getInstance with the literal PBKDF2WithHmacSHA1.
- The applicable rule excludes PBKDF2WithHmacSHA1 and does not constrain the PBEKeySpec salt, iteration count, or requested key length.
- The runtime measurement records PBKDF2WithHmacSHA1 at the governed call in one run; it does not establish that factory acquisition or key generation completed normally.
- The source creates a fresh salt for each execution reaching that code, but returns only the derived hash's hexadecimal representation, not the salt.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C3, C4

**Strategy:** Use an allowlisted PBKDF2 algorithm while retaining the existing salt generation, iteration count, key length and hexadecimal output format. No verifier or encrypted-data consumer was identified in the examined scope, so the conditional verify-then-migrate strategy is not established as applicable.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/SecretKeyFactory.html) — SecretKeyFactory operates on secret keys and obtains instances by algorithm name.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html#secretkeyfactory-algorithms) — Java standard algorithm names are case-insensitive.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/PBEKeySpec.html) — PBEKeySpec can represent a password, salt, iteration count, and key length, and provides clearPassword().
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SecretKeyFactory.crysl) — The rule declares SecretKeyFactory events and an explicit algorithm allowlist excluding PBKDF2WithHmacSHA1.
- [primary](https://www.rfc-editor.org/rfc/rfc8018) — PBKDF2 parameters include salt, iteration count, optional key length, and PRF; the ASN.1 default PRF is HMAC-SHA-1.
- [official](https://docs.oracle.com/en/java/javase/11/security/java-cryptography-architecture-jca-reference-guide.html) — PBE decryption must use the parameters used for encryption.
- [official](https://pages.nist.gov/800-63-4/sp800-63b.html) — Store a reference to the password-hashing scheme and cost factor to facilitate migration.
- [official](https://docs.oracle.com/javase/8/docs/technotes/guides/security/SunProviders.html) — JDK 8 SunJCE lists PBKDF2WithHmacSHA1 and the four rule-allowed PBKDF2 SHA-2 names.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/crypto/SecretKeyFactory.html) — Java SE 26 requires PBKDF2WithHmacSHA256 and the two SHA-256 PBE/AES names identified in the API documentation.
