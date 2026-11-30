<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `generateMacSecret`

**Project:** `org.jimvixx.smsecure.debug_10400.apk`  
**Class:** `org.jimvixx.smsecure.crypto.MasterSecretUtil`  
**Specification:** `KeyGeneratorSpec`  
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

expecting one of AES,HmacSHA256,HmacSHA384,HmacSHA512,HMAC-SHA256,HMAC/SHA256,HMAC-SHA384,HMAC/SHA384,HMAC/SHA512,HMAC-SHA512 but found HmacSHA1

## Confirmed cause

The governed javax.crypto.KeyGenerator.getInstance(String) call in generateMacSecret binds the literal algorithm value "HmacSHA1", which violates the verified KeyGeneratorSpec algorithm constraint.

## Confirmed facts

- generateMacSecret invokes javax.crypto.KeyGenerator.getInstance("HmacSHA1") and, if instance acquisition succeeds, immediately invokes generateKey().getEncoded() without an explicit init call.
- The verified KeyGeneratorSpec governs javax.crypto.KeyGenerator and permits only AES, HmacSHA256, HmacSHA384, and HmacSHA512 as its algorithm values.
- The reviewed generateMacSecret trace fails the verified KeyGeneratorSpec algorithm allowlist because its bound algorithm value is HmacSHA1.
- The generated MAC-secret byte array contributes to the value passed to encryptWithPassphrase and the resulting value is stored as the master_secret preference.
- HmacSHA1 is a documented standard KeyGenerator algorithm name, so its exclusion is established as a CrySL policy constraint rather than proof that the Java API rejects the name.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which provider is selected at runtime for KeyGenerator.getInstance("HmacSHA1"), and what default initialization and key parameters does it use?
- What effective key size and randomness source are used when generateMacSecret omits explicit KeyGenerator initialization?
- What fixed CrySL artifact/version supplied the detector's expected algorithm set?
- Which downstream operations consume the generated MAC-secret bytes after master-secret recovery, and what algorithm and key-format compatibility do those operations require?

## Predicate assessment

### `The KeyGenerator algorithm value in generateMacSecret is one of AES, HmacSHA256, HmacSHA384, or HmacSHA512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The target calls javax.crypto.KeyGenerator.getInstance with the literal "HmacSHA1". The verified CrySL rule allows only AES, HmacSHA256, HmacSHA384, and HmacSHA512, so the requirement does not hold.

### `The KeyGenerator operations in generateMacSecret follow the required Get · Init? · GenKey order.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The method obtains a KeyGenerator through the one-argument getInstance call and subsequently calls generateKey. The verified rule makes Init optional, and no intervening initialization is required for this order to hold.

### `The selected KeyGenerator provider supports the requested HmacSHA1 algorithm on each deployment where generateMacSecret reaches generateKey.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-001. The source does not select a provider and catches NoSuchAlgorithmException. Provider selection and actual deployment support are runtime-dependent, so the supplied evidence does not establish this requirement for every deployment.

### `The generated SecretKey has the CrySL generatedKey[key, algorithm] predicate.` — unknown (the evidence does not decide)

Evidence IDs: SPEC-001, SRC-001. The rule ensures this abstract predicate only on an accepted trace. The reviewed trace violates the rule's algorithm constraint, and the supplied materials do not define an independent source-level test for the abstract predicate.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Replace the literal KeyGenerator algorithm selection "HmacSHA1" with the rule-permitted "HmacSHA256" in generateMacSecret, while retaining the existing Get · GenKey sequence. This removes the reported allowlist violation without pinning a provider or adding unrelated initialization behavior. HmacSHA256 is a documented standard KeyGenerator name and is listed by Android as available from API level 1.

- generateMacSecret invokes javax.crypto.KeyGenerator.getInstance("HmacSHA1") and, if instance acquisition succeeds, immediately invokes generateKey().getEncoded() without an explicit init call.
- The verified KeyGeneratorSpec governs javax.crypto.KeyGenerator and permits only AES, HmacSHA256, HmacSHA384, and HmacSHA512 as its algorithm values.
- The reviewed generateMacSecret trace fails the verified KeyGeneratorSpec algorithm allowlist because its bound algorithm value is HmacSHA1.
- The generated MAC-secret byte array contributes to the value passed to encryptWithPassphrase and the resulting value is stored as the master_secret preference.
- HmacSHA1 is a documented standard KeyGenerator algorithm name, so its exclusion is established as a CrySL policy constraint rather than proof that the Java API rejects the name.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005

**Strategy:** Replace the literal KeyGenerator algorithm selection "HmacSHA1" with the rule-permitted "HmacSHA256" in generateMacSecret, while retaining the existing Get · GenKey sequence. This removes the reported allowlist violation without pinning a provider or adding unrelated initialization behavior. HmacSHA256 is a documented standard KeyGenerator name and is listed by Android as available from API level 1.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/KeyGenerator.html) — `KeyGenerator` generates secret keys; explicit initialization is recommended because provider defaults may differ and change; the current required-support list includes HmacSHA1 and HmacSHA256.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — HmacSHA1, HmacSHA256, HmacSHA384, and HmacSHA512 are listed as standard `KeyGenerator` algorithm names.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/SecretKey.html) — Keys implementing `SecretKey` use `RAW` as their encoding format and return raw key bytes from `getEncoded()`.
- [official](https://developer.android.com/reference/javax/crypto/KeyGenerator) — The Android reference lists HmacSHA1 from API 11 and HmacSHA256/HmacSHA384/HmacSHA512 from API 1 in its `KeyGenerator` algorithm support table.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/KeyGenerator.crysl) — The rule is scoped by `SPEC javax.crypto.KeyGenerator`; it declares the displayed `getInstance`, `init`, and `generateKey` events and constrains `algorithm` to AES, HmacSHA256, HmacSHA384, or HmacSHA512.
