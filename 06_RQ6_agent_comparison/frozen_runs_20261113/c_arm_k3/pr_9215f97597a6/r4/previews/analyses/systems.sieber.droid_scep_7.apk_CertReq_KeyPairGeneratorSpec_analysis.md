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

The RSA KeyPairGenerator.initialize(int) call received 8192 bits in the measured run, outside the rule’s RSA allowlist of 3072 and 4096 bits. The shared method does not validate the caller-supplied size before initialization; the manual selector also offers other sizes outside that allowlist (C1–C3; SRC-001, RUN-001, SPEC-001).

## Confirmed facts

- The reported call is java.security.KeyPairGenerator.initialize(int), with the algorithm requested as RSA.
- The default RSA length resource is 4096; the manual selection list also contains 1024, 2048 and 8192.
- The measured 8192 value violates the supplied CrySL RSA allowlist, but the measurement does not establish a Java exception, successful key generation, or cryptographic compromise.
- The repository has two resolved direct CertReq callers: ScepFragment and CertInstaller.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which caller and configuration produced the measured 8192 value?
- Which provider was selected, and did initialization and generation succeed in that run?
- What key sizes does the configured enrollment server accept?
- Which immutable CrySL rule-pack revision was used for the reported run?

## Predicate assessment

### `The generator uses an algorithm permitted by the rule.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The factory call requests RSA, which is on the rule's allowlist.

### `The generator is obtained, initialized, and then used to generate a key pair.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001, SEQ-001. The same keyGen variable is used in Get → Init → Gen source order.

### `Every RSA integer key size reaching initialization is one of 3072 or 4096 bits.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, RUN-001, SPEC-001, WEB-003. A runtime measurement recorded 8192 at the initialization call. The supplied CrySL rule admits only 3072 and 4096 for RSA integer initialization.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Keep RSA key-size selection explicit. Permit the rule’s 3072- and 4096-bit sizes at the common initialization boundary, retain the existing 4096-bit default, and reject unsupported configured sizes rather than silently substituting another size.

- The reported call is java.security.KeyPairGenerator.initialize(int), with the algorithm requested as RSA.
- The default RSA length resource is 4096; the manual selection list also contains 1024, 2048 and 8192.
- The measured 8192 value violates the supplied CrySL RSA allowlist, but the measurement does not establish a Java exception, successful key generation, or cryptographic compromise.
- The repository has two resolved direct CertReq callers: ScepFragment and CertInstaller.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C3, C4

**Strategy:** Keep RSA key-size selection explicit. Permit the rule’s 3072- and 4096-bit sizes at the common initialization boundary, retain the existing 4096-bit default, and reject unsupported configured sizes rather than silently substituting another size.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/KeyPairGenerator.html) — Explicit initialization is recommended; integer key sizes are in bits and unsupported sizes can raise InvalidParameterException.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/KeyPairGenerator.html) — Java SE 8 requires RSA generator support for 1024 and 2048 bits.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/KeyPairGenerator.crysl) — The rule declares the KeyPairGenerator API and permits RSA integer keysize values 4096 or 3072.
- [official](https://csrc.nist.gov/pubs/sp/800/131/a/r2/final) — RSA moduli of at least 2048 bits are acceptable for digital-signature generation under the publication's applicable conditions.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/spec/X509EncodedKeySpec.html) — X509EncodedKeySpec describes an X.509 SubjectPublicKeyInfo representation.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/spec/PKCS8EncodedKeySpec.html) — PKCS8EncodedKeySpec describes a PKCS #8 encoded private-key representation.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/Key.html) — Key.getEncoded() may return null.
- [official](https://www.rfc-editor.org/rfc/rfc8894.html) — SCEP calls for adequate asymmetric key lengths and permits a certificate authority to apply its own policies.
- [official](https://www.iana.org/assignments/scep) — The registered certificate-request message types include PKCSReq and RenewalReq, not CertReq.
