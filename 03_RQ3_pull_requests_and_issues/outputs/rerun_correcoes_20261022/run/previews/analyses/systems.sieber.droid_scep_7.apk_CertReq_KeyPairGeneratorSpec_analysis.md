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
- **Runtime security impact:** `not_established`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

invalid key size for algorithm RSA

## Confirmed cause

The tracked `java.security.KeyPairGenerator` is obtained for RSA and initialized through `initialize(int)` with `isKeyLen` before `genKeyPair()`. A measured execution passed 8192 to that governed initialization; 8192 is outside the verified rule's RSA-permitted set `{3072, 4096}`. This confirms the reported InvalidKeySize constraint violation. [KG-001, KG-002, KG-003, KG-004]

## Confirmed facts

- `ScepClient.CertReq` uses the governed JCA type `java.security.KeyPairGenerator` and requests the RSA algorithm.
- `CertReq` initializes the RSA key-pair generator with its `isKeyLen` method parameter before invoking `genKeyPair()`.
- In one measured application run, the value 8192 reached the governed key-size call at `ScepClient.java:125`.
- The observed 8192-bit RSA initialization does not meet the supplied KeyPairGenerator specification's RSA key-size condition, which permits only 3072 or 4096.
- The generated key pair's public key is used in certificate and PKCS#10 request construction, while its private key is used for signing, SCEP enrollment, and the returned response object.
- The supplied repository contains two resolved callers of `ScepClient.CertReq`: `CertInstaller` and `ScepFragment`.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which provider and provider version the runtime selects for `KeyPairGenerator.getInstance("RSA")`.
- Whether the observed 8192 value originated from the interactive spinner flow, application restrictions, or another runtime configuration source.
- Whether the selected provider accepts RSA initialization at 8192 bits and whether `genKeyPair()` completed successfully in the measured run.
- Whether the enrollment CA or deployment policy has an RSA key-size requirement beyond the supplied KeyPairGenerator specification.
- Whether keys generated through this path are accepted by all downstream certificate, keystore, and enrollment consumers after any key-size change.

## Predicate assessment

### `The key-pair generator algorithm is in the specification allowlist.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The target source obtains `java.security.KeyPairGenerator` with the literal algorithm `"RSA"`, and the specification allowlist includes RSA.

### `The KeyPairGenerator usage follows the required Get, Init, Gen order.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. `KeyPairGenerator.getInstance("RSA")` precedes `keyGen.initialize(isKeyLen)`, which precedes `keyGen.genKeyPair()` in `CertReq`. The specification requires Get → Init → Gen.

### `The integer key size used for RSA initialization is one of the specification-permitted values {3072, 4096}.` — violated (the requirement does not hold)

Evidence IDs: RUN-001, SPEC-001. The runtime measurement records that 8192 reached the governed initialization call. The governing specification restricts RSA integer key sizes to 3072 or 4096, and 8192 is not in that set.

### `The generated key pair is produced through a usage satisfying all applicable KeyPairGenerator specification constraints.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, RUN-001, SPEC-001. Although the source has the required Get, Init, Gen sequence, the measured RSA initialization size does not satisfy the applicable RSA key-size constraint. Therefore this usage cannot establish the specification's compliant generated-key-pair assurance.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The generated key pair is produced through a usage satisfying all applicable KeyPairGenerator specification constraints.**
  Although the source has the required Get, Init, Gen sequence, the measured RSA initialization size does not satisfy the applicable RSA key-size constraint. Therefore this usage cannot establish the specification's compliant generated-key-pair assurance.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Keep provider-neutral `KeyPairGenerator.getInstance("RSA")` usage and enforce the supplied rule's RSA integer-key-size set `{3072, 4096}` at the configuration/initialization boundary. Align the resolved spinner and application-restriction paths with that boundary validation. A deployment reviewer must approve which permitted size is used for enrollment; do not pin a provider.

- `ScepClient.CertReq` uses the governed JCA type `java.security.KeyPairGenerator` and requests the RSA algorithm.
- `CertReq` initializes the RSA key-pair generator with its `isKeyLen` method parameter before invoking `genKeyPair()`.
- In one measured application run, the value 8192 reached the governed key-size call at `ScepClient.java:125`.
- The observed 8192-bit RSA initialization does not meet the supplied KeyPairGenerator specification's RSA key-size condition, which permits only 3072 or 4096.
- The generated key pair's public key is used in certificate and PKCS#10 request construction, while its private key is used for signing, SCEP enrollment, and the returned response object.
- The supplied repository contains two resolved callers of `ScepClient.CertReq`: `CertInstaller` and `ScepFragment`.

## Forward compatibility

**Status:** `unknown`

Claim IDs: KG-001, KG-002, KG-003, KG-004, KG-005, KG-006

**Strategy:** Keep provider-neutral `KeyPairGenerator.getInstance("RSA")` usage and enforce the supplied rule's RSA integer-key-size set `{3072, 4096}` at the configuration/initialization boundary. Align the resolved spinner and application-restriction paths with that boundary validation. A deployment reviewer must approve which permitted size is used for enrollment; do not pin a provider.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/KeyPairGenerator.html) — Documents `KeyPairGenerator` construction, initialization, key generation, `InvalidParameterException` for unsupported integer sizes, and the recommendation to initialize explicitly because defaults may vary or change.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Documents RSA key-generation strength semantics and required RSA generation support at 1024, 2048, 3072, and 4096 bits for Java SE 25 implementations.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Recommends avoiding explicit provider selection for general portability and documents SunRsaSign's RSA default and supported range.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/KeyPair.html) — Documents that `KeyPair` contains public and private keys.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/Key.html) — Documents `Key.getFormat()`/`getEncoded()` and that they may return `null` when encoding is unsupported.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/KeyPairGenerator.crysl) — Declares `SPEC java.security.KeyPairGenerator`; event patterns for `getInstance`, `initialize`, `generateKeyPair`, and `genKeyPair`; order `Get, Init, Gen`; and the RSA condition limiting `keysize` to 4096 or 3072 when the bound algorithm is RSA.
- [official](https://www.rfc-editor.org/rfc/rfc8894.html) — RFC 8894 specifies SCEP. PKCSReq and RenewalReq carry PKCS #10 requests with required subject and public-key material, but the RFC does not require RSA or fix an RSA key size.
- [official](https://www.rfc-editor.org/info/rfc2986) — RFC 2986 requires subjectPKInfo containing an algorithm identifier and subject public key, with an extensible algorithm set, rather than a fixed RSA key-size requirement.
