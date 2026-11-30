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

writeFile calls java.security.MessageDigest.getInstance("MD5"). MD5 violates the rule's acquisition allow-list, so that factory invocation does not supply a conforming Get event; consequently the otherwise correctly ordered update and digest calls follow an acquisition the specification refuses. CLM-001, CLM-002, and CLM-003 establish this.

## Confirmed facts

- FileManager.writeFile constructs a java.security.MessageDigest with the literal algorithm name MD5, updates it with UTF-8 bytes of content, and Base64-encodes the completed digest.
- The MD5 literal used by FileManager.writeFile does not meet the MessageDigestSpec acquisition allow-list of SHA-256, SHA-384, and SHA-512.
- The target method's source-level MessageDigest operation order is acquisition, update, and digest completion.
- FileManager.readFile recomputes the same MD5-and-Base64 checksum format for restored text and accepts the text for decoding only when it equals the stored checksum.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether any persisted backup records generated with the current MD5 checksum format must remain readable.
- Whether any external application, tool, or prior application version expects the current Base64 encoding and MD5 digest length.
- Whether the checksum comparison has an adversarial integrity purpose rather than a non-adversarial corruption or consistency-check purpose.
- Whether the relevant digest paths execute on deployed devices and which Android security providers implement candidate algorithms there.
- Why the reporting detector emitted an order-category diagnostic despite the target method's source-level acquisition-update-digest ordering; the exact detector rule revision and event-resolution trace were not supplied.

## Predicate assessment

### `The MessageDigest acquisition in FileManager.writeFile uses an algorithm permitted by MessageDigestSpec.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. writeFile calls MessageDigest.getInstance("MD5"), while the verified specification permits only SHA-256, SHA-384, and SHA-512 for the acquisition algorithm.

### `The MessageDigest calls in FileManager.writeFile occur in the structural order acquisition, update, then no-argument digest completion on the same digester variable.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The method assigns the result of MessageDigest.getInstance("MD5") to digester, then invokes digester.update(content.getBytes(StandardCharsets.UTF_8)), followed by digester.digest(). This is the update-and-completion ordering modeled by the specification; the algorithm constraint is a separate unmet requirement.

### `The MessageDigest calls in FileManager.writeFile resolve to the java.security.MessageDigest API governed by MessageDigestSpec.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The target source explicitly imports java.security.MessageDigest, declares digester as MessageDigest, and invokes its getInstance, update, and digest methods. The verified specification governs exactly java.security.MessageDigest.

### `The digest computation in FileManager.writeFile includes an explicit update before its no-argument digest completion.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. writeFile invokes update with the UTF-8 bytes of content before invoking the no-argument digest overload. No offset/length overloads, and therefore none of their additional range predicates, are used in this method.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The MessageDigest acquisition in FileManager.writeFile uses an algorithm permitted by MessageDigestSpec.**
  writeFile calls MessageDigest.getInstance("MD5"), while the verified specification permits only SHA-256, SHA-384, and SHA-512 for the acquisition algorithm.

## Migration assessment

**Usage kind:** `external_contract`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Replace MD5 with SHA-256 for newly written checksum records in both writeFile and readFile. Make the checksum algorithm/version explicit in the persisted representation for future records rather than relying on digest length. A reviewer must decide whether unversioned MD5 records may be retired or require an externally coordinated migration; retaining an MD5 verification fallback would leave the rule predicate in patched source.

- FileManager.writeFile constructs a java.security.MessageDigest with the literal algorithm name MD5, updates it with UTF-8 bytes of content, and Base64-encodes the completed digest.
- The MD5 literal used by FileManager.writeFile does not meet the MessageDigestSpec acquisition allow-list of SHA-256, SHA-384, and SHA-512.
- The target method's source-level MessageDigest operation order is acquisition, update, and digest completion.
- FileManager.readFile recomputes the same MD5-and-Base64 checksum format for restored text and accepts the text for decoding only when it equals the stored checksum.
- Changing the digest algorithm preserves compatibility with existing backup records or with every consumer of those records.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-006

**Strategy:** Replace MD5 with SHA-256 for newly written checksum records in both writeFile and readFile. Make the checksum algorithm/version explicit in the persisted representation for future records rather than relying on digest length. A reviewer must decide whether unversioned MD5 records may be retired or require an externally coordinated migration; retaining an MD5 verification fallback would leave the rule predicate in patched source.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — Documents `MessageDigest` lifecycle and overload contracts, including that `digest(byte[] input)` performs a final update followed by `digest()`.
- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/security/MessageDigest.html) — States that every Java platform implementation must support SHA-1 and SHA-256 for `MessageDigest`.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html#messagedigest-algorithms) — Documents SHA-256, SHA-384, and SHA-512 as algorithms with 256-, 384-, and 512-bit digest outputs, respectively.
- [official](https://docs.oracle.com/en/java/javase/17/security/oracle-providers.html) — Lists SHA-256, SHA-384, and SHA-512 among SUN provider `MessageDigest` algorithms in Oracle JDK 17.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — Contains `SPEC java.security.MessageDigest`, the declared `getInstance`/`update`/`digest` event forms, `ORDER` expression, algorithm allow-list, and bounds predicates quoted above.
- [official](https://csrc.nist.gov/projects/hash-functions/nist-policy-on-hash-functions) — States that federal agencies should transition away from SHA-1 and use SHA-2 or SHA-3 alternatives as applicable.
