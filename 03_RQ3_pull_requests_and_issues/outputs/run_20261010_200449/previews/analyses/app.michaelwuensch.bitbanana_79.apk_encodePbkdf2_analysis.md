<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `encodePbkdf2`

**Project:** `app.michaelwuensch.bitbanana_79.apk`  
**Class:** `app.michaelwuensch.bitbanana.util.UtilFunctions`  
**Specification:** `SecretKeyFactorySpec`  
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

expecting one of PBKDF2WithHmacSHA512,PBKDF2WithHmacSHA384,PBKDF2WithHmacSHA256,PBKDF2WithHmacSHA224,PBEWithHmacSHA512AndAES_128,PBEWithHmacSHA384AndAES_128,PBEWithHmacSHA224AndAES_128,PBEWithHmacSHA256AndAES_128,PBEWithHmacSHA224AndAES_256,PBEWithHmacSHA256AndAES_256,PBEWithHmacSHA384AndAES_256,PBEWithHmacSHA512AndAES_256 but found PBKDF2WithHmacSHA1

## Confirmed cause

The governed one-argument javax.crypto.SecretKeyFactory.getInstance call in encodePbkdf2 uses the literal PBKDF2WithHmacSHA1, which is outside the verified SecretKeyFactory rule's explicit algorithm allowlist.

## Confirmed facts

- encodePbkdf2 invokes javax.crypto.SecretKeyFactory.getInstance with the literal algorithm value "PBKDF2WithHmacSHA1".
- The reviewed getInstance invocation resolves to javax.crypto.SecretKeyFactory and has one algorithm argument.
- The verified SecretKeyFactory rule requires the getInstance algorithm to belong to its explicit finite allowlist and requires Get before Gen.
- PBKDF2WithHmacSHA1 is not a member of the verified rule's explicit allowlist.
- The source constructs a PBEKeySpec from password, salt, iterations, and bytes * 8, then passes that specification to skf.generateSecret.
- The encodePbkdf2 result contributes to app-lock values that are persisted and later compared in app-lock flows.
- The rule's allowlist status does not by itself establish that the excluded algorithm is unsuitable for the application's compatibility or security requirements.

## Unsupported hypotheses

None reported.

## Missing evidence

- What exact detector semantics and producer set establish speccedKey[keySpec, _] for the PBEKeySpec passed to generateSecret?
- Which provider is selected at runtime on each supported Android/platform environment, and does it support the configured SecretKeyFactory algorithm?
- Do getInstance and generateSecret complete normally for the actual password, salt, iteration, and key-length values?
- Do persisted PIN/password verifier records require continued compatibility with PBKDF2WithHmacSHA1-derived outputs?
- Are there external protocol, backup, migration, or interoperability requirements that constrain the PBKDF2 PRF and parameter representation?

## Predicate assessment

### `The SecretKeyFactory getInstance algorithm argument is a member of the rule's explicit allowlist.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The reviewed one-argument javax.crypto.SecretKeyFactory.getInstance invocation specifies the literal "PBKDF2WithHmacSHA1". That value is not among the explicit allowlisted values in the verified rule.

### `A SecretKeyFactory acquisition event precedes generateSecret on the factory object used by the reviewed method.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. encodePbkdf2 assigns the result of SecretKeyFactory.getInstance("PBKDF2WithHmacSHA1") to skf and subsequently invokes skf.generateSecret(spec) in the same straight-line method body.

### `The KeySpec passed to generateSecret carries the detector predicate speccedKey[keySpec, _].` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source constructs a PBEKeySpec and passes it to generateSecret, but the verified rule does not define speccedKey or identify its producers. The supplied evidence contains no detector-rule-ecosystem evidence establishing that predicate for spec.

### `The requested SecretKeyFactory algorithm is supported by the provider selected in the application's relevant runtime environment.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-001. The source specifies an algorithm name but does not establish the runtime provider selection or support. SecretKeyFactory support is provider-dependent.

### `The reviewed getInstance and generateSecret calls return normally at runtime.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-001. Both calls can throw documented exceptions, and no runtime execution evidence establishes normal completion for the relevant environment.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Write newly created or successfully reauthenticated app-lock verifiers with an allowlisted PBKDF2 PRF, while retaining an explicit legacy-verifier path or a versioned/self-describing verifier representation so values previously derived with PBKDF2WithHmacSHA1 remain verifiable. Retire legacy verification only under an approved persisted-data and external-consumer policy.

- encodePbkdf2 invokes javax.crypto.SecretKeyFactory.getInstance with the literal algorithm value "PBKDF2WithHmacSHA1".
- The reviewed getInstance invocation resolves to javax.crypto.SecretKeyFactory and has one algorithm argument.
- The verified SecretKeyFactory rule requires the getInstance algorithm to belong to its explicit finite allowlist and requires Get before Gen.
- PBKDF2WithHmacSHA1 is not a member of the verified rule's explicit allowlist.
- The encodePbkdf2 result contributes to app-lock values that are persisted and later compared in app-lock flows.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-007

**Strategy:** Write newly created or successfully reauthenticated app-lock verifiers with an allowlisted PBKDF2 PRF, while retaining an explicit legacy-verifier path or a versioned/self-describing verifier representation so values previously derived with PBKDF2WithHmacSHA1 remain verifiable. Retire legacy verification only under an approved persisted-data and external-consumer policy.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/SecretKeyFactory.html) — `SecretKeyFactory` governs creation, conversion, and translation of secret keys; the reported algorithm is the `getInstance` algorithm value; supported algorithms and KeySpec types depend on providers.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — `PBKDF2With<prf>` denotes PBKDF2 with the named PRF, and standard algorithm names are not case-sensitive.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/PBEKeySpec.html) — `PBEKeySpec` accepts password, salt, iteration count, and optional key length; it validates specified parameter conditions and documents `clearPassword()` and caller responsibility for clearing copies.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/SecretKey.html) — The `SecretKey` interface specifies `RAW` encoding and raw key bytes.
- [primary](https://www.rfc-editor.org/rfc/rfc8018.html) — PBKDF2 parameters include salt, iteration count, optional key length, and PRF; HMAC-SHA-1 is the default when PRF is omitted in the RFC 8018 representation.
- [official](https://docs.oracle.com/javase/7/docs/technotes/guides/security/StandardNames.html) — Oracle JDK 7 standard-name documentation names `PBKDF2WithHmacSHA1` for `SecretKeyFactory`.
- [official](https://docs.oracle.com/javase/8/docs/technotes/guides/security/SunProviders.html) — Oracle JDK 8 SunJCE documentation lists PBKDF2 SecretKeyFactory algorithms with HmacSHA1, HmacSHA224, HmacSHA256, HmacSHA384, and HmacSHA512.
- [official](https://docs.oracle.com/en/java/javase/17/security/oracle-providers.html) — Oracle JDK 17 provider documentation lists PBKDF2 SecretKeyFactory algorithms with HmacSHA1, HmacSHA224, HmacSHA256, HmacSHA384, and HmacSHA512.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SecretKeyFactory.crysl) — The rule is scoped to `javax.crypto.SecretKeyFactory`, matches the stated `getInstance`, `generateSecret`, and `translateKey` event forms, and constrains `algorithm` to its explicit allowlist.
