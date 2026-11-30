<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `encryptKey`

**Project:** `org.thosp.yourlocalweather.debug_213.apk`  
**Class:** `org.thosp.yourlocalweather.settings.fragments.GeneralPreferenceFragment`  
**Specification:** `SecretKeyFactorySpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_FINDING_NO_SAFE_FIX`

## Interpretation

The detector violation was confirmed, but the available evidence does not support a safe automatic code change. This is not classified as a false positive.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of PBKDF2WithHmacSHA512,PBKDF2WithHmacSHA384,PBKDF2WithHmacSHA256,PBKDF2WithHmacSHA224,PBEWithHmacSHA512AndAES_128,PBEWithHmacSHA384AndAES_128,PBEWithHmacSHA224AndAES_128,PBEWithHmacSHA256AndAES_128,PBEWithHmacSHA224AndAES_256,PBEWithHmacSHA256AndAES_256,PBEWithHmacSHA384AndAES_256,PBEWithHmacSHA512AndAES_256 but found PBKDF2WithHmacSHA1

## Confirmed cause

SecretKeyFactory.getInstance receives PBKDF2WithHmacSHA1, which is outside the rule’s explicit allowlist; the value was also observed at the governed call. [C1, C2, C3; SRC-001, RUN-001, SPEC-001]

## Confirmed facts

- The target source calls javax.crypto.SecretKeyFactory.getInstance with the literal PBKDF2WithHmacSHA1.
- The runtime measurement recorded PBKDF2WithHmacSHA1 at the governed call in one run; it does not establish that factory acquisition or secret generation returned normally.
- The rule excludes PBKDF2WithHmacSHA1 from its explicit algorithm allowlist and does not constrain PBEKeySpec salt, iteration count, password, or key length.
- The source fills a newly allocated 16-byte salt with SecureRandom before creating the PBEKeySpec.
- On the normal derivation path encryptKey returns hexadecimal encoded key bytes; on the two caught cryptographic exceptions it returns an empty string.
- The preference key used for the result is the constant weather_forecast_initial token_pref_key.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which rule or documented producer establishes speccedKey for the supplied PBEKeySpec?
- How is the initial-token preference consumed, and is the value recomputed, used for encryption, or expected by an external system?
- Where, if anywhere outside the reviewed method, is the generated salt retained for later use?
- Which provider is selected on supported Android devices, and do factory acquisition and secret generation complete normally?

## Predicate assessment

### `The SecretKeyFactory algorithm is in the rule's explicit allowlist.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source passes PBKDF2WithHmacSHA1, and that value was measured at the governed call. It is not in the supplied rule's allowlist.

### `Factory acquisition precedes secret generation on paths that reach generateSecret.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The result of the one-argument getInstance call is assigned to factory, which is then used for generateSecret.

### `The KeySpec supplied to generateSecret carries speccedKey[keySpec, _].` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The supplied source constructs a PBEKeySpec, but the supplied rule does not define the required predicate or establish which construction produces it.

### `The derived value is used as a locally recomputed verifier or as a key protecting app-stored data.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SUP-001. The source submits the result to preferences, but the supplied evidence does not establish its downstream consumer or verification behavior.

### `The derived value is exclusively consumed locally and is not computed or expected by an external peer.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SUP-001, SPEC-001. No complete consumer or external contract is supplied, so the case policy's locality condition cannot be decided.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not change the derivation until the stored token’s consumers and compatibility requirements are established. If the policy’s conditions are subsequently demonstrated, use its verify-then-migrate strategy, preserving the legacy derivation and storing a format marker. The retained legacy call may still be flagged by the source recheck.

- The target source calls javax.crypto.SecretKeyFactory.getInstance with the literal PBKDF2WithHmacSHA1.
- The runtime measurement recorded PBKDF2WithHmacSHA1 at the governed call in one run; it does not establish that factory acquisition or secret generation returned normally.
- The rule excludes PBKDF2WithHmacSHA1 from its explicit algorithm allowlist and does not constrain PBEKeySpec salt, iteration count, password, or key length.
- The source fills a newly allocated 16-byte salt with SecureRandom before creating the PBEKeySpec.
- On the normal derivation path encryptKey returns hexadecimal encoded key bytes; on the two caught cryptographic exceptions it returns an empty string.
- The preference key used for the result is the constant weather_forecast_initial token_pref_key.

## Forward compatibility

**Status:** `unknown`

Claim IDs: C1, C2, C3, C4, C5, C6

**Strategy:** Do not change the derivation until the stored token’s consumers and compatibility requirements are established. If the policy’s conditions are subsequently demonstrated, use its verify-then-migrate strategy, preserving the legacy derivation and storing a format marker. The retained legacy call may still be flagged by the source recheck.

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
