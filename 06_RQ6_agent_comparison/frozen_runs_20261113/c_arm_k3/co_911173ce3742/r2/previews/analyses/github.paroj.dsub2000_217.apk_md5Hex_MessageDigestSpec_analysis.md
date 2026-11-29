<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `md5Hex`

**Project:** `github.paroj.dsub2000_217.apk`  
**Class:** `github.paroj.dsub2000.util.Util`  
**Specification:** `MessageDigestSpec`  
**Decision:** `EXTERNAL_DIGEST_CONTRACT_NO_CLIENT_ONLY_FIX`  
**Review status:** `EXTERNAL_DIGEST_CONTRACT_NO_CLIENT_ONLY_FIX`

## Interpretation

The digest participates in an external contract. A client-only algorithm replacement is not compatible with the supplied evidence.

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

MessageDigest.getInstance("MD5") violates the reported algorithm allow-list. The helper supplies both a password-derived server token and stored image-file names, so it is not solely an internal discriminator. [C1, C2, C3]

## Confirmed facts

- The reported factory call resolves to java.security.MessageDigest and uses MD5; this is a real violation of the verified rule's algorithm constraint.
- The helper's output participates in constructing a password-derived token in a server URL.
- The same helper supplies image-file names that are looked up from storage, including for offline artwork.
- Album-art paths can be broadcast and inserted into MediaStore; depending on the FileUtil branch, those paths contain the digest-derived name.
- The token branch is conditional on a non-null REST method, token support, and a cache miss; playlist and podcast file-name branches depend on entry IDs, not on a demonstrated user-enabled security option.

## Unsupported hypotheses

None reported.

## Missing evidence

- What token algorithm and validation behavior do the configured servers require or support?
- Which writers, readers, exports, and cross-release references depend on each digest-derived image path?
- Which provider and execution conditions apply on deployed devices? The repository could not supply runtime observation.
- The supplied source establishes a password-derived token use, but does not establish a concrete exploit or runtime security impact.

## Predicate assessment

### `The MessageDigest factory algorithm is SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The governed factory call uses the literal "MD5", which is outside the verified rule's allow-list.

### `A digest(byte[]) call follows factory acquisition on the same MessageDigest object.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. For a non-null input, the source acquires the object and calls digest(byte[]) on that object. A separate update is not required for this branch. The algorithm constraint is assessed separately.

## Migration assessment

**Usage kind:** `security`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not change the shared digest under the supplied policy. A future migration would need a server-supported token transition and preservation of existing stored image paths and their readers.

- The reported factory call resolves to java.security.MessageDigest and uses MD5; this is a real violation of the verified rule's algorithm constraint.
- The helper's output participates in constructing a password-derived token in a server URL.
- The same helper supplies image-file names that are looked up from storage, including for offline artwork.
- Album-art paths can be broadcast and inserted into MediaStore; depending on the FileUtil branch, those paths contain the digest-derived name.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C3, C4

**Strategy:** Do not change the shared digest under the supplied policy. A future migration would need a server-supported token transition and preservation of existing stored image paths and their readers.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest performs digest computations using an algorithm selected at acquisition.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Java 8 requires MD5, SHA-1 and SHA-256 MessageDigest implementations.
- [official](https://docs.oracle.com/en/java/javase/14/docs/api/java.base/java/security/MessageDigest.html) — Java 14 requires SHA-1 and SHA-256 MessageDigest implementations.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5 is a recognized algorithm name, and MD5 and SHA-256 have different digest lengths.
- [official](https://docs.oracle.com/en/java/javase/17/security/java-cryptography-architecture-jca-reference-guide.html) — Standard algorithm names are preferable to provider-specific names.
- [primary](https://www.rfc-editor.org/info/rfc6151/) — MD5 is unacceptable where collision resistance is required.
- [official](https://csrc.nist.gov/projects/hash-functions/nist-policy-on-hash-functions) — SHA-2 is permitted for applications requiring secure hashes.
- [primary](https://www.rfc-editor.org/info/rfc9530/) — HTTP digest fields support algorithm-labelled digests, preferences and multiple digests.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The declared MessageDigest Get event matches one- or two-argument getInstance forms and constrains algorithm to the three literal SHA-2 names.
