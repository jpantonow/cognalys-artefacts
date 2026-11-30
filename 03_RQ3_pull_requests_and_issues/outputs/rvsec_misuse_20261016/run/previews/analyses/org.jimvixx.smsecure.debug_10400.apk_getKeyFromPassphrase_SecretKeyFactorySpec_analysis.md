<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `getKeyFromPassphrase`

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
- **Scope:** `incomplete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of PBKDF2WithHmacSHA512,PBKDF2WithHmacSHA384,PBKDF2WithHmacSHA256,PBKDF2WithHmacSHA224,PBEWithHmacSHA512AndAES_128,PBEWithHmacSHA384AndAES_128,PBEWithHmacSHA224AndAES_128,PBEWithHmacSHA256AndAES_128,PBEWithHmacSHA224AndAES_256,PBEWithHmacSHA256AndAES_256,PBEWithHmacSHA384AndAES_256,PBEWithHmacSHA512AndAES_256 but found PBEWITHSHA1AND128BITAES-CBC-BC

## Confirmed cause

The governed SecretKeyFactory.getInstance(String) call supplies the literal "PBEWITHSHA1AND128BITAES-CBC-BC", which is not a member of SecretKeyFactorySpec's explicit permitted-algorithm set.

## Confirmed facts

- getKeyFromPassphrase invokes javax.crypto.SecretKeyFactory.getInstance(String) with the literal "PBEWITHSHA1AND128BITAES-CBC-BC" and returns skf.generateSecret(keyspec).
- The literal algorithm used by getKeyFromPassphrase is absent from the explicit allowlist in SecretKeyFactorySpec.
- The source establishes Get before generateSecret on the local SecretKeyFactory instance in getKeyFromPassphrase.
- The supplied rule requires speccedKey[keySpec, _] for generateSecret, but does not define that predicate or its producers.
- The target's PBE-derived key is used both for Cipher initialization and for deriving an HmacSHA1 key, so the target participates in encryption/decryption and MAC flows.
- The allowlist violation establishes nonconformance with this detector policy's explicit algorithm-membership constraint; it does not by itself establish that the excluded algorithm is unsuitable for every security or compatibility context.

## Unsupported hypotheses

None reported.

## Missing evidence

- What source rule, detector documentation, or predicate-producing operation establishes speccedKey[keySpec, _] for the PBEKeySpec passed by getKeyFromPassphrase?
- Which provider is selected at runtime, whether it supports the currently requested algorithm, and whether it would support any alternate algorithm are not established.
- Whether stored master-secret data or external peers require the existing password-based algorithm and representation is not established.
- The rule does not specify its operational treatment of aliases, normalization, case comparison, dispatch, or exceptional control flow.

## Predicate assessment

### `The SecretKeyFactory acquisition in getKeyFromPassphrase resolves to javax.crypto.SecretKeyFactory.getInstance(String).` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The target source imports javax.crypto.SecretKeyFactory and calls its one-argument getInstance overload; the resolved call-binding data identifies the qualified receiver type as javax.crypto.SecretKeyFactory.

### `The algorithm argument supplied to the governed SecretKeyFactory.getInstance call is a member of the rule's explicit allowlist.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The target passes the literal "PBEWITHSHA1AND128BITAES-CBC-BC". That literal is not one of the strings in the verified rule's explicit algorithm set.

### `A governed SecretKeyFactory Get event occurs before generateSecret on the factory instance in getKeyFromPassphrase.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The method assigns the result of SecretKeyFactory.getInstance(...) to local variable skf and subsequently returns skf.generateSecret(keyspec). This establishes the required Get-then-Gen source order on that local receiver.

### `The KeySpec supplied to generateSecret carries the detector-required speccedKey[keySpec, _] predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source constructs a PBEKeySpec and passes it to generateSecret, but the verified rule does not define speccedKey or identify its producers. The supplied evidence therefore cannot establish that the detector-specific predicate holds.

### `The generateSecret result is associated with generatedKey[key, algorithm] under the rule's ENSURES clause.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The rule specifies this ensured detector fact for a generateSecret result, conditional on a rule-conforming trace. The source establishes the generateSecret call and returned SecretKey value, but the unresolved speccedKey prerequisite prevents establishing a fully conforming trace.

### `The selected runtime provider supports the requested SecretKeyFactory algorithm and accepts the supplied PBEKeySpec.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-002, WEB-007. Provider selection and provider-specific support are runtime-dependent. The source catches GeneralSecurityException at callers but does not establish normal completion of this acquisition or key generation on an actual deployment.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Replace the excluded SHA-1/Bouncy-Castle-specific factory algorithm with a SecretKeyFactory algorithm permitted by the rule, while retaining an explicit legacy-read or versioned-transition path for already persisted protected values if compatibility review confirms those values exist. Do not treat a PBKDF2 factory substitution as automatically drop-in: the returned key's algorithm is subsequently supplied to Cipher.getInstance, so the selected replacement must preserve the Cipher and MAC call-chain requirements.

- getKeyFromPassphrase invokes javax.crypto.SecretKeyFactory.getInstance(String) with the literal "PBEWITHSHA1AND128BITAES-CBC-BC" and returns skf.generateSecret(keyspec).
- The literal algorithm used by getKeyFromPassphrase is absent from the explicit allowlist in SecretKeyFactorySpec.
- The source establishes Get before generateSecret on the local SecretKeyFactory instance in getKeyFromPassphrase.
- The target's PBE-derived key is used both for Cipher initialization and for deriving an HmacSHA1 key, so the target participates in encryption/decryption and MAC flows.
- Changing the factory algorithm while preserving readability of all existing stored protected values is not established by the supplied evidence.
- The allowlist violation establishes nonconformance with this detector policy's explicit algorithm-membership constraint; it does not by itself establish that the excluded algorithm is unsuitable for every security or compatibility context.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C-001, C-002, C-003, C-005, C-006, C-007

**Strategy:** Replace the excluded SHA-1/Bouncy-Castle-specific factory algorithm with a SecretKeyFactory algorithm permitted by the rule, while retaining an explicit legacy-read or versioned-transition path for already persisted protected values if compatibility review confirms those values exist. Do not treat a PBKDF2 factory substitution as automatically drop-in: the returned key's algorithm is subsequently supplied to Cipher.getInstance, so the selected replacement must preserve the Cipher and MAC call-chain requirements.

## External sources

- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SecretKeyFactory.crysl) — The rule declares `SPEC javax.crypto.SecretKeyFactory`, events for `getInstance`, `generateSecret`, and `translateKey`, requires `Get, Gen`, and constrains `algorithm` to its displayed finite set.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/SecretKeyFactory.html) — `SecretKeyFactory` converts between `SecretKey` and `KeySpec`; providers determine implementation support; unsupported algorithms or key specifications result in documented exceptions.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Standard algorithm names are not case-sensitive; `PBKDF2With<prf>` and `PBEWith<prf>And<encryption>` have the documented PKCS #5 roles; the cited PBE naming family uses low eight password-character bits.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/PBEKeySpec.html) — `PBEKeySpec` supports clearable `char[]` passwords, requires non-empty salt and positive iteration count in applicable constructors, and documents differing password-character handling between PBE mechanisms.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — Provider implementations and key representations are provider-dependent, and PBE decryption requires the salt and iteration count used for encryption.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/Key.html) — Key encodings/formats can be unavailable (`null`), so external representation cannot be assumed for every key.
- [official](https://developer.android.com/reference/javax/crypto/SecretKeyFactory) — Android factory acquisition remains provider-dependent and can throw `NoSuchAlgorithmException` if no provider implements the requested algorithm.
