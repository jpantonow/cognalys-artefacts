<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `generateIterationCount`

**Project:** `org.jimvixx.smsecure.debug_10400.apk`  
**Class:** `org.jimvixx.smsecure.crypto.MasterSecretUtil`  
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

expecting one of PBKDF2WithHmacSHA512,PBKDF2WithHmacSHA384,PBKDF2WithHmacSHA256,PBKDF2WithHmacSHA224,PBEWithHmacSHA512AndAES_128,PBEWithHmacSHA384AndAES_128,PBEWithHmacSHA224AndAES_128,PBEWithHmacSHA256AndAES_128,PBEWithHmacSHA224AndAES_256,PBEWithHmacSHA256AndAES_256,PBEWithHmacSHA384AndAES_256,PBEWithHmacSHA512AndAES_256 but found PBEWITHSHA1AND128BITAES-CBC-BC

## Confirmed cause

The governed one-argument SecretKeyFactory.getInstance call in generateIterationCount supplies the literal "PBEWITHSHA1AND128BITAES-CBC-BC", which is not a member of SecretKeyFactorySpec's explicit allowed-algorithm set. [CLM-001, CLM-002, CLM-003, CLM-004]

## Confirmed facts

- generateIterationCount constructs a PBEKeySpec from the supplied passphrase, salt, and BENCHMARK_ITERATION_COUNT, then calls SecretKeyFactory.getInstance with the literal "PBEWITHSHA1AND128BITAES-CBC-BC".
- The reviewed getInstance call is the one-argument SecretKeyFactory getInstance form, so it corresponds to the specification's g1 event rather than the two-argument g2 event.
- SecretKeyFactorySpec requires the Get-then-Gen protocol, constrains the algorithm bound by getInstance to its explicit allowlist, and requires speccedKey[keySpec, _] when generateSecret is used.
- The literal supplied by generateIterationCount is absent from the explicit SecretKeyFactorySpec allowlist.
- The source catches NoSuchAlgorithmException and InvalidKeySpecException in generateIterationCount and returns MINIMUM_ITERATION_COUNT on either exception.
- The generated iteration count is persisted under passphrase_iterations during master-secret initialization and passphrase changes.
- The supplied evidence does not establish that the reported algorithm is cryptographically unsuitable for every compatibility context; the specification is an explicit allowlist policy rather than a complete security or migration analysis.

## Unsupported hypotheses

None reported.

## Missing evidence

- What exact semantics and producer rules establish speccedKey[keySpec, _] in the detector rule ecosystem?
- Which provider is selected at runtime, and does it support the reported algorithm and KeySpec combination?
- Does the observed getInstance/generateSecret sequence complete normally on supported deployments rather than taking the exception fallback?
- What persisted-data, ciphertext-format, or interoperability requirements constrain an algorithm change?
- Whether detector matching normalizes case, resolves aliases, or otherwise differs from the specification's explicit literal-membership expression remains unresolved; this does not alter the source-established absence of the exact reported literal from the listed literals.

## Predicate assessment

### `The algorithm argument passed to the one-argument SecretKeyFactory.getInstance call in generateIterationCount is a member of the SecretKeyFactorySpec explicit allowlist.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The reviewed method passes the literal "PBEWITHSHA1AND128BITAES-CBC-BC". That literal is not one of the allowlisted literals in the verified specification.

### `A SecretKeyFactory Get event precedes the generateSecret event on the local skf value in generateIterationCount's source order.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The method assigns skf from SecretKeyFactory.getInstance(...) and subsequently invokes skf.generateSecret(keyspec). The one-argument getInstance call corresponds to g1, followed by gS in the required Get-then-Gen order.

### `The KeySpec passed to generateSecret carries the detector-required speccedKey[keySpec, _] predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The method constructs a PBEKeySpec and passes it as keyspec to generateSecret, but the specification does not define speccedKey or identify its producers. Constructing PBEKeySpec alone does not establish that detector-specific predicate.

### `The selected runtime provider supports the requested SecretKeyFactory algorithm and getInstance returns normally.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-001. The source requests the algorithm and catches NoSuchAlgorithmException, but supplied evidence does not establish the provider selected at runtime or whether it supports the requested algorithm.

### `The supplied PBEKeySpec is accepted by the selected SecretKeyFactory and generateSecret returns normally.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-001. The source invokes generateSecret and catches InvalidKeySpecException, but provider-specific KeySpec compatibility and actual execution outcome are not established.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Replace the provider-specific algorithm literal only with a SecretKeyFactorySpec-allowlisted algorithm selected during review for the declared Android/provider range. Preserve generateIterationCount's benchmark/calibration role, exception fallback, and persistence/use of passphrase_iterations; do not assume that changing the factory algorithm is format-neutral without compatibility review.

- generateIterationCount constructs a PBEKeySpec from the supplied passphrase, salt, and BENCHMARK_ITERATION_COUNT, then calls SecretKeyFactory.getInstance with the literal "PBEWITHSHA1AND128BITAES-CBC-BC".
- The reviewed getInstance call is the one-argument SecretKeyFactory getInstance form, so it corresponds to the specification's g1 event rather than the two-argument g2 event.
- SecretKeyFactorySpec requires the Get-then-Gen protocol, constrains the algorithm bound by getInstance to its explicit allowlist, and requires speccedKey[keySpec, _] when generateSecret is used.
- The literal supplied by generateIterationCount is absent from the explicit SecretKeyFactorySpec allowlist.
- The source catches NoSuchAlgorithmException and InvalidKeySpecException in generateIterationCount and returns MINIMUM_ITERATION_COUNT on either exception.
- The generated iteration count is persisted under passphrase_iterations during master-secret initialization and passphrase changes.
- The supplied evidence does not establish that the reported algorithm is cryptographically unsuitable for every compatibility context; the specification is an explicit allowlist policy rather than a complete security or migration analysis.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005, CLM-006, CLM-007

**Strategy:** Replace the provider-specific algorithm literal only with a SecretKeyFactorySpec-allowlisted algorithm selected during review for the declared Android/provider range. Preserve generateIterationCount's benchmark/calibration role, exception fallback, and persistence/use of passphrase_iterations; do not assume that changing the factory algorithm is format-neutral without compatibility review.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/SecretKeyFactory.html) — `SecretKeyFactory` creates/translates secret keys from supported key specifications; `getInstance` selects a provider-supported named algorithm, and unsupported algorithms or key specifications result in the documented exceptions.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — Applications should use standard names rather than provider aliases for portability; aliases may differ between providers.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Java algorithm names are not case-sensitive, and the specification defines `PBKDF2With<prf>` and `PBEWith<prf>And<encryption>` SecretKeyFactory naming families.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SecretKeyFactory.crysl) — The rule is declared for `javax.crypto.SecretKeyFactory`, binds `algorithm` only in the two `getInstance` events, and tests that value against its literal allowlist.
