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

The RSA generator is initialized with the measured integer value 8192, outside the rule's allowed values of 3072 and 4096. The same call accepts manual and managed inputs without a size check; the manual choices also include 1024 and 2048. This establishes the constraint violation, not a provider exception or compromise. [C2, C4; RUN-001, SRC-001, SRC-002, SRC-003, SUP-001, SPEC-001]

## Confirmed facts

- CertReq requests an RSA KeyPairGenerator without explicitly naming its provider, after registering a BouncyCastle provider.
- The governed initialization call received 8192 in one measured run.
- The manual spinner includes 8192, but the measurement does not identify it as the source of the observed value.
- The reported CrySL policy permits RSA integer sizes 3072 and 4096; it is not established as a universal provider-acceptance or security rule.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which caller and input source supplied 8192 in the measured run?
- Which provider was selected, did initialization and generation complete, and did the configured SCEP server accept the request?
- What RSA key-size policy, if any, does the configured certificate authority impose?
- Which immutable CrySL rule-pack revision and analyzer version produced the report?

## Predicate assessment

### `The generator uses an algorithm permitted by the rule.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source requests RSA, which is in the rule's allowlist.

### `The tracked generator is obtained, initialized, and then used to generate a key pair.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001, SEQ-001. The same keyGen variable is used in that source order. This does not establish that every call completes successfully.

### `An RSA integer initialization uses a key size of 3072 or 4096.` — violated (the requirement does not hold)

Evidence IDs: RUN-001, SRC-001, SPEC-001. The measured call received 8192 in one run, outside the rule's allowlist. This is a rule constraint failure, not proof of a provider exception or cryptographic compromise.

### `Manual RSA key-size choices passed to initialization are restricted to the rule's allowed values.` — violated (the requirement does not hold)

Evidence IDs: SUP-001, SRC-003, SRC-001, SPEC-001. The spinner offers 1024, 2048, 4096, and 8192; the selected item is parsed and forwarded without a size check. Only 4096 is in the rule's RSA allowlist.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Validate RSA sizes centrally against 3072 and 4096, align the manual choices, and report unsupported configured sizes rather than silently substituting a different size. Preserve existing key and pending-enrollment handling.

- CertReq requests an RSA KeyPairGenerator without explicitly naming its provider, after registering a BouncyCastle provider.
- The governed initialization call received 8192 in one measured run.
- The manual spinner includes 8192, but the measurement does not identify it as the source of the observed value.
- The reported CrySL policy permits RSA integer sizes 3072 and 4096; it is not established as a universal provider-acceptance or security rule.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C3, C4

**Strategy:** Validate RSA sizes centrally against 3072 and 4096, align the manual choices, and report unsupported configured sizes rather than silently substituting a different size. Preserve existing key and pending-enrollment handling.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/KeyPairGenerator.html) — Explicit initialization is recommended; integer key sizes are in bits and unsupported sizes can raise InvalidParameterException.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/KeyPairGenerator.html) — Java SE 8 requires RSA generator support for 1024 and 2048 bits.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/KeyPairGenerator.crysl) — The rule declares the KeyPairGenerator API and permits RSA integer keysize values 4096 or 3072.
- [official](https://csrc.nist.gov/pubs/sp/800/131/a/r2/final) — RSA moduli of at least 2048 bits are acceptable for digital-signature generation under the publication's applicable conditions.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/spec/X509EncodedKeySpec.html) — X509EncodedKeySpec describes an X.509 SubjectPublicKeyInfo representation.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/spec/PKCS8EncodedKeySpec.html) — PKCS8EncodedKeySpec describes a PKCS #8 encoded private-key representation.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/Key.html) — Key.getEncoded() may return null.
- [official](https://www.rfc-editor.org/rfc/rfc8894.html#section-7.1) — SCEP requires adequate symmetric and asymmetric key lengths.
- [official](https://www.rfc-editor.org/rfc/rfc8894.html#section-2.1.2) — A SCEP certificate authority may apply its own policies to requests.
