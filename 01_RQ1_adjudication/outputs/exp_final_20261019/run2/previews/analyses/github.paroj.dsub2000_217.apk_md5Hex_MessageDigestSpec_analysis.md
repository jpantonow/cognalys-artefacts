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

Util.md5Hex passes the literal "MD5" to java.security.MessageDigest.getInstance; MD5 is outside the MessageDigestSpec allow-list of SHA-256, SHA-384, and SHA-512. [CLM-001, CLM-002]

## Confirmed facts

- Util.md5Hex acquires java.security.MessageDigest with the literal algorithm MD5, digests the UTF-8 bytes of its input string, and returns a hexadecimal encoding of the digest bytes.
- MD5 does not satisfy the verified MessageDigestSpec algorithm allow-list of SHA-256, SHA-384, and SHA-512.
- The supplied runtime measurement recorded MD5 reaching the governed factory call at Util.java:1006 in 98 application runs.
- The method has persistent file-name consumers, so the supplied evidence does not support classifying all md5Hex uses as internal-only recomputed discriminators.
- The supplied evidence does not establish a security-sensitive role or runtime security impact for this digest usage.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the REST URL returned by getRestUrl is sent to an external service on each relevant path.
- Whether the external service accepts only an MD5-derived t value or supports another digest algorithm and output length.
- Whether existing .jpeg files named from MD5 output must remain readable after an application upgrade.
- Whether every transitive consumer of the persistent file paths can tolerate a changed filename derivation.
- Whether any unexamined use of md5Hex output supplies authentication, integrity verification, identity, or another security-sensitive function.

## Predicate assessment

### `The MessageDigest factory algorithm is one of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The reviewed method passes the literal "MD5" to java.security.MessageDigest.getInstance, and MD5 is outside the verified specification allow-list. Runtime measurement also recorded MD5 reaching the governed call in 98 runs.

### `A governed digest computation follows MessageDigest acquisition through a permitted digest(byte[]) branch.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. md5Hex acquires a MessageDigest and invokes digest(byte[]) on that receiver. The verified specification permits digest(byte[]) after Get without an explicit update call.

### `The digest value is used only as an in-process recomputed discriminator rather than to name persisted data.` — violated (the requirement does not hold)

Evidence IDs: FLOW-001, CALL-001, CALL-002, CALL-003, CALL-004, CALL-005. Resolved callers place md5Hex return values into .jpeg file names, and the derived consumer analysis classifies these uses as persistence.

### `The meaning and compatibility requirements of the REST t parameter derived from md5Hex are established.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, CALL-006. getRestUrl computes a token from password plus salt, appends it as t to a REST URL, and returns that URL. The supplied evidence does not establish the server-side semantics, whether the URL is transmitted on this path, or whether another implementation requires MD5-compatible values.

### `The persisted file-name uses of md5Hex preserve compatibility with values produced by earlier application releases.` — unknown (the evidence does not decide)

Evidence IDs: FLOW-001, SUP-001, SUP-002, SUP-003, SUP-004. The evidence establishes that digest output names files, but it does not provide cross-release cache-format or migration behavior for changing those names.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The digest value is used only as an in-process recomputed discriminator rather than to name persisted data.**
  Resolved callers place md5Hex return values into .jpeg file names, and the derived consumer analysis classifies these uses as persistence.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** No safe client-only digest replacement can be selected for the shared md5Hex output. Preserve existing MD5-compatible values until the REST t-parameter contract is established and persisted image-file naming has a defined compatibility or migration strategy; only then replace the governed algorithm in a manner that preserves those contracts.

- Util.md5Hex acquires java.security.MessageDigest with the literal algorithm MD5, digests the UTF-8 bytes of its input string, and returns a hexadecimal encoding of the digest bytes.
- MD5 does not satisfy the verified MessageDigestSpec algorithm allow-list of SHA-256, SHA-384, and SHA-512.
- The method has persistent file-name consumers, so the supplied evidence does not support classifying all md5Hex uses as internal-only recomputed discriminators.
- Whether the REST token use has an external MD5 compatibility contract remains unresolved.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-004, CLM-006

**Strategy:** No safe client-only digest replacement can be selected for the shared md5Hex output. Preserve existing MD5-compatible values until the REST t-parameter contract is established and persisted image-file naming has a defined compatibility or migration strategy; only then replace the governed algorithm in a manner that preserves those contracts.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; callers obtain an instance, update it or use `digest(byte[])`, and complete it with `digest`. Provider availability affects `getInstance`; SHA-256 and SHA-384 are required platform algorithms while SHA-512 is not stated as universally required.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5, SHA-256, SHA-384, and SHA-512 have documented output sizes of 128, 256, 384, and 512 bits, respectively.
- [official](https://docs.oracle.com/en/java/javase/25/security/security-developer-guide.pdf) — Use standard algorithm names because provider aliases may differ; algorithm choice should be based on current guidance and task appropriateness.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Oracle JDK 25 documents MD5, SHA-256, SHA-384, and SHA-512 among SUN-provider `MessageDigest` algorithms.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is scoped as `SPEC java.security.MessageDigest`; it models specified `getInstance`, `update`, and `digest` patterns and constrains `algorithm` to `SHA-256`, `SHA-384`, or `SHA-512`.
- [official](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-131Ar2.pdf) — NIST SP 800-131A Rev. 2 identifies SHA-2-family hash functions, including SHA-256, SHA-384, and SHA-512, as acceptable for hash-function applications within its stated guidance.
- [official](https://www.rfc-editor.org/rfc/rfc1321.html) — RFC 1321 specifies MD5 as a message-digest algorithm that produces a 128-bit digest from an arbitrary-length message.
