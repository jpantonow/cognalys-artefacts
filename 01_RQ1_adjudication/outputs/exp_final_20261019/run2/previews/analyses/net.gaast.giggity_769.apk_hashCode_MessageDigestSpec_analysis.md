<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `hashCode`

**Project:** `net.gaast.giggity_769.apk`  
**Class:** `net.gaast.giggity.Schedule$Item`  
**Specification:** `MessageDigestSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `non_security`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

The hashCode override calls the governed MessageDigest factory with the literal algorithm MD5, which violates the MessageDigest specification's required SHA-256, SHA-384, or SHA-512 algorithm constraint.

## Confirmed facts

- Schedule.Item.hashCode is an Object.hashCode override that uses java.security.MessageDigest with the literal algorithm argument "MD5".
- The verified MessageDigest specification governs java.security.MessageDigest and requires the factory algorithm to be SHA-256, SHA-384, or SHA-512.
- The reviewed source violates the specification's algorithm-membership requirement because the governed factory argument is the literal MD5.
- The normal source path computes a digest over the item's URL string and returns an int decoded from the first four digest bytes.
- The source contains a fallback path that returns super.hashCode() when MessageDigest acquisition throws NoSuchAlgorithmException.

## Unsupported hypotheses

- The reviewed evidence establishes a runtime-discriminator/hashCode use but does not establish a security-sensitive digest purpose.

## Missing evidence

- Whether any consumer outside the bounded analyzed flow relies on the exact returned int across application runs, releases, persistence boundaries, or process boundaries.
- Whether the source comment about notification and alarm IDs corresponds to a reachable current sink for this particular hashCode return value.
- Whether the digest-derived int participates in any unexamined Android framework, reflective, packaged, or external integration.
- Whether the hashCode implementation is required to preserve an externally defined identifier contract.
- Whether the digest use has a security-sensitive purpose; the supplied source and specification do not establish one.

## Predicate assessment

### `The factory acquisition is a call to java.security.MessageDigest.getInstance with an algorithm argument.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. Schedule.Item.hashCode imports MessageDigest and assigns MessageDigest.getInstance("MD5") to md5. The verified specification governs java.security.MessageDigest factory calls.

### `The selected MessageDigest algorithm is in the specification allow-list of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source supplies the literal "MD5" to MessageDigest.getInstance. MD5 is not one of the verified specification's allowed algorithm values.

### `The MessageDigest computation follows the modeled acquisition, update, and completion order.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. On the normal try-block path, the source acquires md5, invokes md5.update(getUrl().getBytes()), and then invokes md5.digest(). The specification permits Get followed by one or more Update events and digest().

### `The update invocation uses a MessageDigest overload modeled by the specification.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source passes the byte array returned by getUrl().getBytes() to md5.update(...). The verified specification models update(byte[]).

### `The digest result is folded from its first four bytes into the int returned by hashCode.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The source assigns md5.digest() to raw and returns ByteBuffer.wrap(raw, 0, 4).getInt().

### `Within the analyzed derived-value-consumer scope, the returned digest-derived value has no identified persisted or transmitted consumer.` — confirmed (the requirement holds)

Evidence IDs: FLOW-001. The consumer analysis classifies the value as not persisted and not transmitted, but its documented bounded lexical analysis does not establish universal absence outside the examined flow scope.

### `The hashCode result has an established external or cross-release value contract.` — unknown (the evidence does not decide)

Evidence IDs: . The supplied source and examined consumer analysis do not establish a protocol, persisted representation, external expected value, or cross-release contract for the returned int. The external-contract scope is explicitly unknown.

### `The digest use serves an adversarial integrity, authentication, password, or other security-sensitive purpose.` — unknown (the evidence does not decide)

Evidence IDs: . The source establishes a hashCode override and a comparison tiebreaker use, but neither the source nor the MessageDigest specification establishes a security purpose. The specification expressly warns against inferring one from digest use alone.

## Migration assessment

**Usage kind:** `runtime_discriminator`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `True`

**Safe strategy:** Remove the MessageDigest-based implementation from the hashCode override and use the repository-authorized non-cryptographic hash of the same URL-derived value. This removes the governed factory call, exception fallback handling, and digest-byte folding while retaining the int-returning hashCode contract and the existing participating value.

- Schedule.Item.hashCode is an Object.hashCode override that uses java.security.MessageDigest with the literal algorithm argument "MD5".
- The verified MessageDigest specification governs java.security.MessageDigest and requires the factory algorithm to be SHA-256, SHA-384, or SHA-512.
- The reviewed source violates the specification's algorithm-membership requirement because the governed factory argument is the literal MD5.
- The normal source path computes a digest over the item's URL string and returns an int decoded from the first four digest bytes.
- The source contains a fallback path that returns super.hashCode() when MessageDigest acquisition throws NoSuchAlgorithmException.
- The reviewed evidence establishes a runtime-discriminator/hashCode use but does not establish a security-sensitive digest purpose.

## Forward compatibility

**Status:** `preserved`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005, CLM-006

**Strategy:** Remove the MessageDigest-based implementation from the hashCode override and use the repository-authorized non-cryptographic hash of the same URL-derived value. This removes the governed factory call, exception fallback handling, and digest-byte folding while retaining the int-returning hashCode contract and the existing participating value.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; callers obtain an instance, update it or use `digest(byte[])`, and complete it with `digest`. Provider availability affects `getInstance`; SHA-256 and SHA-384 are required platform algorithms while SHA-512 is not stated as universally required.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5, SHA-256, SHA-384, and SHA-512 have documented output sizes of 128, 256, 384, and 512 bits, respectively.
- [official](https://docs.oracle.com/en/java/javase/25/security/security-developer-guide.pdf) — Use standard algorithm names because provider aliases may differ; algorithm choice should be based on current guidance and task appropriateness.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Oracle JDK 25 documents MD5, SHA-256, SHA-384, and SHA-512 among SUN-provider `MessageDigest` algorithms.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is scoped as `SPEC java.security.MessageDigest`; it models specified `getInstance`, `update`, and `digest` patterns and constrains `algorithm` to `SHA-256`, `SHA-384`, or `SHA-512`.
- [official](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-131Ar2.pdf) — NIST SP 800-131A Rev. 2 identifies SHA-2-family hash functions, including SHA-256, SHA-384, and SHA-512, as acceptable for hash-function applications within its stated guidance.
- [primary](https://www.rfc-editor.org/rfc/rfc1321) — RFC 1321 specifies the MD5 Message-Digest Algorithm.
