<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `CertReq`

**Project:** `systems.sieber.droid_scep_7.apk`  
**Class:** `systems.sieber.droid_scep.ScepClient`  
**Specification:** `KeyPairGeneratorSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `unknown`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

invalid key size for algorithm RSA

## Confirmed cause

CertReq passes the unconstrained isKeyLen parameter directly to RSA KeyPairGenerator.initialize(int), without a preceding allowlist guard. This permits values outside the required {3072, 4096} set; 8192 was observed at that call.

## Confirmed facts

- CertReq uses java.security.KeyPairGenerator, selects the literal RSA algorithm, initializes it with the isKeyLen integer parameter, and invokes genKeyPair().
- The reviewed KeyPairGenerator specification requires Get, Init, Gen order and admits RSA integer key sizes only 3072 or 4096.
- A measured application execution passed 8192 to the governed RSA key-size initialization call.
- The measured 8192 RSA initialization does not meet the supplied KeyPairGenerator specification's RSA key-size constraint.
- The generated key pair is used to create a self-signed certificate and CSR, to sign the CSR, to authenticate the enrollment request, and to return the private key with the certificate store.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which caller and runtime configuration supplied the measured 8192 isKeyLen value.
- Which provider and provider/runtime version serviced KeyPairGenerator.getInstance("RSA") in the measured execution.
- Whether keyGen.genKeyPair() completed successfully or threw after the measured initialization.
- Which key lengths can be selected through the omitted spinner resources and deployed managed application restrictions.

## Predicate assessment

### `CertReq obtains a java.security.KeyPairGenerator for an algorithm admitted by the KeyPairGenerator specification.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. CertReq calls KeyPairGenerator.getInstance with the literal "RSA", and RSA is in the specification allowlist.

### `CertReq initializes the obtained KeyPairGenerator with an integer key-size argument after factory selection and before key-pair generation.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SEQ-001. The resolved calls show keyGen initialized with the int parameter isKeyLen between KeyPairGenerator.getInstance("RSA") and keyGen.genKeyPair().

### `CertReq restricts isKeyLen to the RSA key sizes admitted by the KeyPairGenerator specification before initializing the generator.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The method passes its unconstrained int parameter isKeyLen directly to keyGen.initialize(isKeyLen). The applicable specification admits only 3072 and 4096 for RSA integer initialization.

### `Every observed execution of CertReq initializes the RSA generator with a key size admitted by the KeyPairGenerator specification.` — violated (the requirement does not hold)

Evidence IDs: RUN-001, SPEC-001. The runtime measurement records 8192 reaching the governed initialization call in one execution. The verified specification admits only 3072 and 4096 for RSA integer initialization.

### `The selected runtime provider supports RSA initialization with the relevant key-size argument.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, RUN-001, WEB-001. The source does not select a provider explicitly, and the supplied runtime measurement does not identify the selected provider, platform version, or whether generation completed successfully.

### `The key-pair generation call completes successfully at runtime.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-001. The source invokes genKeyPair(), but no supplied runtime evidence establishes successful completion or the absence of an exception.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Keep the RSA KeyPairGenerator Get → Init → Gen sequence and enforce the specification’s current integer RSA allowlist at the initialization boundary. Reject values outside 3072 and 4096 rather than silently substituting a different key size, because substitution could alter caller, enrollment-peer, and persisted-key expectations.

- CertReq uses java.security.KeyPairGenerator, selects the literal RSA algorithm, initializes it with the isKeyLen integer parameter, and invokes genKeyPair().
- The reviewed KeyPairGenerator specification requires Get, Init, Gen order and admits RSA integer key sizes only 3072 or 4096.
- A measured application execution passed 8192 to the governed RSA key-size initialization call.
- The measured 8192 RSA initialization does not meet the supplied KeyPairGenerator specification's RSA key-size constraint.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004

**Strategy:** Keep the RSA KeyPairGenerator Get → Init → Gen sequence and enforce the specification’s current integer RSA allowlist at the initialization boundary. Reject values outside 3072 and 4096 rather than silently substituting a different key size, because substitution could alter caller, enrollment-peer, and persisted-key expectations.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/KeyPairGenerator.html) — An unsupported integer key size causes `InvalidParameterException`; explicit initialization is recommended because defaults vary by provider and may change; every generation call produces a new key pair.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — RSA generation uses modulus length as its key size; Java SE 25 specifies a multiple-of-8, at-least-512-bit RSA modulus and required support at 1024, 2048, 3072, and 4096 bits.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/InvalidParameterException.html) — `InvalidParameterException` is an `IllegalArgumentException` used when an invalid parameter is passed to a JCA/JCE engine class.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/Key.html) — Keys may have an external encoding; `getEncoded()` may return `null` if encoding is unsupported, and encoded keys may be used outside the JVM.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/spec/X509EncodedKeySpec.html) — `X509EncodedKeySpec` represents an X.509 `SubjectPublicKeyInfo` encoded public key.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/spec/PKCS8EncodedKeySpec.html) — `PKCS8EncodedKeySpec` represents a PKCS#8 `PrivateKeyInfo` encoded private key.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/KeyPairGenerator.crysl) — The rule is declared as `SPEC java.security.KeyPairGenerator`; it enumerates `getInstance`, `initialize`, `generateKeyPair`, and `genKeyPair` events, requires `Get, Init, Gen`, and gives the quoted algorithm, keysize, and predicate conditions.
