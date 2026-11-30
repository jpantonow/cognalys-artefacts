<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `writeFile`

**Project:** `livio.rssreader.debug_120.apk`  
**Class:** `tools.FileManager`  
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

the observed call sequence is not one MessageDigestSpec accepts, after a creation the specification refused

## Confirmed cause

FileManager.writeFile requests MD5. Under MessageDigestSpec, a factory acquisition is a modeled Get only when its algorithm is SHA-256, SHA-384, or SHA-512; therefore this MD5 acquisition is refused and the following update/digest calls do not form an accepted Get-then-digest sequence. The MD5 allow-list failure is also independently a violated constraint predicate.

## Confirmed facts

- FileManager.writeFile creates a java.security.MessageDigest using the literal algorithm name "MD5", updates it with UTF-8 content bytes, and completes it with digest().
- The verified MessageDigestSpec governs java.security.MessageDigest and requires both an allowed algorithm from SHA-256, SHA-384, or SHA-512 and a modeled Get-then-digest computation branch.
- The reviewed writeFile sequence satisfies the verified specification's modeled Get → Update+ → digest() order branch, while its MD5 algorithm selection does not satisfy the specification's algorithm predicate.
- The writeFile digest is Base64-encoded without wrapping or padding and written into the output stream as a persisted checksum field.
- FileManager.readFile recomputes an MD5/Base64 checksum of restored content and calls decodeFile only when that result equals the checksum field read from the input.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether persisted checksum-bearing files already exist and must remain readable after an algorithm or output-length change.
- Whether any producer or consumer outside the supplied repository depends on the current MD5/Base64 checksum representation.
- Whether the checksum equality check has an adversarial-integrity or authentication requirement.
- Whether writeFile executes on production paths and under which Android runtime and security provider configuration.
- Whether the detector used the same CrySL revision as the verified specification evidence; this does not alter the source-established MD5 selection or source-established call order.

## Predicate assessment

### `The MessageDigest factory, update, and digest calls in FileManager.writeFile resolve to java.security.MessageDigest operations governed by MessageDigestSpec.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. FileManager imports java.security.MessageDigest and the reviewed method invokes getInstance, update(byte[]), and digest() on the digester value; the specification governs java.security.MessageDigest.

### `The MessageDigest algorithm selected in FileManager.writeFile belongs to the MessageDigestSpec allow-list of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The method supplies the literal "MD5" to MessageDigest.getInstance, while the verified specification allows only SHA-256, SHA-384, and SHA-512.

### `The MessageDigest calls on the digester receiver in FileManager.writeFile follow the modeled order Get followed by Update and DigestAfterUpdate.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The method creates digester with getInstance("MD5"), invokes digester.update(content bytes), and then invokes digester.digest() in straight-line source order. This matches the specification's update-plus-then-digest branch.

### `The digest returned in FileManager.writeFile is encoded and persisted to the supplied output stream.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, FLOW-001. The return value of digester.digest() is Base64-encoded into digest, and digest bytes are written to ostream. The derived consumer analysis classifies this as persistence.

### `The persisted digest comparison in this code protects an adversarial integrity, authentication, or other security boundary.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source establishes only a checksum equality check before decodeFile is called. It does not establish a threat model, attacker capabilities, or a security purpose, and the specification expressly cautions that equality comparison alone does not establish adversarial integrity or authentication.

### `All producers and consumers of persisted FileManager checksum values can accept a digest-algorithm or digest-length change.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, FLOW-001, WEB-003. The repository source establishes a writer and reader using the current MD5/Base64 representation, but it does not establish the population of existing files or any consumers outside the reviewed repository.

### `FileManager.writeFile executes on a deployed runtime with an available provider for its requested digest algorithm.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, CALL-001, CALL-002, CALL-003, CALL-004. Static source identifies call sites and the MD5 literal, but does not establish production reachability or the deployed Android security-provider configuration.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The MessageDigest algorithm selected in FileManager.writeFile belongs to the MessageDigestSpec allow-list of SHA-256, SHA-384, or SHA-512.**
  The method supplies the literal "MD5" to MessageDigest.getInstance, while the verified specification allows only SHA-256, SHA-384, and SHA-512.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Migrate newly written checksum fields to SHA-256 and update the paired reader in FileManager. Preserve readability of existing MD5/Base64 records through an explicitly reviewed legacy-read path or a versioned/self-describing format; do not assume that a changed digest length is transparent to persisted or external consumers.

- FileManager.writeFile creates a java.security.MessageDigest using the literal algorithm name "MD5", updates it with UTF-8 content bytes, and completes it with digest().
- The verified MessageDigestSpec governs java.security.MessageDigest and requires both an allowed algorithm from SHA-256, SHA-384, or SHA-512 and a modeled Get-then-digest computation branch.
- The reviewed writeFile sequence satisfies the verified specification's modeled Get → Update+ → digest() order branch, while its MD5 algorithm selection does not satisfy the specification's algorithm predicate.
- The writeFile digest is Base64-encoded without wrapping or padding and written into the output stream as a persisted checksum field.
- FileManager.readFile recomputes an MD5/Base64 checksum of restored content and calls decodeFile only when that result equals the checksum field read from the input.
- The supplied evidence does not establish compatibility of an algorithm change with existing persisted files or consumers outside the repository.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005, CLM-007

**Strategy:** Migrate newly written checksum fields to SHA-256 and update the paired reader in FileManager. Preserve readability of existing MD5/Base64 records through an explicitly reviewed legacy-read path or a versioned/self-describing format; do not assume that a changed digest length is transparent to persisted or external consumers.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — Documents `MessageDigest` lifecycle and overload contracts, including that `digest(byte[] input)` performs a final update followed by `digest()`.
- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/security/MessageDigest.html) — States that every Java platform implementation must support SHA-1 and SHA-256 for `MessageDigest`.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html#messagedigest-algorithms) — Documents SHA-256, SHA-384, and SHA-512 as algorithms with 256-, 384-, and 512-bit digest outputs, respectively.
- [official](https://docs.oracle.com/en/java/javase/17/security/oracle-providers.html) — Lists SHA-256, SHA-384, and SHA-512 among SUN provider `MessageDigest` algorithms in Oracle JDK 17.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — Contains `SPEC java.security.MessageDigest`, the declared `getInstance`/`update`/`digest` event forms, `ORDER` expression, algorithm allow-list, and bounds predicates quoted above.
- [official](https://csrc.nist.gov/projects/hash-functions/nist-policy-on-hash-functions) — States that federal agencies should transition away from SHA-1 and use SHA-2 or SHA-3 alternatives as applicable.
