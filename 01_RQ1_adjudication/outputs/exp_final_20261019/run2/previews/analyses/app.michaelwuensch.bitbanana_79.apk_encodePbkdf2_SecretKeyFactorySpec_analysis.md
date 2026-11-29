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

The governed SecretKeyFactory.getInstance call in encodePbkdf2 uses the literal PBKDF2WithHmacSHA1. That literal is excluded from the SecretKeyFactory rule's explicit algorithm allowlist, while the source establishes that the resulting factory is subsequently used to generate the derived secret. [CLM-001, CLM-002, CLM-003]

## Confirmed facts

- encodePbkdf2 constructs a PBEKeySpec and invokes javax.crypto.SecretKeyFactory.getInstance with the literal algorithm value "PBKDF2WithHmacSHA1", then invokes generateSecret on the resulting factory value.
- The SecretKeyFactory specification governs javax.crypto.SecretKeyFactory getInstance and generateSecret events, requires Get before Gen, constrains the algorithm to its explicit allowlist, and requires speccedKey[keySpec, _] for generateSecret.
- PBKDF2WithHmacSHA1 is excluded from the specification's explicit algorithm allowlist.
- The runtime detector measurement recorded PBKDF2WithHmacSHA1 as the value reaching the governed call at UtilFunctions.java:94 in two application runs.
- The derivation result is hex-encoded by appLockDataHash and is used in persisted app-lock credential values and comparisons against persisted values.
- The supplied specification does not define speccedKey or establish that constructing a PBEKeySpec produces that predicate.

## Unsupported hypotheses

None reported.

## Missing evidence

- What rule or detector evidence, if any, establishes speccedKey[keySpec, _] for this PBEKeySpec.
- Which provider set and Android/runtime versions apply, and whether they support an allowlisted algorithm with the supplied KeySpec.
- Whether previously persisted app-lock values, imports/exports, or external peers require the existing PBKDF2WithHmacSHA1 derivation behavior.
- Whether changing the algorithm would require handling existing persisted derived-value strings.

## Predicate assessment

### `The algorithm argument to the governed SecretKeyFactory.getInstance call is a member of the specification's explicit allowlist.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. encodePbkdf2 passes the literal "PBKDF2WithHmacSHA1" to SecretKeyFactory.getInstance. That literal is not among the allowlisted algorithm names in the specification. A runtime measurement also recorded that this value reached the governed call in two runs.

### `A governed getInstance event precedes the governed generateSecret event on the factory value used in encodePbkdf2.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001, SEQ-001. The method assigns SecretKeyFactory.getInstance("PBKDF2WithHmacSHA1") to skf and subsequently invokes skf.generateSecret(spec). The specification defines the required protocol order as Get followed by Gen.

### `The KeySpec supplied to generateSecret carries the required speccedKey[keySpec, _] predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The method constructs a PBEKeySpec and passes it to skf.generateSecret, but the specification requires speccedKey[keySpec, _] and does not define that predicate or its producers. The supplied evidence contains no rule-ecosystem or detector evidence that establishes the predicate for this PBEKeySpec.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Replace the excluded PBKDF2WithHmacSHA1 acquisition with an allowlisted, target-provider-supported PBKDF2 PRF, and make newly persisted credential derivations distinguishable from legacy derivations. Preserve verification of existing SHA-1-derived stored values through an explicit legacy path or migration-on-success mechanism; all persistence writers and access-check readers must use the same version-selection policy.

- encodePbkdf2 constructs a PBEKeySpec and invokes javax.crypto.SecretKeyFactory.getInstance with the literal algorithm value "PBKDF2WithHmacSHA1", then invokes generateSecret on the resulting factory value.
- The SecretKeyFactory specification governs javax.crypto.SecretKeyFactory getInstance and generateSecret events, requires Get before Gen, constrains the algorithm to its explicit allowlist, and requires speccedKey[keySpec, _] for generateSecret.
- PBKDF2WithHmacSHA1 is excluded from the specification's explicit algorithm allowlist.
- The runtime detector measurement recorded PBKDF2WithHmacSHA1 as the value reaching the governed call at UtilFunctions.java:94 in two application runs.
- The derivation result is hex-encoded by appLockDataHash and is used in persisted app-lock credential values and comparisons against persisted values.
- The supplied specification does not define speccedKey or establish that constructing a PBEKeySpec produces that predicate.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005, CLM-006

**Strategy:** Replace the excluded PBKDF2WithHmacSHA1 acquisition with an allowlisted, target-provider-supported PBKDF2 PRF, and make newly persisted credential derivations distinguishable from legacy derivations. Preserve verification of existing SHA-1-derived stored values through an explicit legacy path or migration-on-success mechanism; all persistence writers and access-check readers must use the same version-selection policy.

## External sources

- [official](https://docs.oracle.com/en/java/javase/22/docs/api/java.base/javax/crypto/SecretKeyFactory.html) — `SecretKeyFactory` is a secret-key/`KeySpec` conversion factory; algorithm names are supplied to `getInstance`; key-spec support is provider-specific.
- [official](https://docs.oracle.com/en/java/javase/17/docs/specs/security/standard-names.html) — Standard names are not case-sensitive, and provider/implementation support must not be inferred solely from the CrySL allowlist.
- [official](https://docs.oracle.com/javase/7/docs/technotes/guides/security/SunProviders.html) — The cited JDK 7 list includes PBKDF2WithHmacSHA1, while the cited JDK 8 list includes additional SHA-2 PBKDF2 variants.
- [official](https://docs.oracle.com/javase/8/docs/technotes/guides/security/SunProviders.html) — The JDK 8 SunJCE provider documentation lists PBKDF2WithHmacSHA1 and SHA-224/256/384/512 PBKDF2 variants.
- [primary](https://www.rfc-editor.org/rfc/rfc8018.html) — RFC 8018 PBKDF2 parameters carry a PRF identifier and default an absent PRF to HMAC-SHA-1.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SecretKeyFactory.crysl) — The rule is scoped to `SPEC javax.crypto.SecretKeyFactory`, defines `g1`, `g2`, `gS`, and `tK`, and applies its literal `algorithm in {...}` condition.
