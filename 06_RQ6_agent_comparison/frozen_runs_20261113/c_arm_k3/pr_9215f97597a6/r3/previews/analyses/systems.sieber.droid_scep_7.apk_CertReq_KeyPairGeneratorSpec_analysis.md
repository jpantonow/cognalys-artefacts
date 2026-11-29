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

The RSA KeyPairGenerator receives the caller-supplied integer size without validation; 8192 reached initialize in a run, outside the rule’s {3072, 4096} constraint (C1, C2; SRC-001, RUN-001, SPEC-001).

## Confirmed facts

- The reported call uses java.security.KeyPairGenerator with algorithm RSA and the integer initialize overload.
- The observed 8192-bit argument does not meet the supplied CrySL RSA size constraint; this does not by itself establish a provider exception or compromise.
- Bouncy Castle is added as a provider, but the RSA getInstance call does not name a provider.
- The supplied spinner resource offers 1024, 2048, 4096, and 8192; the default RSA length resource is 4096.
- The runtime measurement does not establish which source path supplied 8192 or whether generation succeeded.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which caller and configured value produced the measured 8192 in the observed run?
- Which provider was selected, and did initialization and key generation succeed in that run?
- Which RSA key sizes does the configured SCEP certificate authority accept?
- Which immutable CrySL rule-pack revision and analyzer version produced the report?

## Predicate assessment

### `The generator is obtained with an algorithm allowed by the rule.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source requests RSA, which is in the rule's allowlist.

### `The tracked generator is obtained, initialized, and then used to generate a key pair.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SEQ-001, SPEC-001. The same local generator is used in Get → Init → Gen source order.

### `The integer RSA key size passed to initialization is 3072 or 4096 bits.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, RUN-001, SPEC-001, WEB-003. A runtime measurement records 8192 at the initialization call, outside the rule's RSA allowlist. Other executions may supply different values.

### `The selected provider supports 8192-bit RSA initialization.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, RUN-001, WEB-001. The source does not select a provider explicitly, and the runtime measurement does not establish whether initialization succeeded.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Restrict RSA initialization to the rule’s 3072- and 4096-bit values, update the selectable sizes, and explicitly handle unsupported managed-configuration values rather than silently substituting a different size. Preserve existing pending and installed keys.

- The reported call uses java.security.KeyPairGenerator with algorithm RSA and the integer initialize overload.
- The observed 8192-bit argument does not meet the supplied CrySL RSA size constraint; this does not by itself establish a provider exception or compromise.
- Bouncy Castle is added as a provider, but the RSA getInstance call does not name a provider.
- The supplied spinner resource offers 1024, 2048, 4096, and 8192; the default RSA length resource is 4096.
- The runtime measurement does not establish which source path supplied 8192 or whether generation succeeded.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C3, C4, C5

**Strategy:** Restrict RSA initialization to the rule’s 3072- and 4096-bit values, update the selectable sizes, and explicitly handle unsupported managed-configuration values rather than silently substituting a different size. Preserve existing pending and installed keys.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/KeyPairGenerator.html) — Explicit initialization is recommended; integer key sizes are in bits and unsupported sizes can raise InvalidParameterException.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/KeyPairGenerator.html) — Java SE 8 requires RSA generator support for 1024 and 2048 bits.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/KeyPairGenerator.crysl) — The rule declares the KeyPairGenerator API and permits RSA integer keysize values 4096 or 3072.
- [official](https://csrc.nist.gov/pubs/sp/800/131/a/r2/final) — RSA moduli of at least 2048 bits are acceptable for digital-signature generation under the publication's applicable conditions.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/spec/X509EncodedKeySpec.html) — X509EncodedKeySpec describes an X.509 SubjectPublicKeyInfo representation.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/spec/PKCS8EncodedKeySpec.html) — PKCS8EncodedKeySpec describes a PKCS #8 encoded private-key representation.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/Key.html) — Key.getEncoded() may return null.
- [official](https://www.rfc-editor.org/rfc/rfc8894.html) — SCEP requires adequate asymmetric key lengths but does not prescribe a numeric RSA key size in §7.1 or for the subject public key in the described request format.
