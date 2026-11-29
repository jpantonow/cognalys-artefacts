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

The RSA KeyPairGenerator is initialized with a measured 8192-bit argument, outside the rule's permitted 3072- and 4096-bit values. The same constraint also excludes selectable 1024- and 2048-bit values. The reported Get → Init → Gen order is satisfied. [C-002, C-003, RUN-001, SRC-001, SRC-003, SUP-001, SPEC-001]

## Confirmed facts

- CertReq requests a JCA RSA KeyPairGenerator without naming its provider, after adding a BouncyCastleProvider.
- The runtime measurement records 8192 at the governed initialization call in one run.
- The spinner resource includes 8192 and the configured default RSA length resource is 4096.

## Unsupported hypotheses

- The spinner is a possible source of an 8192 argument, but the measurement does not identify its actual source.

## Missing evidence

- Which caller and source supplied 8192 in the measured run?
- Which provider was selected, and did initialization and generation succeed in that run?
- What RSA key sizes does the configured enrollment server accept?

## Predicate assessment

### `The RSA generator follows Get → Init → Gen order.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001, SEQ-001. The same keyGen variable is obtained, initialized, and then used for generation in that source order, when execution reaches each call.

### `The selected generator algorithm is in the rule's allowlist.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The factory call requests RSA, which is allowed.

### `The RSA key size passed to initialize in the measured execution is 3072 or 4096 bits.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, RUN-001, SPEC-001, WEB-003. The measured argument was 8192, outside the CrySL RSA allowlist. This establishes a rule violation for that execution, not a provider exception or compromise.

### `Every RSA key-size choice offered by the enrollment spinner satisfies the CrySL RSA size constraint.` — violated (the requirement does not hold)

Evidence IDs: SUP-001, SRC-003, SRC-001, SPEC-001. The spinner resource offers 1024, 2048, 4096, and 8192; only 4096 is in the rule's RSA allowlist. The request path passes the parsed selection to CertReq.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Keep the 4096-bit default and expose only rule-permitted RSA sizes for new requests. Reject unsupported configured sizes explicitly rather than silently replacing them, especially without downgrading an 8192-bit request.

- CertReq requests a JCA RSA KeyPairGenerator without naming its provider, after adding a BouncyCastleProvider.
- The runtime measurement records 8192 at the governed initialization call in one run.
- The spinner resource includes 8192 and the configured default RSA length resource is 4096.
- The spinner is a possible source of an 8192 argument, but the measurement does not identify its actual source.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C-001, C-002, C-003, C-004

**Strategy:** Keep the 4096-bit default and expose only rule-permitted RSA sizes for new requests. Reject unsupported configured sizes explicitly rather than silently replacing them, especially without downgrading an 8192-bit request.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/KeyPairGenerator.html) — Explicit initialization is recommended; integer key sizes are in bits and unsupported sizes can raise InvalidParameterException.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/KeyPairGenerator.html) — Java SE 8 requires RSA generator support for 1024 and 2048 bits.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/KeyPairGenerator.crysl) — The rule declares the KeyPairGenerator API and permits RSA integer keysize values 4096 or 3072.
- [official](https://csrc.nist.gov/pubs/sp/800/131/a/r2/final) — RSA moduli of at least 2048 bits are acceptable for digital-signature generation under the publication's applicable conditions.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/spec/X509EncodedKeySpec.html) — X509EncodedKeySpec describes an X.509 SubjectPublicKeyInfo representation.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/spec/PKCS8EncodedKeySpec.html) — PKCS8EncodedKeySpec describes a PKCS #8 encoded private-key representation.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/Key.html) — Key.getEncoded() may return null.
- [official](https://www.rfc-editor.org/rfc/rfc8894.html) — SCEP requires adequate asymmetric key lengths and uses a PKCS #10 request for enrollment.
- [official](https://www.rfc-editor.org/rfc/rfc2986.html) — PKCS #10 carries the subject public-key algorithm and key without fixing a numerical RSA key size.
