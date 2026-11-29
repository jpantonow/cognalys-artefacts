<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `md5Hex`

**Project:** `github.paroj.dsub2000_217.apk`  
**Class:** `github.paroj.dsub2000.util.Util`  
**Specification:** `MessageDigestSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_FINDING_NO_SAFE_FIX`

## Interpretation

The detector violation was confirmed, but the available evidence does not support a safe automatic code change. This is not classified as a false positive.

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

The governed MessageDigest.getInstance call requests MD5, outside the detector's accepted SHA-2 algorithm list. The same helper also supplies a credential-derived REST token and stored image-file names. [C1, C3, C4; SPEC-001]

## Confirmed facts

- The helper explicitly requests MD5 and returns its hexadecimal digest for non-null input; exceptions are wrapped in RuntimeException.
- The REST token branch is conditional on a non-null method and ServerInfo.canUseToken; that method checks for stock Subsonic, version 1.14 or later, and the token-block preference.
- The token is derived from a password and salt and is placed in the returned REST URL, making the digest security-relevant in that use.
- Digest-derived image names are used for file lookup outside the Android cache directory; their paths can also reach MediaStore or a broadcast on applicable branches.
- The supplied ServerInfo source identifies token eligibility by server type and version but does not itself specify the server's token-verification algorithm.
- The source contains ordinary conditional branches around some uses, but the supplied evidence does not establish a single user-enabled option or build flag that gates all uses of md5Hex.

## Unsupported hypotheses

None reported.

## Missing evidence

- What token algorithm and representation do the supported servers actually verify, and can they accept an allowed digest?
- Where are all album-art, avatar, and miscellaneous image files written, and which readers or external consumers rely on their current paths?
- Which MessageDigest providers and algorithms are available on the supported Android deployments? The runtime evidence request was declined as not obtainable from the repository.
- What is the complete runtime security impact of the token construction? The source establishes the credential-derived token flow, not an exploit.

## Predicate assessment

### `The MessageDigest factory algorithm is one of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The governed factory call uses the literal MD5, which is outside the verified rule's allow-list.

### `The digest(byte[]) call follows factory acquisition on the same MessageDigest instance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. For non-null input, the acquired instance is used directly for digest(byte[]). This call shape needs no separate update; the algorithm constraint is assessed separately.

### `The digest's uses are confined to in-process recomputed comparisons.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SRC-004, SUP-001. The same helper also produces REST token values and image file names, so the conditional internal-comparison usage classification does not describe all its uses.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The digest's uses are confined to in-process recomputed comparisons.**
  The same helper also produces REST token values and image file names, so the conditional internal-comparison usage classification does not describe all its uses.

## Migration assessment

**Usage kind:** `security`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not change the shared digest under the supplied policy. A future migration would need to establish server support for a replacement token algorithm and preserve access to existing digest-named files without evading the rule.

- The helper explicitly requests MD5 and returns its hexadecimal digest for non-null input; exceptions are wrapped in RuntimeException.
- The REST token branch is conditional on a non-null method and ServerInfo.canUseToken; that method checks for stock Subsonic, version 1.14 or later, and the token-block preference.
- The token is derived from a password and salt and is placed in the returned REST URL, making the digest security-relevant in that use.
- Digest-derived image names are used for file lookup outside the Android cache directory; their paths can also reach MediaStore or a broadcast on applicable branches.
- The supplied ServerInfo source identifies token eligibility by server type and version but does not itself specify the server's token-verification algorithm.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C3, C4, C5

**Strategy:** Do not change the shared digest under the supplied policy. A future migration would need to establish server support for a replacement token algorithm and preserve access to existing digest-named files without evading the rule.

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
