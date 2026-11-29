<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `invokeSuspend`

**Project:** `com.password.monitor_102.apk`  
**Class:** `com.password.monitor.utils.HashUtils$Companion$getHashPrefixAndSuffix$2`  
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

SHA-1 reached the governed java.security.MessageDigest digest computation and is outside the MessageDigestSpec allow-list. This establishes the reported algorithm constraint violation; the separate acquisition/order predicate is not required to establish that constraint.

## Confirmed facts

- The reviewed method computes a digest over byte material derived from its password parameter and returns an uppercase hexadecimal prefix/suffix pair.
- SHA-1 was the algorithm value that reached the governed call at HashUtils.kt:34 in 43 recorded clean-emulator runs.
- SHA-1 does not satisfy the verified MessageDigestSpec algorithm-membership predicate.
- The digest-derived prefix is transmitted to a network API endpoint rather than being solely an in-process discriminator.
- The suffix is used to match response data returned after a prefix lookup.

## Unsupported hypotheses

- The digest use has plausible security relevance because password-derived values are used to determine whether passwords are breached, but the evidence does not establish the security impact of changing the digest algorithm.

## Missing evidence

- Which dependency-injection binding or provider creates the MessageDigest instance used by getHashPrefixAndSuffix?
- What algorithm, output encoding, prefix length, and suffix comparison format does the external range API require?
- Whether the external backend permits a SHA-2-based request format, a versioned migration, or any alternative representation.
- Whether every deployment runtime/provider supports the governed replacement algorithms; the supplied runtime measurement establishes SHA-1 use in recorded runs, not candidate availability across deployments.
- Whether there are consumers outside the examined repository scope or protocol documentation that constrain the transmitted prefix or response suffix format.

## Predicate assessment

### `The algorithm selected at the governed MessageDigest call belongs to the specification allow-list.` — violated (the requirement does not hold)

Evidence IDs: RUN-001, SPEC-001. The runtime measurement recorded SHA-1 reaching the governed call at HashUtils.kt:34. SHA-1 is outside both the verified specification allow-list and the runtime measurement's expected values.

### `The receiver-specific MessageDigest protocol includes a MessageDigest acquisition event before the digest(byte[]) computation.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The reviewed method retrieves a MessageDigest through Koin and invokes digest(password.toByteArray()), but the supplied source does not include the dependency-injection binding or the underlying MessageDigest.getInstance call needed to establish the receiver-specific Get event and its ordering.

### `The digest computation receives bytes derived from the getHashPrefixAndSuffix password parameter.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The method invokes digest(password.toByteArray()) on the retrieved MessageDigest value.

### `The returned digest representation preserves a five-character prefix and a suffix comprising the remaining characters.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. After formatting the digest bytes as uppercase hexadecimal, the method returns it.take(5) paired with it.drop(5).

### `Digest-derived values remain within the client process.` — violated (the requirement does not hold)

Evidence IDs: FLOW-001, SRC-002, SRC-005. The classified consumer flow identifies the returned prefix as an argument to getHashes(), whose API-service consumer places it in a request URL. The client-only condition therefore does not hold.

### `The external backend contract permits a change to the digest algorithm and the resulting prefix/suffix representation.` — unknown (the evidence does not decide)

Evidence IDs: FLOW-001, SRC-001, SRC-002, SRC-005. The evidence establishes that a digest-derived prefix is transmitted to an API endpoint and that a response is matched against the local suffix, but it does not supply the backend's digest algorithm, encoding, or migration contract.

### `No identified derived-value consumer persists the digest result within the examined consumer analysis.` — confirmed (the requirement holds)

Evidence IDs: FLOW-001. The derived-value consumer analysis classifies persistence as false while identifying a network consumer. This is limited to the examined flow and is not a universal absence claim.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **Digest-derived values remain within the client process.**
  The classified consumer flow identifies the returned prefix as an argument to getHashes(), whose API-service consumer places it in a request URL. The client-only condition therefore does not hold.

## Migration assessment

**Usage kind:** `external_contract`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not apply a client-only SHA-256 substitution. Preserve the SHA-1-derived request-prefix and response-suffix representation unless the range API's supported algorithm, encoding, prefix/suffix partition, and migration or versioning contract are established. A compliant change requires a coordinated backend and client protocol migration.

- The reviewed method computes a digest over byte material derived from its password parameter and returns an uppercase hexadecimal prefix/suffix pair.
- SHA-1 was the algorithm value that reached the governed call at HashUtils.kt:34 in 43 recorded clean-emulator runs.
- SHA-1 does not satisfy the verified MessageDigestSpec algorithm-membership predicate.
- The digest-derived prefix is transmitted to a network API endpoint rather than being solely an in-process discriminator.
- The suffix is used to match response data returned after a prefix lookup.
- The supplied evidence does not establish that the external backend accepts a different digest algorithm, digest length, hexadecimal encoding, or prefix/suffix partition.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: MD-CLAIM-001, MD-CLAIM-002, MD-CLAIM-003, MD-CLAIM-004, MD-CLAIM-005, MD-CLAIM-006

**Strategy:** Do not apply a client-only SHA-256 substitution. Preserve the SHA-1-derived request-prefix and response-suffix representation unless the range API's supported algorithm, encoding, prefix/suffix partition, and migration or versioning contract are established. A compliant change requires a coordinated backend and client protocol migration.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; `digest(byte[])` performs a final update then completes; completion resets the object; `getInstance` selects an implementation through providers.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Documents standard SHA algorithm names, case-insensitive naming, output sizes, and Java SE required-algorithm information.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Oracle provider documentation lists SHA-256, SHA-384, and SHA-512 among MessageDigest algorithms.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Supports the distinction between Java SE requirements and individual provider support on older platforms.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — NIST directs federal agencies to transition away from SHA-1 and use SHA-2 or SHA-3 alternatives, and encourages at least SHA-256 where hash interoperability is required.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — Declares `SPEC java.security.MessageDigest`, the `getInstance`, `update`, and `digest` event patterns, the event protocol, and the SHA-256/SHA-384/SHA-512 membership condition.
