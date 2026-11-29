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

For non-null input, java.security.MessageDigest.getInstance receives the literal MD5, outside the reported algorithm allow-list. The subsequent digest(byte[]) call follows the permitted sequence. [C1; SRC-001, SPEC-001]

## Confirmed facts

- The reported helper directly selects MD5 and returns a lowercase hexadecimal representation of the full digest for non-null input.
- The token is derived from a password and salt and placed in a REST URL; its use is security-relevant, although the supplied source does not establish an exploit or the server's verification algorithm.
- The image filenames are derived from the helper's output and are used to find existing files outside context.getCacheDir().
- The intent analysis records no suppression or explanatory insecurity comment on the helper; its gate assessment is lexical and does not establish all callers' conditions.

## Unsupported hypotheses

- An unchanged external server protocol may constrain the token algorithm, but the supplied server capability check alone does not establish that constraint.

## Missing evidence

- What token calculation and algorithm do the supported servers actually require, and where do they verify the token?
- Which remaining consumers write, retain, export, or rely on the digest-derived image paths across releases?
- What runtime execution and provider behavior occurred at the reported call? The diagnostic report is not itself runtime evidence.
- The exact CrySL revision bundled with the reporting detector is not established.

## Predicate assessment

### `The digest factory selects SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The governed java.security.MessageDigest factory is called with the literal MD5, which is outside the verified rule's allow-list.

### `The digest-with-input call follows acquisition of the same MessageDigest instance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. For non-null input, the factory result is assigned to md5 and then used for digest(byte[]). This is the permitted call-order shape, although the factory's algorithm constraint is violated.

## Migration assessment

**Usage kind:** `security`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not change the shared digest under the current policy. Any future migration must account for existing image filenames and the server authentication contract; the supplied evidence does not establish which algorithms the server accepts.

- The reported helper directly selects MD5 and returns a lowercase hexadecimal representation of the full digest for non-null input.
- The token is derived from a password and salt and placed in a REST URL; its use is security-relevant, although the supplied source does not establish an exploit or the server's verification algorithm.
- The image filenames are derived from the helper's output and are used to find existing files outside context.getCacheDir().
- An unchanged external server protocol may constrain the token algorithm, but the supplied server capability check alone does not establish that constraint.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C3, C5

**Strategy:** Do not change the shared digest under the current policy. Any future migration must account for existing image filenames and the server authentication contract; the supplied evidence does not establish which algorithms the server accepts.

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
