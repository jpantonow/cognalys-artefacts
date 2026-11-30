<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `fingerprint`

**Project:** `org.primftpd.debug_71.apk`  
**Class:** `org.primftpd.util.KeyFingerprintProvider`  
**Specification:** `MessageDigestSpec`  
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

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

The MD5 literal supplied by calcPubkeyFingerprints reaches KeyFingerprintProvider.fingerprint and is forwarded as hashAlgo to java.security.MessageDigest.getInstance. MD5 is outside the MessageDigestSpec allow-list {SHA-256, SHA-384, SHA-512}.

## Confirmed facts

- KeyFingerprintProvider.fingerprint acquires a java.security.MessageDigest using hashAlgo, updates it with encoded public-key bytes, completes the digest, and returns formatted and Base64 representations of the digest bytes.
- calcPubkeyFingerprints invokes fingerprint on each encoded public key with MD5, SHA-1, and SHA-256.
- The MD5 and SHA-1 fingerprint acquisitions violate the verified MessageDigestSpec algorithm-membership constraint, while the SHA-256 acquisition satisfies it.
- The formatted fingerprint values are displayed by KeysFingerprintsFragment for several host-key algorithms.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether MD5 or SHA-1 fingerprint values must remain available for compatibility with external clients, stored values, prior releases, or a protocol.
- Whether the fingerprint values influence authentication, host-key verification, integrity verification, or any other security decision.
- Whether consumers outside the examined scope persist, transmit, export, or compare the formatted or Base64 fingerprint representations.
- Whether all relevant UI, service, and external consumers can handle a changed digest length or changed fingerprint representation.

## Predicate assessment

### `Each java.security.MessageDigest acquisition in fingerprint selects an algorithm in the specification allow-list {SHA-256, SHA-384, SHA-512}.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, CALL-001, CALL-002, CALL-003. calcPubkeyFingerprints calls fingerprint with the literals MD5, SHA-1, and SHA-256. fingerprint passes its hashAlgo parameter to MessageDigest.getInstance(hashAlgo). MD5 and SHA-1 are outside the verified specification allow-list.

### `The fingerprint invocation supplied with MD5 selects an algorithm in the specification allow-list.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, CALL-002, SPEC-001. The resolved call at line 110 passes MD5 to fingerprint, and fingerprint forwards hashAlgo to MessageDigest.getInstance. MD5 is not among SHA-256, SHA-384, or SHA-512.

### `The fingerprint invocation supplied with SHA-1 selects an algorithm in the specification allow-list.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, CALL-003, SPEC-001. The resolved call at line 117 passes SHA-1 to fingerprint, and fingerprint forwards hashAlgo to MessageDigest.getInstance. SHA-1 is not among SHA-256, SHA-384, or SHA-512.

### `The fingerprint invocation supplied with SHA-256 selects an algorithm in the specification allow-list.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, CALL-001, SPEC-001. The resolved call at line 124 passes SHA-256 to fingerprint, which forwards hashAlgo to MessageDigest.getInstance. SHA-256 is a member of the specification allow-list.

### `The MessageDigest receiver in fingerprint follows the modeled acquisition, update, and completion order.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The method obtains a MessageDigest with getInstance(hashAlgo), calls update(pubKeyEnc) on that receiver, then calls digest() on the same receiver. The verified specification permits Get followed by one or more Update events and DigestAfterUpdate.

### `The MessageDigest calls in fingerprint are calls on the governed java.security.MessageDigest type.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source imports java.security.MessageDigest, declares md as MessageDigest, and invokes getInstance, update, and digest through that type; the verified specification governs java.security.MessageDigest.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not apply the conditional internal-recomputed-digest migration. A compatible strategy must first be authorized for this fingerprint/display usage and must preserve, deliberately retain alongside, or explicitly retire the legacy MD5 representation and any consumers that rely on it.

- KeyFingerprintProvider.fingerprint acquires a java.security.MessageDigest using hashAlgo, updates it with encoded public-key bytes, completes the digest, and returns formatted and Base64 representations of the digest bytes.
- calcPubkeyFingerprints invokes fingerprint on each encoded public key with MD5, SHA-1, and SHA-256.
- The MD5 and SHA-1 fingerprint acquisitions violate the verified MessageDigestSpec algorithm-membership constraint, while the SHA-256 acquisition satisfies it.
- The formatted fingerprint values are displayed by KeysFingerprintsFragment for several host-key algorithms.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004

**Strategy:** Do not apply the conditional internal-recomputed-digest migration. A compatible strategy must first be authorized for this fingerprint/display usage and must preserve, deliberately retain alongside, or explicitly retire the legacy MD5 representation and any consumers that rely on it.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — Official Java API documentation for `java.security.MessageDigest`.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Oracle Java Security Standard Algorithm Names specification.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Official Java SE 8 `MessageDigest` API documentation.
- [official](https://docs.oracle.com/en/java/javase/27/security/java-cryptography-architecture-jca-reference-guide.html) — Oracle Java Cryptography Architecture Reference Guide.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Oracle Providers documentation.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — CROSSINGTUD Crypto-API-Rules `MessageDigest.crysl` source.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/jls/jls-7.html) — An ordinary import declaration imports a named type, while a static import declaration imports accessible static members; the provided imports do not declare `hashAlgo`.
- [official](https://developer.android.com/reference/java/security/MessageDigest) — `MessageDigest.getInstance(String algorithm)` accepts an algorithm-name String and Android documents supported digest algorithms including MD5 and SHA-256/SHA-384/SHA-512, subject to API-level availability.
- [official](https://docs.oracle.com/en/java/javase/20/docs/specs/security/standard-names.html) — `MD5` is a standard MessageDigest algorithm name and is identified as the MD5 algorithm defined in RFC 1321.
