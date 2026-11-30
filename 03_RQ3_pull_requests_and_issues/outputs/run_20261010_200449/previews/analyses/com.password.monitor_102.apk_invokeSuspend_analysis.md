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
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA-1

## Confirmed cause

The detector-reported MessageDigest algorithm-selection constraint is violated: the rendered message identifies SHA-1, which is outside the verified allow-list of SHA-256, SHA-384, and SHA-512. The source packet does not identify the injected object's construction site, so it cannot supply the edit target for that confirmed violation.

## Confirmed facts

- HashUtils.getHashPrefixAndSuffix imports java.security.MessageDigest, invokes get<MessageDigest>(), and syntactically chains digest(password.toByteArray()) from that expression.
- The reviewed HashUtils source contains no explicit MessageDigest.getInstance invocation or algorithm-name argument.
- The candidate digest result is formatted, uppercased, and returned as a Pair consisting of take(5) and drop(5) portions of the resulting text.
- ScanFragment invokes getHashPrefixAndSuffix with the current password text and uses the resulting pair as the prefix request argument and suffix comparison value.
- MultiPwdActivity invokes getHashPrefixAndSuffix for each MultiPwd password and uses the returned prefix and suffix in the same request-and-response comparison flow.
- ApiRepository.getHashes forwards its prefix argument to ApiService.getHashes and returns the resulting String.

## Unsupported hypotheses

None reported.

## Missing evidence

- What concrete object does get<MessageDigest>() return on the relevant execution path, and is its digest method the governed java.security.MessageDigest API?
- Where is that object constructed, and what MessageDigest.getInstance algorithm and provider arguments are used?
- Does the deployed Android/Java runtime support and permit the selected algorithm under its provider and disabled-algorithm configuration?
- What algorithm, output length, casing, and prefix format does ApiService.getHashes or its backend require?
- Are the returned prefix or suffix persisted, exported, cached, compared across releases, or consumed by components not represented in the supplied evidence?
- Is the derived digest used for a security property, or solely as an application/API lookup discriminator?

## Predicate assessment

### `The candidate digest invocation is resolved to an overload on a java.security.MessageDigest receiver.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The target source imports java.security.MessageDigest and supplies MessageDigest as the type argument to Koin's get call, but the receiver of the chained digest call is not independently resolved in the supplied evidence. The derived call-binding evidence likewise records the chained receiver as unresolved.

### `A java.security.MessageDigest Get event precedes the candidate digest computation on the same receiver.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The reviewed method contains no MessageDigest.getInstance call and obtains its candidate receiver through dependency injection. The supplied source does not establish the injected object's construction or receiver-specific lifecycle.

### `The algorithm selected for the MessageDigest instance belongs to the verified rule allow-list of SHA-256, SHA-384, or SHA-512.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-005. The verified specification defines this allow-list at MessageDigest.getInstance, but the reviewed source contains no factory call or algorithm argument. The injected instance's construction and runtime provider configuration are not supplied.

### `The candidate digest computation receives the password parameter converted to a byte array.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The target source syntactically invokes digest(password.toByteArray()) on the chained object. This establishes the source-level argument flow, but not the receiver binding or overload resolution.

### `The digest-derived prefix and suffix retain compatibility with every external or persisted consumer that depends on their current value and length.` — unknown (the evidence does not decide)

Evidence IDs: SRC-002, SUP-001, WEB-002. The prefix is passed to ApiRepository.getHashes and the suffix is compared against that response, but the ApiService contract, backend expectations, and any persisted or external consumers are not supplied. Different MessageDigest algorithms have distinct documented output sizes and values, so compatibility cannot be determined from the available sources.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not make a client-only algorithm substitution. First locate the dependency-injection binding that constructs the MessageDigest, then obtain and coordinate an API/backend contract that supports a versioned SHA-256-derived prefix/suffix lookup and response comparison. Preserve the existing prefix/suffix derivation shape only if the coordinated contract explicitly retains it.

- HashUtils.getHashPrefixAndSuffix imports java.security.MessageDigest, invokes get<MessageDigest>(), and syntactically chains digest(password.toByteArray()) from that expression.
- The reviewed HashUtils source contains no explicit MessageDigest.getInstance invocation or algorithm-name argument.
- The candidate digest result is formatted, uppercased, and returned as a Pair consisting of take(5) and drop(5) portions of the resulting text.
- ScanFragment invokes getHashPrefixAndSuffix with the current password text and uses the resulting pair as the prefix request argument and suffix comparison value.
- MultiPwdActivity invokes getHashPrefixAndSuffix for each MultiPwd password and uses the returned prefix and suffix in the same request-and-response comparison flow.
- ApiRepository.getHashes forwards its prefix argument to ApiService.getHashes and returns the resulting String.
- The supplied evidence does not resolve the concrete type, construction path, algorithm, provider, or runtime configuration of the object returned by get<MessageDigest>().
- The supplied sources establish a request-and-response consumer flow for digest-derived values, but do not establish the API service's expected digest algorithm or format.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008

**Strategy:** Do not make a client-only algorithm substitution. First locate the dependency-injection binding that constructs the MessageDigest, then obtain and coordinate an API/backend contract that supports a versioned SHA-256-derived prefix/suffix lookup and response comparison. Preserve the existing prefix/suffix derivation shape only if the coordinated contract explicitly retains it.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` is the JCA message-digest engine class; `digest(byte[])` performs a final update and completion; completion resets the digest; algorithm availability is provider-dependent and may be affected by configured disabled-algorithm policy.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html) — SHA-1, SHA-256, SHA-384, and SHA-512 are documented `MessageDigest` algorithms with distinct output sizes; standard names are case-insensitive.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — NIST recommends transitioning security uses of SHA-1 to SHA-2 or SHA-3 as soon as possible, and states SHA-2 functions may be used for secure-hash applications.
- [official](https://csrc.nist.gov/news/2022/nist-transitioning-away-from-sha-1-for-all-apps) — NIST describes a transition away from SHA-1 for applications relying on cryptographic hash security.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule declares `SPEC java.security.MessageDigest`, binds `algorithm` in the `getInstance` event patterns, and evaluates `algorithm in {"SHA-256", "SHA-384", "SHA-512"};` along with declared range constraints.
