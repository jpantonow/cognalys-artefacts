<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `getFingerprint`

**Project:** `eu.faircode.email_2322.apk`  
**Class:** `eu.faircode.email.Helper`  
**Specification:** `MessageDigestSpec`  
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

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA1

## Confirmed cause

The default getFingerprint(Context) overload supplies SHA1 to the overload that resolves java.security.MessageDigest and calls MessageDigest.getInstance(hash); SHA1 violates the MessageDigestSpec algorithm-membership constraint.

## Confirmed facts

- The target source resolves MessageDigest to java.security.MessageDigest and invokes MessageDigest.getInstance(hash).
- SHA1 reached the governed factory call in the measured runs.
- SHA1 does not satisfy the supplied MessageDigestSpec algorithm allow-list.
- The target method hashes the first package-signature byte array and returns its uppercase hexadecimal digest representation when successful.
- The no-algorithm getFingerprint overload supplies SHA1 to the target overload.
- The examined repository analysis identifies two comparison consumers for the returned fingerprint value and does not classify a recognized consumer as persisted or transmitted.

## Unsupported hypotheses

None reported.

## Missing evidence

- What source produces the comparison operands named signed and fingerprint at the identified comparison sites?
- Whether either comparison operand comes from persistence, an Android resource, a network response, another application, an earlier release, or an external protocol.
- Whether the digest-derived fingerprint has consumers outside the recognized static-analysis flow.
- Whether the comparison result controls an authentication, integrity, signing, installation, identity, or other security-relevant decision.
- Which Android versions and security providers are deployment targets, and whether they support candidate governed algorithm names.
- Whether values other than SHA1 can reach the hash parameter in executions not represented by the supplied overload and runtime measurements.

## Predicate assessment

### `The MessageDigest factory algorithm is one of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SUP-001, SPEC-001, RUN-001. The resolved one-argument factory call receives the hash parameter. The supplied overload delegates with the literal "SHA1", and runtime measurement recorded SHA1 reaching this governed call. SHA1 is outside the specification allow-list.

### `Each digest computation follows MessageDigest acquisition with a permitted digest-computation branch.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The target method resolves MessageDigest from the java.security.MessageDigest import, obtains an instance, and then invokes digest(cert) on that instance. The specification permits digest(byte[]) after Get without a preceding explicit update.

### `The digest input is supplied as the byte representation of the first package signature.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The method assigns info.signatures[0].toByteArray() to cert and passes cert to digest(cert).

### `The method returns an uppercase two-hex-character-per-byte rendering of the computed digest when no Throwable is thrown.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The returned StringBuilder is populated by iterating over digest bytes and appending String.format("%02X", b).

### `The digest-derived value is used only within an internal, recomputed in-process discriminator contract.` — unknown (the evidence does not decide)

Evidence IDs: FLOW-001, SUP-001, SRC-001. The supplied evidence identifies comparison consumers, but does not provide the complete comparison-site implementations, the origin of the compared values, or a complete external-contract inventory. The method name and certificate input do not establish that both comparison values are recomputed by the same code path.

### `The digest-derived value has no persisted, transmitted, protocol, identity, or security-sensitive consumer.` — unknown (the evidence does not decide)

Evidence IDs: FLOW-001, SUP-001. The consumer analysis reports no recognized persisted or transmitted consumer, but explicitly limits its reachability and consumer recognition. The supplied source does not establish the absence of all such consumers or the purpose of the comparisons.

### `Changing the digest algorithm preserves every value contract of the digest-derived string.` — unknown (the evidence does not decide)

Evidence IDs: FLOW-001, SUP-001, WEB-001, WEB-002. The supplied material does not establish the expected-value producer for the identified comparisons, any prior-release compatibility requirement, or any external consumer. The documented digest algorithms also have different output lengths.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Replace the SHA1 default supplied by the delegating overload with the governed SHA-256 algorithm, while preserving the existing method signatures, return type, discriminator behavior, and the existing number of digest bytes rendered into the result as required by the conditional policy. Add coverage for unchanged-versus-changed discriminator outcomes. The resulting algorithm/value-format compatibility must be reviewed before publication because the compared-value producer and all consumers are not established.

- The target source resolves MessageDigest to java.security.MessageDigest and invokes MessageDigest.getInstance(hash).
- SHA1 reached the governed factory call in the measured runs.
- SHA1 does not satisfy the supplied MessageDigestSpec algorithm allow-list.
- The no-algorithm getFingerprint overload supplies SHA1 to the target overload.
- The examined repository analysis identifies two comparison consumers for the returned fingerprint value and does not classify a recognized consumer as persisted or transmitted.
- The evidence does not establish that changing the algorithm preserves all consumers' expected values.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C-001, C-002, C-003, C-005, C-006, C-008

**Strategy:** Replace the SHA1 default supplied by the delegating overload with the governed SHA-256 algorithm, while preserving the existing method signatures, return type, discriminator behavior, and the existing number of digest bytes rendered into the result as required by the conditional policy. Add coverage for unchanged-versus-changed discriminator outcomes. The resulting algorithm/value-format compatibility must be reviewed before publication because the compared-value producer and all consumers are not established.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — Documents `MessageDigest` computation semantics and its `getInstance`, `update`, and `digest` APIs.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Lists SHA-1 and SHA-2 message-digest names and their output sizes, and explains the scope of required-algorithm requirements.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Documents the Java SE 8 required `MessageDigest` algorithm set.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — Recommends transitioning away from SHA-1, identifies SHA-2/SHA-3 alternatives, and encourages SHA-256 at minimum where interoperability is required.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — Declares `SPEC java.security.MessageDigest`, the `getInstance`/`update`/`digest` events, the SHA-2 allow-list constraint, additional bounds constraints, and the order expression.
- [official](https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html) — The supplied imports do not declare or otherwise identify an arbitrary simple-name identifier `hash`.
- [official](https://developer.android.com/reference/java/security/MessageDigest) — The relevant `getInstance` overload takes a `String` algorithm name and has documented provider lookup and exception behavior.
- [official](https://docs.oracle.com/en/java/javase/17/docs/specs/security/standard-names.html) — `SHA-1` is the standard hyphenated SHA-1 message-digest name; `SHA1` is not listed as a standard name.
