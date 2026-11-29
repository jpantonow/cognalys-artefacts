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
- **Runtime security impact:** `non_security`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

invalid key size for algorithm RSA

## Confirmed cause

The tracked java.security.KeyPairGenerator is created for RSA, initialized through CertReq's integer isKeyLen parameter, and used to generate a key pair; a runtime observation established that isKeyLen was 8192 at initialize. This violates the reported RSA integer-key-size constraint requiring 3072 or 4096 bits.

## Confirmed facts

- ScepClient.CertReq creates a java.security.KeyPairGenerator for RSA, initializes it with the integer parameter isKeyLen, and invokes genKeyPair.
- KeyPairGeneratorSpec requires Get, Init, Gen order and, for RSA integer initialization, permits only key sizes 3072 and 4096.
- A runtime measurement observed the value 8192 at the governed initialization call in one application run.
- The observed 8192-bit RSA initialization does not satisfy the KeyPairGeneratorSpec RSA key-size constraint.
- The generated key pair is used to build and sign enrollment-related certificate material, and the private key is passed to enrollment and returned to callers.
- The reviewed callers provide the CertReq key-length argument from either a UI spinner selection or an application-restrictions integer.
- The supplied SCEP and PKCS#10 sources do not specify an application-specific RSA key-size requirement for this request.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which caller path and concrete configuration value produced the observed runtime value 8192.
- Which JCA provider and provider version serviced KeyPairGenerator.getInstance("RSA") in the observed execution.
- Whether the selected runtime provider accepted 8192 and whether keyGen.genKeyPair completed successfully in the observed execution.
- Whether any deployment-specific CA profile or application policy imposes additional key-size interoperability requirements beyond the supplied SCEP and PKCS#10 specifications.
- What key-size values can reach CertReq from callers or configurations not exercised by the single reported runtime observation.

## Predicate assessment

### `The reviewed generator usage is an instance of java.security.KeyPairGenerator governed by KeyPairGeneratorSpec.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. ScepClient imports java.security.KeyPairGenerator and calls its getInstance, initialize, and genKeyPair methods. The specification applies to java.security.KeyPairGenerator.

### `The selected key-pair algorithm is within the specification allowlist.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The reviewed factory call is KeyPairGenerator.getInstance("RSA"), and RSA is included in the specification allowlist.

### `The generator follows the required Get, Init, Gen event order.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001, SEQ-001. The source creates the generator with getInstance("RSA"), initializes that keyGen receiver, and then calls genKeyPair on it in that order.

### `The generator initialization uses an integer key-size argument.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source declares isKeyLen as an int parameter and supplies it as the sole argument to keyGen.initialize(isKeyLen), which is an integer initialization form.

### `For the observed RSA integer initialization, the key size is one of the specification-permitted values 3072 or 4096 bits.` — violated (the requirement does not hold)

Evidence IDs: RUN-001, SPEC-001, SRC-001. The runtime measurement records that 8192 reached the governed initialization call. The specification's RSA integer-key-size condition permits only 3072 or 4096.

### `The observed key-pair generation usage satisfies all conditions required for the specification's generatedKeypair assurance.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, RUN-001, SPEC-001. Although the Get, Init, Gen order and RSA algorithm condition are satisfied, the observed RSA initialization value fails the applicable key-size condition; therefore the complete usage does not satisfy all conditions for the assurance.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The observed key-pair generation usage satisfies all conditions required for the specification's generatedKeypair assurance.**
  Although the Get, Init, Gen order and RSA algorithm condition are satisfied, the observed RSA initialization value fails the applicable key-size condition; therefore the complete usage does not satisfy all conditions for the assurance.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Keep RSA key-size selection explicit at the CertReq boundary and constrain it to the rule-supported set {3072, 4096}; do not depend on a provider default or provider-specific acceptance of 8192. Preserve configurability only if its configured values are validated or mapped under a maintainer-approved enrollment policy.

- ScepClient.CertReq creates a java.security.KeyPairGenerator for RSA, initializes it with the integer parameter isKeyLen, and invokes genKeyPair.
- KeyPairGeneratorSpec requires Get, Init, Gen order and, for RSA integer initialization, permits only key sizes 3072 and 4096.
- A runtime measurement observed the value 8192 at the governed initialization call in one application run.
- The observed 8192-bit RSA initialization does not satisfy the KeyPairGeneratorSpec RSA key-size constraint.
- The generated key pair is used to build and sign enrollment-related certificate material, and the private key is passed to enrollment and returned to callers.
- The reviewed callers provide the CertReq key-length argument from either a UI spinner selection or an application-restrictions integer.
- The supplied SCEP and PKCS#10 sources do not specify an application-specific RSA key-size requirement for this request.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005, CLM-006, CLM-007

**Strategy:** Keep RSA key-size selection explicit at the CertReq boundary and constrain it to the rule-supported set {3072, 4096}; do not depend on a provider default or provider-specific acceptance of 8192. Preserve configurability only if its configured values are validated or mapped under a maintainer-approved enrollment policy.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/KeyPairGenerator.html) — Documents `KeyPairGenerator` construction, initialization, key generation, `InvalidParameterException` for unsupported integer sizes, and the recommendation to initialize explicitly because defaults may vary or change.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Documents RSA key-generation strength semantics and required RSA generation support at 1024, 2048, 3072, and 4096 bits for Java SE 25 implementations.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Recommends avoiding explicit provider selection for general portability and documents SunRsaSign's RSA default and supported range.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/KeyPair.html) — Documents that `KeyPair` contains public and private keys.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/Key.html) — Documents `Key.getFormat()`/`getEncoded()` and that they may return `null` when encoding is unsupported.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/KeyPairGenerator.crysl) — Declares `SPEC java.security.KeyPairGenerator`; event patterns for `getInstance`, `initialize`, `generateKeyPair`, and `genKeyPair`; order `Get, Init, Gen`; and the RSA condition limiting `keysize` to 4096 or 3072 when the bound algorithm is RSA.
- [official](https://www.rfc-editor.org/rfc/rfc8894.html) — RFC 8894 specifies SCEP. PKCSReq and RenewalReq carry PKCS #10 requests with required subject and public-key material, but the RFC does not require RSA or fix an RSA key size.
- [official](https://www.rfc-editor.org/info/rfc2986) — RFC 2986 requires subjectPKInfo containing an algorithm identifier and subject public key, with an extensible algorithm set, rather than a fixed RSA key-size requirement.
