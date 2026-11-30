<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `<init>`

**Project:** `org.jimvixx.smsecure.debug_10400.apk`  
**Class:** `org.jimvixx.smsecure.ConversationListAdapter`  
**Specification:** `MessageDigestSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `non_security`
- **Scope:** `incomplete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA1

## Confirmed cause

ConversationListAdapter constructs a governed java.security.MessageDigest with the literal "SHA1", which violates the MessageDigestSpec factory-algorithm allow-list requiring SHA-256, SHA-384, or SHA-512.

## Confirmed facts

- ConversationListAdapter acquires a java.security.MessageDigest using the literal algorithm argument "SHA1" and stores it in its final digest field.
- The verified MessageDigest specification governs java.security.MessageDigest and requires its factory algorithm argument to be one of SHA-256, SHA-384, or SHA-512.
- The source violates the verified specification's factory-algorithm membership requirement because "SHA1" is outside its stated allow-list.
- The digest is computed from a string formed from a thread ID and recipient IDs, converted to a long, and returned as the adapter item ID.
- The source structurally uses the digest-derived value as a RecyclerView stable-ID/runtime-discriminator value.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether any consumer of ConversationListAdapter.getItemId persists, transmits, exports, or compares its digest-derived value against a value from another process, repository, or release.
- Whether the runtime-discriminator use is the complete purpose of the digest-derived value or merely its directly observed local use.
- Whether the relevant adapter construction and getItemId execution paths are feasible in production.
- Which Android runtime and provider configuration apply, and whether candidate governed algorithms are supported there.
- Which exact MessageDigestSpec revision and alias-normalization behavior produced the detector report.

## Predicate assessment

### `The MessageDigest factory acquisition resolves to java.security.MessageDigest.getInstance(String).` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The target imports java.security.MessageDigest and assigns MessageDigest.getInstance("SHA1") to the MessageDigest-typed digest field. The verified specification governs exactly java.security.MessageDigest.

### `The factory algorithm argument belongs to the verified specification allow-list {"SHA-256", "SHA-384", "SHA-512"}.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The factory argument is the literal "SHA1", which is not one of the three allowed literals in the verified specification.

### `The field-held MessageDigest has a modeled digest(byte[]) computation after its factory acquisition.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The constructor assigns the digest field from getInstance("SHA1"). getItemId later invokes digest.digest(builder.toString().getBytes()) on that field. The specification permits digest(byte[]) after Get without an explicit update.

### `The digest-derived value is used only as an in-process runtime discriminator and has no persisted, transmitted, externally compared, identity, or security-sensitive consumer.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-003. The supplied target source shows the value returned from getItemId, but does not establish every framework consumer, persistence behavior, external contract, or security-related use of that returned value.

### `The MessageDigest factory call is reached at runtime with the shown algorithm value.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-003. The source establishes construction sites and the literal argument, but it does not establish production-path execution or deployed runtime behavior.

### `The deployed Android runtime has a provider that supports the selected algorithm.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-001. The source catches NoSuchAlgorithmException, but the deployed provider set and runtime behavior are not supplied.

### `The digest use serves a security function requiring collision resistance, authentication, integrity verification, password storage, key derivation, or signatures.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-006. The source uses the digest output to produce getItemId values. Neither that use nor an equality-free digest computation establishes a security purpose.

## Migration assessment

**Usage kind:** `runtime_discriminator`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Use the policy-preferred governed literal "SHA-256" in place of "SHA1" while preserving the constructor, the MessageDigest field, getItemId return type, and the existing byte-to-long derivation shape. This changes stable-ID values, so publication requires review of any persisted, cross-process, or cross-release contract before relying on the change as compatible.

- ConversationListAdapter acquires a java.security.MessageDigest using the literal algorithm argument "SHA1" and stores it in its final digest field.
- The verified MessageDigest specification governs java.security.MessageDigest and requires its factory algorithm argument to be one of SHA-256, SHA-384, or SHA-512.
- The source violates the verified specification's factory-algorithm membership requirement because "SHA1" is outside its stated allow-list.
- The digest is computed from a string formed from a thread ID and recipient IDs, converted to a long, and returned as the adapter item ID.
- The source structurally uses the digest-derived value as a RecyclerView stable-ID/runtime-discriminator value.
- The supplied evidence does not establish whether changing the derived digest value would affect persisted data, wire formats, external consumers, or values produced by another release or repository.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: MD-001, MD-002, MD-003, MD-004, MD-005, MD-007

**Strategy:** Use the policy-preferred governed literal "SHA-256" in place of "SHA1" while preserving the constructor, the MessageDigest field, getItemId return type, and the existing byte-to-long derivation shape. This changes stable-ID values, so publication requires review of any persisted, cross-process, or cross-release contract before relying on the change as compatible.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; `digest(byte[])` performs a final update followed by completion; factories use algorithm names and may throw `NoSuchAlgorithmException`; current Java SE required algorithms include SHA-1, SHA-256, and SHA-384.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — The standard name is `SHA-1`; SHA-1, SHA-256, SHA-384, and SHA-512 have 160-, 256-, 384-, and 512-bit digest lengths respectively.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — General-purpose applications should avoid explicitly requesting a named provider; Oracle's SUN provider lists SHA-512.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Java SE 8 requires MD5, SHA-1, and SHA-256 for `MessageDigest`; it does not list SHA-384 or SHA-512 as required algorithms.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is headed `SPEC java.security.MessageDigest`, declares `getInstance`, `update`, and `digest` event forms, requires `Get, (DWOU | (Update+, Digest))+`, and applies `algorithm in {"SHA-256", "SHA-384", "SHA-512"};`.
- [official](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-131Ar2.pdf) — SHA-1 treatment is purpose-dependent; SHA-2 algorithms are acceptable for all hash-function applications; a MAC is a keyed construction distinct from an unkeyed message digest.
