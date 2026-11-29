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

Util.md5Hex calls java.security.MessageDigest.getInstance("MD5"), outside the detector's accepted SHA-2 algorithm list. The digest is used both for a password-derived server token and for image-file names. [C1, C3, C4]

## Confirmed facts

- The factory call violates the verified MessageDigest algorithm allow-list, independently of its application purpose.
- The source documents md5Hex as returning a 32-character MD5 hex string and wraps exceptions in RuntimeException.
- The token branch is a security-relevant use: it derives a token from a password and salt and puts that token in the returned REST URL.
- The image names are under directories rooted at context.getExternalFilesDir(null), and existing image files are looked up using those names.
- The supplied evidence does not establish an exploit or demonstrate that the server accepts only MD5 tokens.
- The repository reading found no security-check suppressions or insecurity comments on md5Hex; its gate analysis is lexical and does not rule out gates higher in callers.

## Unsupported hypotheses

None reported.

## Missing evidence

- What token format and digest does the configured server actually require, and can it accept a different algorithm?
- Which code writes each digest-named image file, and which consumers rely on those paths across releases or outside the app?
- Which runtime call sites reached md5Hex, and which provider handled the reported acquisition?

## Predicate assessment

### `The MessageDigest factory algorithm is one of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The governed factory call passes the literal MD5, which is outside the verified rule's allow-list.

### `On the successful digest path, acquisition precedes digest(byte[]) on the acquired MessageDigest.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The method assigns the factory result to md5 and then invokes md5.digest(byte[]). This is the permitted digest-with-input call order; the separate algorithm constraint is not satisfied.

## Migration assessment

**Usage kind:** `security`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not replace MD5 at this shared helper without an established server-compatible token transition and an authorized way to preserve access to existing digest-named files. Exported album-art paths also need a compatibility note in any future change.

- The factory call violates the verified MessageDigest algorithm allow-list, independently of its application purpose.
- The token branch is a security-relevant use: it derives a token from a password and salt and puts that token in the returned REST URL.
- The image names are under directories rooted at context.getExternalFilesDir(null), and existing image files are looked up using those names.
- The supplied evidence does not establish an exploit or demonstrate that the server accepts only MD5 tokens.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C3, C4, C5

**Strategy:** Do not replace MD5 at this shared helper without an established server-compatible token transition and an authorized way to preserve access to existing digest-named files. Exported album-art paths also need a compatibility note in any future change.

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
- [official](https://www.rfc-editor.org/rfc/rfc1321) — RFC 1321 specifies the MD5 message-digest algorithm.
