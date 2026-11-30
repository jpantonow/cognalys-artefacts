<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `SHA1`

**Project:** `de.stephanlindauer.criticalmaps_104.apk`  
**Class:** `de.stephanlindauer.criticalmaps.utils.AeSimpleSHA1`  
**Specification:** `MessageDigestSpec`  
**Decision:** `EXTERNAL_DIGEST_CONTRACT_NO_CLIENT_ONLY_FIX`  
**Review status:** `EXTERNAL_DIGEST_CONTRACT_NO_CLIENT_ONLY_FIX`

## Interpretation

The digest participates in an external contract. A client-only algorithm replacement is not compatible with the supplied evidence.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `complete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA-1

## Confirmed cause

The reported factory call obtains java.security.MessageDigest with the literal "SHA-1", which violates the MessageDigestSpec constraint requiring SHA-256, SHA-384, or SHA-512.

## Confirmed facts

- AeSimpleSHA1.SHA1 obtains a java.security.MessageDigest using the literal algorithm argument "SHA-1", updates it with bytes derived from text, completes the digest, and hex-encodes the result.
- MessageDigestSpec governs java.security.MessageDigest and requires the factory algorithm value to be one of SHA-256, SHA-384, or SHA-512.
- The target factory call does not satisfy the verified MessageDigestSpec algorithm-membership requirement.
- The reviewed digest outputs function as transmitted identifiers: a per-message "identifier" and a changing device token carried in JSON requests.
- The source-level test currently encodes an exact SHA-1 output expectation for the target method.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether text.length() is positive on every execution of the update call.
- Whether remote chat and location services treat the transmitted digest strings as stable protocol fields, identifiers for persisted records, or values that must interoperate with other client versions.
- Whether any backend, another repository, or an earlier release produces or expects the current SHA-1-derived identifier or device-token values.
- Whether either transmitted identifier participates in an authentication, integrity, authorization, or other security-sensitive decision.
- Which MessageDigest provider configuration is used in deployment.

## Predicate assessment

### `The MessageDigest factory algorithm belongs to the CrySL allow-list {"SHA-256", "SHA-384", "SHA-512"}.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The target method invokes java.security.MessageDigest.getInstance with the literal "SHA-1", while the verified specification admits only the three listed algorithms.

### `The MessageDigest receiver is acquired before its update(byte[], int, int) call and zero-argument digest() completion in the successful method path.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The source declares md from MessageDigest.getInstance("SHA-1"), then invokes md.update(...) and md.digest() in that lexical order within the same try block.

### `The update(byte[], int, int) length argument is strictly positive whenever the target method executes the update call.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The length argument is text.length(), and the supplied source neither constrains text to be nonempty nor supplies runtime call values sufficient to establish positivity for every execution.

### `The digest-derived values produced by AeSimpleSHA1.SHA1 remain within the process rather than being transmitted to another system.` — violated (the requirement does not hold)

Evidence IDs: SRC-003, SRC-004, SRC-006, SRC-013. One result is placed in a chat JSON object's "identifier" field and posted through OkHttp. Another result becomes the changing device token, which is placed in location and chat JSON fields; the location JSON is posted through OkHttp.

### `The target method retains a return path that yields null when MessageDigest acquisition or the named charset operation fails.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The catch block for NoSuchAlgorithmException or UnsupportedEncodingException prints the exception and returns null.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The digest-derived values produced by AeSimpleSHA1.SHA1 remain within the process rather than being transmitted to another system.**
  One result is placed in a chat JSON object's "identifier" field and posted through OkHttp. Another result becomes the changing device token, which is placed in location and chat JSON fields; the location JSON is posted through OkHttp.

## Migration assessment

**Usage kind:** `identifier`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Require an externally coordinated identifier/device-token contract migration before replacing SHA-1; a client-only algorithm substitution is not authorized.

- AeSimpleSHA1.SHA1 obtains a java.security.MessageDigest using the literal algorithm argument "SHA-1", updates it with bytes derived from text, completes the digest, and hex-encodes the result.
- MessageDigestSpec governs java.security.MessageDigest and requires the factory algorithm value to be one of SHA-256, SHA-384, or SHA-512.
- The target factory call does not satisfy the verified MessageDigestSpec algorithm-membership requirement.
- The reviewed digest outputs function as transmitted identifiers: a per-message "identifier" and a changing device token carried in JSON requests.
- The source-level test currently encodes an exact SHA-1 output expectation for the target method.
- The supplied evidence does not establish that the remote systems accept changed identifier or device-token values, or that no persisted or prior-release values depend on the current outputs.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005, CLM-007

**Strategy:** Require an externally coordinated identifier/device-token contract migration before replacing SHA-1; a client-only algorithm substitution is not authorized.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `digest(byte[])` is a final update followed by completion; digest completion resets the object; Java SE 25 requires SHA-1, SHA-256, and SHA-384 support.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — SHA-1, SHA-256, SHA-384, and SHA-512 have 160-, 256-, 384-, and 512-bit digest outputs, respectively.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — Message digests may serve as identifiers, checksums, or fingerprints; the algorithm's status and appropriateness should be evaluated against current guidance.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — NIST advises transition away from SHA-1, identifies SHA-2/SHA-3 alternatives, encourages SHA-256 at minimum for hash-function interoperability, and gives December 31, 2030 as the SHA-1 transition-completion date.
- [official](https://developer.android.com/reference/java/security/MessageDigest) — Android documents SHA-256, SHA-384, and SHA-512 as supported from API level 1.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule declares `SPEC java.security.MessageDigest`, models the listed `getInstance`, `update`, and `digest` events, and constrains `algorithm` to `SHA-256`, `SHA-384`, or `SHA-512`.
