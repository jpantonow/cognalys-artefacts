<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `md5Hash`

**Project:** `com.philkes.notallyx.debug_71134.apk`  
**Class:** `com.philkes.notallyx.utils.IOExtensionsKt`  
**Specification:** `MessageDigestSpec`  
**Decision:** `MULTI_FILE_FIX_REQUIRES_POLICY`  
**Review status:** `CONFIRMED_FINDING_REQUIRES_POLICY`

## Interpretation

The affected edit set was identified, but automatic correction requires an explicit behavioral or migration policy.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

The resolved java.security.MessageDigest factory call in InputStream.md5Hash uses the literal algorithm "MD5", which violates MessageDigestSpec's SHA-256/SHA-384/SHA-512 algorithm-membership constraint. [MD-CLAIM-001]

## Confirmed facts

- InputStream.md5Hash constructs a java.security.MessageDigest with the literal algorithm name "MD5" and returns its completed digest bytes.
- The target method incrementally feeds bytes read from its InputStream into the MessageDigest before completing the digest.
- The supplied export path uses the two computed digest values as an in-process discriminator for whether the immediately reopened exported URI has the same digest as the temporary ZIP source.
- The expected value in the examined export comparison is internally recomputed from the source ZIP rather than supplied by an identified external backend or earlier-release value.
- The examined export comparison does not, by itself, establish that this digest use provides authentication or adversarial integrity protection.

## Unsupported hypotheses

- Changing from MD5 to a SHA-2 algorithm would change the digest algorithm and its documented output length relative to MD5; compatibility consequences outside the identified in-process comparison remain unestablished.

## Missing evidence

- Whether every execution of InputStream.md5Hash performs at least one update before digest() depends on the runtime input stream contents and read behavior.
- Whether every update length satisfies the specification's positive-length constraint depends on the runtime value returned by InputStream.read.
- Whether the ExportExtensions md5Hash calls resolve exactly to the IOExtensions overloads remains unresolved by the supplied semantic resolver, which recorded same-name calls without receiver type proof.
- Whether any unexamined consumer persists, transmits, exports, or otherwise depends on the returned digest value is not established by the bounded consumer analysis.
- Whether an external or cross-release MD5 compatibility contract exists is not established.

## Predicate assessment

### `The digest factory call resolves to java.security.MessageDigest.getInstance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The target source imports java.security.MessageDigest and invokes MessageDigest.getInstance("MD5"); the supplied binding analysis also resolves that invocation to java.security.MessageDigest.

### `The selected MessageDigest algorithm belongs to the specification allow-list {SHA-256, SHA-384, SHA-512}.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The governed factory call has the literal argument "MD5", while the verified specification admits only SHA-256, SHA-384, and SHA-512. The runtime measurement also recorded MD5 reaching the governed call in one observed run.

### `A MessageDigest Get event occurs before the method's update and digest operations.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SEQ-001. Within InputStream.md5Hash, MessageDigest.getInstance("MD5") creates the local digest before the loop's digest.update call and the final digest.digest() call.

### `The final digest operation uses a modeled zero-argument digest() overload on the acquired MessageDigest receiver.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source invokes digest.digest() with no arguments after constructing the local MessageDigest. The verified specification models zero-argument digest() as the DigestAfterUpdate form.

### `Each update(byte[], offset, length) invocation satisfies the modeled input-range requirements, including a positive length.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source uses offset 0 and a fixed positive-size buffer, but the length argument is the runtime result of InputStream.read(buffer). The loop excludes -1 but does not statically establish that every supplied bytes value is positive or otherwise establish all runtime range values.

### `Every executed digest() completion is preceded by at least one modeled update operation.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The update is inside a loop controlled by InputStream.read. The supplied source does not establish that every hashed stream has content that causes the loop body to execute before digest() is called.

### `The expected digest used by the export verification is recomputed internally from the current source ZIP bytes during the same export operation.` — confirmed (the requirement holds)

Evidence IDs: SUP-001, FLOW-001. exportAsZip computes sourceMd5 from the temporary ZIP file after writing the export, computes targetMd5 by reopening fileUri, and compares the two values in that method. The expected value is therefore produced in-process rather than supplied by an identified backend, prior release, or protocol peer.

### `The derived digest value is not persisted or transmitted outside the process.` — unknown (the evidence does not decide)

Evidence IDs: FLOW-001, SUP-001. The supplied consumer analysis identifies an in-process comparison and reports no recognized persistence or transmission, but its stated analysis bound says that unrecognized consumers are not evidence that the value remains in memory. The examined scope is therefore insufficient to establish absence beyond that identified flow.

### `The digest comparison implements an adversarial integrity, authentication, or other security-sensitive digest function.` — unknown (the evidence does not decide)

Evidence IDs: SUP-001, SPEC-001, WEB-001, WEB-007. The source establishes a local equality comparison used to detect a failed or unverifiable immediate reopen after export. A MessageDigest equality comparison alone does not establish an authentication or adversarial-integrity construction, and no supplied evidence establishes such a security purpose for this flow.

## Migration assessment

**Usage kind:** `runtime_discriminator`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** A future authorized migration should use SHA-256 while preserving the immediate in-process source-versus-reopened-export comparison. It cannot directly make an md5-named function compute SHA-256 under the supplied policy; it requires explicit rename_safety authorization and a compatible caller migration, or an already-existing correctly named replacement function established from repository source.

- InputStream.md5Hash constructs a java.security.MessageDigest with the literal algorithm name "MD5" and returns its completed digest bytes.
- The supplied export path uses the two computed digest values as an in-process discriminator for whether the immediately reopened exported URI has the same digest as the temporary ZIP source.
- The expected value in the examined export comparison is internally recomputed from the source ZIP rather than supplied by an identified external backend or earlier-release value.
- Changing from MD5 to a SHA-2 algorithm would change the digest algorithm and its documented output length relative to MD5; compatibility consequences outside the identified in-process comparison remain unestablished.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: MD-CLAIM-001, MD-CLAIM-003, MD-CLAIM-004, MD-CLAIM-006

**Strategy:** A future authorized migration should use SHA-256 while preserving the immediate in-process source-versus-reopened-export comparison. It cannot directly make an md5-named function compute SHA-256 under the supplied policy; it requires explicit rename_safety authorization and a compatible caller migration, or an already-existing correctly named replacement function established from repository source.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — Documents MessageDigest as a message-digest engine and documents `digest(byte[])` as final update followed by completion.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html#messagedigest-algorithms) — Lists MD5 as 128 bits and SHA-256, SHA-384, and SHA-512 as 256, 384, and 512 bits, respectively.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — States Java SE 8 required support for MD5, SHA-1, and SHA-256.
- [official](https://docs.oracle.com/javase/8/docs/technotes/guides/security/SunProviders.html) — Lists SHA-256, SHA-384, and SHA-512 among SUN-provider MessageDigest algorithms.
- [official](https://docs.oracle.com/javase/8/docs/technotes/guides/security/crypto/CryptoSpec.html) — Advises use of standard algorithm names rather than provider-specific aliases and advises against specifying a provider unless known available.
- [official](https://csrc.nist.gov/projects/hash-functions/nist-policy-on-hash-functions) — States SHA-2 may be used for applications employing secure hash algorithms and encourages SHA-256 at minimum where interoperability is required.
- [official](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-131Ar2.pdf) — States SHA-2 hash functions are acceptable for all hash-function applications and describes MACs as keyed mechanisms that can provide data-integrity and source-authentication assurance.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — Scopes the specification to `java.security.MessageDigest`; declares the `getInstance`, `update`, and `digest` events; and constrains `algorithm` to SHA-256, SHA-384, or SHA-512.
- [primary](https://www.rfc-editor.org/rfc/rfc1321) — RFC 1321 specifies the MD5 message-digest algorithm and describes its output as a 128-bit message digest.
