<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `calculateChildType`

**Project:** `com.vrem.wifianalyzer_71.apk`  
**Class:** `com.vrem.wifianalyzer.wifi.accesspoint.AccessPointsAdapterData`  
**Specification:** `MessageDigestSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_FINDING_NO_SAFE_FIX`

## Interpretation

The detector violation was confirmed, but the available evidence does not support a safe automatic code change. This is not classified as a false positive.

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

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

The governed java.security.MessageDigest factory invocation uses the literal "MD5", which is outside MessageDigestSpec's required SHA-256/SHA-384/SHA-512 allow-list.

## Confirmed facts

- AccessPointsAdapterData.calculateChildType acquires java.security.MessageDigest with the literal algorithm value "MD5".
- The reviewed method updates the acquired digest with the main activity package-name bytes, completes the digest, and returns the digest byte array's contentHashCode; failures fall back to TYPE1.
- The verified MessageDigestSpec governs java.security.MessageDigest and requires the factory algorithm to be SHA-256, SHA-384, or SHA-512.
- MD5 reached the governed call at AccessPointsAdapterData.kt:67 in each of 99 measured application runs.
- The known consumer of the digest-derived integer is a source-defined fixed-value discriminator that determines whether configuration.size receives SIZE_MAX or SIZE_MIN.
- GraphWrapper.calculateGraphType contains a separate MD5 digest computation over the package name with the same digest-to-contentHashCode derivation shape.

## Unsupported hypotheses

None reported.

## Missing evidence

- What values of mainActivity.packageName occur in deployed variants, and which TYPE constant, if any, the resulting MD5-derived contentHashCode is intended to match.
- Why TYPE1, TYPE2, and TYPE3 have their specific values and whether they encode values from an earlier release or another compatibility boundary.
- Whether any unexamined historical, reflective, packaged, or external consumer depends on the existing discriminator outcome.
- Whether the deployed Android provider configuration supports a chosen governed algorithm under all supported runtime environments.
- Whether the similar GraphWrapper MD5 computation is governed by the same behavioral contract or merely shares an implementation pattern.

## Predicate assessment

### `The MessageDigest factory algorithm is one of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The reviewed method imports java.security.MessageDigest and calls MessageDigest.getInstance with the literal "MD5". MD5 is not in the verified specification's allow-list. A runtime measurement also recorded MD5 reaching the governed call in 99 observed runs.

### `On the normal digest-computation path, a MessageDigest Get event occurs before update and digest events on the acquired digest instance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. calculateChildType uses with(MessageDigest.getInstance("MD5")), then invokes update with packageName bytes, followed by digest(). This is the Get → Update → DigestAfterUpdate order modeled by the specification.

### `The digest-derived value is consumed as an in-process value passed to type for comparison with source-defined TYPE constants.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, CALL-001, FLOW-001, SRC-003. calculateChildType returns digest.contentHashCode(); update passes that result to type; and type compares it with TYPE1, TYPE2, and TYPE3 before selecting SIZE_MAX or SIZE_MIN. The constants are declared in repository source.

### `Within the examined bounded static consumer flow, the digest-derived value has no identified persisted or transmitted consumer.` — confirmed (the requirement holds)

Evidence IDs: FLOW-001. The consumer analysis classifies the result flow as fixed-value comparison and records persisted=false and transmitted=false. Its stated bound is lexical tracking through resolved calls, returns, assignments, and arguments up to five hops, so this conclusion is scoped to that examined flow.

### `All compatibility-relevant consumers and any cross-release or external contract for the digest-derived value are internal to the reviewed repository and can change consistently.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-003, FLOW-001. The examined flow identifies an internal fixed-value comparison, but the supplied scope explicitly leaves the external contract unknown. The source does not establish the provenance or compatibility meaning of TYPE1, TYPE2, and TYPE3, including whether they encode prior-release values.

### `The digest operation performs a security-sensitive function such as authentication, integrity verification, password storage, key derivation, or signature processing.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, FLOW-001. The established use is a digest-derived integer that selects a configuration size through fixed-value comparison. No supplied evidence establishes a security function, but bounded source evidence cannot establish that no security-relevant dependency exists elsewhere.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Migrate the governed factory call from MD5 to SHA-256 while retaining the method signature, integer return type, and legacy count of digest bytes folded into the discriminator. Recompute and synchronize the repository-owned TYPE comparison values for the same package-name inputs before release; do not introduce persistence or transmission of the derived value. The resulting discriminator mapping requires review because the supplied evidence does not establish whether those constants encode a historical-release or external compatibility contract.

- AccessPointsAdapterData.calculateChildType acquires java.security.MessageDigest with the literal algorithm value "MD5".
- The reviewed method updates the acquired digest with the main activity package-name bytes, completes the digest, and returns the digest byte array's contentHashCode; failures fall back to TYPE1.
- The verified MessageDigestSpec governs java.security.MessageDigest and requires the factory algorithm to be SHA-256, SHA-384, or SHA-512.
- The known consumer of the digest-derived integer is a source-defined fixed-value discriminator that determines whether configuration.size receives SIZE_MAX or SIZE_MIN.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-005

**Strategy:** Migrate the governed factory call from MD5 to SHA-256 while retaining the method signature, integer return type, and legacy count of digest bytes folded into the discriminator. Recompute and synchronize the repository-owned TYPE comparison values for the same package-name inputs before release; do not introduce persistence or transmission of the derived value. The resulting discriminator mapping requires review because the supplied evidence does not establish whether those constants encode a historical-release or external compatibility contract.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; callers obtain an instance, update it or use `digest(byte[])`, and complete it with `digest`. Provider availability affects `getInstance`; SHA-256 and SHA-384 are required platform algorithms while SHA-512 is not stated as universally required.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5, SHA-256, SHA-384, and SHA-512 have documented output sizes of 128, 256, 384, and 512 bits, respectively.
- [official](https://docs.oracle.com/en/java/javase/25/security/security-developer-guide.pdf) — Use standard algorithm names because provider aliases may differ; algorithm choice should be based on current guidance and task appropriateness.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Oracle JDK 25 documents MD5, SHA-256, SHA-384, and SHA-512 among SUN-provider `MessageDigest` algorithms.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is scoped as `SPEC java.security.MessageDigest`; it models specified `getInstance`, `update`, and `digest` patterns and constrains `algorithm` to `SHA-256`, `SHA-384`, or `SHA-512`.
- [official](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-131Ar2.pdf) — NIST SP 800-131A Rev. 2 identifies SHA-2-family hash functions, including SHA-256, SHA-384, and SHA-512, as acceptable for hash-function applications within its stated guidance.
- [official](https://www.rfc-editor.org/rfc/rfc1321.html) — RFC 1321 specifies MD5 as a message-digest algorithm that produces a 128-bit (16-byte) digest from an arbitrary-length input.
