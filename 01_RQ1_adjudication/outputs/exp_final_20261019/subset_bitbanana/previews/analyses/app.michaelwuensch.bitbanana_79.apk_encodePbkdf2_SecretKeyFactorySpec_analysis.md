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

The governed SecretKeyFactory.getInstance call uses literal PBKDF2WithHmacSHA1, which is not in SecretKeyFactorySpec's explicit algorithm allowlist; the acquisition precedes generateSecret, so the confirmed reported cause is the algorithm constraint rather than call ordering (C-001, C-002, C-005).

## Confirmed facts

- encodePbkdf2 invokes javax.crypto.SecretKeyFactory.getInstance with the literal algorithm value "PBKDF2WithHmacSHA1" and invokes generateSecret on the resulting skf variable.
- SecretKeyFactorySpec accepts an algorithm value only when it is a member of its explicit allowlist, and PBKDF2WithHmacSHA1 is not an allowlisted literal.
- The application-lock derivation output is persisted and later recomputed from entered credentials for equality comparison with stored values.
- Runtime measurement recorded PBKDF2WithHmacSHA1 as the value reaching the governed call in two application runs.

## Unsupported hypotheses

None reported.

## Missing evidence

- What source rule, detector behavior, or producer establishes speccedKey[keySpec, _] for a PBEKeySpec.
- Whether the selected runtime provider supports an allowlisted replacement algorithm and accepts the associated KeySpec at runtime.
- Whether any persisted records, protocol peer, server, import/export format, or other application requires the legacy derived-value format or algorithm.
- Whether existing stored verifier values include derivation metadata sufficient to distinguish legacy and future derivations.

## Predicate assessment

### `The factory acquisition in encodePbkdf2 is a call to javax.crypto.SecretKeyFactory.getInstance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The target source imports javax.crypto.SecretKeyFactory and invokes SecretKeyFactory.getInstance; the specification governs that type.

### `The algorithm supplied to the governed SecretKeyFactory.getInstance call belongs to the specification's explicit allowlist.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source supplies the literal "PBKDF2WithHmacSHA1", which is absent from the explicit allowlist in the verified specification. Runtime measurement also recorded that exact value reaching the governed call in two runs.

### `A governed SecretKeyFactory acquisition occurs before generateSecret on the tracked factory in encodePbkdf2.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001, SEQ-001. The method assigns the result of SecretKeyFactory.getInstance to skf and subsequently invokes skf.generateSecret(spec), matching the specification's Get-then-Gen order.

### `The PBEKeySpec supplied to generateSecret has the required speccedKey[keySpec, _] predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The specification requires speccedKey[keySpec, _] for generateSecret but does not define that predicate or its producers. The supplied source constructs a PBEKeySpec, but that construction alone does not establish the detector-specific predicate.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Use the case-policy verify-then-migrate strategy across the application-lock verifier writers and readers: retain PBKDF2WithHmacSHA1 only to verify an existing legacy stored verifier; after a successful legacy verification, recompute with a named allowlisted algorithm such as PBKDF2WithHmacSHA256 and persist the replacement with an explicit derivation/version marker. New verifiers must use the compliant derivation. Do not replace the legacy algorithm in place or remove legacy verification while legacy records can remain.

- encodePbkdf2 invokes javax.crypto.SecretKeyFactory.getInstance with the literal algorithm value "PBKDF2WithHmacSHA1" and invokes generateSecret on the resulting skf variable.
- SecretKeyFactorySpec accepts an algorithm value only when it is a member of its explicit allowlist, and PBKDF2WithHmacSHA1 is not an allowlisted literal.
- The application-lock derivation output is persisted and later recomputed from entered credentials for equality comparison with stored values.
- Runtime measurement recorded PBKDF2WithHmacSHA1 as the value reaching the governed call in two application runs.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C-001, C-002, C-003, C-005

**Strategy:** Use the case-policy verify-then-migrate strategy across the application-lock verifier writers and readers: retain PBKDF2WithHmacSHA1 only to verify an existing legacy stored verifier; after a successful legacy verification, recompute with a named allowlisted algorithm such as PBKDF2WithHmacSHA256 and persist the replacement with an explicit derivation/version marker. New verifiers must use the compliant derivation. Do not replace the legacy algorithm in place or remove legacy verification while legacy records can remain.

## External sources

- [official](https://docs.oracle.com/en/java/javase/22/docs/api/java.base/javax/crypto/SecretKeyFactory.html) — `SecretKeyFactory` is a secret-key/`KeySpec` conversion factory; algorithm names are supplied to `getInstance`; key-spec support is provider-specific.
- [official](https://docs.oracle.com/en/java/javase/17/docs/specs/security/standard-names.html) — Standard names are not case-sensitive, and provider/implementation support must not be inferred solely from the CrySL allowlist.
- [official](https://docs.oracle.com/javase/7/docs/technotes/guides/security/SunProviders.html) — The cited JDK 7 list includes PBKDF2WithHmacSHA1, while the cited JDK 8 list includes additional SHA-2 PBKDF2 variants.
- [official](https://docs.oracle.com/javase/8/docs/technotes/guides/security/SunProviders.html) — The JDK 8 SunJCE provider documentation lists PBKDF2WithHmacSHA1 and SHA-224/256/384/512 PBKDF2 variants.
- [primary](https://www.rfc-editor.org/rfc/rfc8018.html) — RFC 8018 PBKDF2 parameters carry a PRF identifier and default an absent PRF to HMAC-SHA-1.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SecretKeyFactory.crysl) — The rule is scoped to `SPEC javax.crypto.SecretKeyFactory`, defines `g1`, `g2`, `gS`, and `tK`, and applies its literal `algorithm in {...}` condition.
