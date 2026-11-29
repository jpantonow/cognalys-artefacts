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

The governed `java.security.MessageDigest.getInstance(String)` call is supplied the literal `SHA-1`, which is outside the rule's permitted SHA-256/SHA-384/SHA-512 algorithm set.

## Confirmed facts

- AeSimpleSHA1.SHA1 creates a java.security.MessageDigest with the literal algorithm name "SHA-1", updates it from the supplied text, completes the digest, and returns lowercase hexadecimal output on its normal path.
- The target's SHA-1 algorithm selection violates the verified MessageDigestSpec algorithm-membership requirement.
- The target method can return null when MessageDigest acquisition or the requested character encoding raises one of its caught exceptions.
- The target method's digest result is used as a chat-message identifier that is serialized and sent in an HTTP POST request.
- The target method's digest result is used as a changing device token that is included in outbound location and chat JSON request bodies.
- The existing unit test fixes the expected output for input "probe" to a specific SHA-1 digest string.

## Unsupported hypotheses

None reported.

## Missing evidence

- What external service behavior, protocol, persistence, or cross-release compatibility contract applies to the transmitted "identifier" and "device" digest values?
- Whether either digest output is compared against a backend-, external-client-, or earlier-release-produced value.
- Whether the transmitted values serve a security function rather than an identifier function.
- Whether every runtime invocation provides a positive update length and satisfies the specification's update byte-range predicate.
- Which MessageDigest provider is deployed on each supported Android runtime and which governed SHA-2 algorithms it supports.
- Whether the exact detector-bundled CrySL rule revision differs materially from the supplied verified specification beyond the reported spelling aliases.

## Predicate assessment

### `The MessageDigest factory acquisition resolves to java.security.MessageDigest.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The target imports java.security.MessageDigest and invokes MessageDigest.getInstance("SHA-1"). The verified specification governs exactly java.security.MessageDigest.

### `The selected MessageDigest algorithm is one of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The target passes the literal "SHA-1" to MessageDigest.getInstance. The verified specification allows only SHA-256, SHA-384, and SHA-512. Runtime measurement also recorded SHA-1 reaching this governed call during the observed runs.

### `A MessageDigest update occurs after factory acquisition and before digest completion in AeSimpleSHA1.SHA1.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The method acquires a MessageDigest instance, invokes md.update(...), and subsequently invokes md.digest() on that instance in source order.

### `The update offset is non-negative.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The target passes literal offset 0 to md.update(byte[], int, int).

### `The update length is greater than zero for each execution of the governed update call.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The update length is text.length(), and the supplied evidence does not establish that the method parameter is non-empty for every execution.

### `The byte array supplied to update has length at least offset plus length for each execution.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The input bytes are produced by text.getBytes("iso-8859-1") while the length argument is text.length(). The supplied evidence does not establish the required byte-array-length relation for all runtime text values.

## Migration assessment

**Usage kind:** `identifier`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not make a client-only SHA-256 substitution. First establish the contract for the transmitted `identifier` and `device` values; any migration must be coordinated with the receiving service and any cross-release consumers, including acceptance of the changed digest algorithm and output length.

- The target's SHA-1 algorithm selection violates the verified MessageDigestSpec algorithm-membership requirement.
- The target method's digest result is used as a chat-message identifier that is serialized and sent in an HTTP POST request.
- The target method's digest result is used as a changing device token that is included in outbound location and chat JSON request bodies.
- The reviewed evidence does not establish that all producers and consumers outside this client can migrate together if the digest algorithm or output length changes.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-002, CLM-004, CLM-005, CLM-008

**Strategy:** Do not make a client-only SHA-256 substitution. First establish the contract for the transmitted `identifier` and `device` values; any migration must be coordinated with the receiving service and any cross-release consumers, including acceptance of the changed digest algorithm and output length.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; `digest(byte[])` performs a final update then completes; completion resets the object; `getInstance` selects an implementation through providers.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Documents standard SHA algorithm names, case-insensitive naming, output sizes, and Java SE required-algorithm information.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Oracle provider documentation lists SHA-256, SHA-384, and SHA-512 among MessageDigest algorithms.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Supports the distinction between Java SE requirements and individual provider support on older platforms.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — NIST directs federal agencies to transition away from SHA-1 and use SHA-2 or SHA-3 alternatives, and encourages at least SHA-256 where hash interoperability is required.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — Declares `SPEC java.security.MessageDigest`, the `getInstance`, `update`, and `digest` event patterns, the event protocol, and the SHA-256/SHA-384/SHA-512 membership condition.
- [official](https://csrc.nist.gov/files/pubs/fips/180-4/final/docs/fips180-4.pdf) — FIPS PUB 180-4 specifies SHA-1 and SHA-256/SHA-384/SHA-512, including their respective digest lengths.
- [official](https://docs.oracle.com/en/java/javase/20/docs/specs/security/standard-names.html) — Java lists `SHA-1`, `SHA-256`, `SHA-384`, and `SHA-512` as standard `MessageDigest` names and treats standard algorithm names as case-insensitive.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` obtains implementations by requested algorithm name through `getInstance(String algorithm)`.
