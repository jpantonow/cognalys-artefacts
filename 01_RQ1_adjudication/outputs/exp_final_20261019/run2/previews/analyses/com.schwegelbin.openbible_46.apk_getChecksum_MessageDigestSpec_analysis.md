<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `getChecksum`

**Project:** `com.schwegelbin.openbible_46.apk`  
**Class:** `com.schwegelbin.openbible.logic.GettersKt`  
**Specification:** `MessageDigestSpec`  
**Decision:** `EXTERNAL_DIGEST_CONTRACT_NO_CLIENT_ONLY_FIX`  
**Review status:** `EXTERNAL_DIGEST_CONTRACT_NO_CLIENT_ONLY_FIX`

## Interpretation

The digest participates in an external contract. A client-only algorithm replacement is not compatible with the supplied evidence.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `confirmed`
- **Scope:** `complete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA-1

## Confirmed cause

The reported constraint is violated: getChecksum invokes java.security.MessageDigest.getInstance with the literal "SHA-1", which is outside MessageDigestSpec's allowed SHA-256/SHA-384/SHA-512 set.

## Confirmed facts

- getChecksum creates a java.security.MessageDigest instance with the literal algorithm name "SHA-1".
- SHA-1 reached the governed call at Getters.kt:130 in each of 62 recorded runtime reports.
- The selected SHA-1 algorithm does not satisfy the verified MessageDigestSpec algorithm-membership condition.
- getChecksum computes a digest over bytes read from its File receiver and returns its hexadecimal encoding on the successful path.
- The returned checksum is used in getUpdateList as a comparison value against Translation.sha, with a mismatch able to initiate a translation download.
- The comparison's expected sha value is supplied through the translations index JSON, and supplied source includes an external download path for that index.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether Translation.sha is generated with SHA-1, uses the same hexadecimal encoding, or represents an external algorithm-tagged contract.
- Whether translations.json and its sha values are exclusively backend-provided in all supported deployment and update paths.
- Whether any persisted, transmitted, indexed, or cross-release checksum consumers exist outside the identified comparison.
- Whether the checksum comparison is intended as adversarial integrity verification rather than update detection.
- Whether all update calls satisfy the specification's positive-length and array-range predicates.

## Predicate assessment

### `The MessageDigest factory call is resolved to java.security.MessageDigest.getInstance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The target source imports java.security.MessageDigest and invokes MessageDigest.getInstance in getChecksum; the specification governs exactly java.security.MessageDigest.

### `The selected MessageDigest algorithm belongs to the specification allow-list.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source literal is "SHA-1", while the verified specification admits only SHA-256, SHA-384, and SHA-512. Runtime measurement also recorded SHA-1 reaching this governed call in 62 runs.

### `The MessageDigest acquisition occurs before each lexical update and digest operation on md.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SEQ-001. getChecksum assigns the factory result to md before the FileInputStream loop, invokes md.update inside the loop, and invokes md.digest after the loop.

### `Each digest() completion is preceded by one or more update operations on md.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The digest() call is unconditional after the read loop, but the source contains no guard requiring the loop to execute at least once. Therefore the method does not enforce the required update-before-digest branch for every execution.

### `Every update(byte[], offset, length) invocation satisfies the specification's positive-length and array-range conditions.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source establishes offset 0 and a ByteArray(1024) buffer, but it does not itself establish the possible values of bytesRead returned by FileInputStream.read or all resulting range and positivity conditions required by the specification.

### `The digest result is converted to a hexadecimal String before getChecksum returns it on the successful path.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, CALLEE-001. getChecksum passes md.digest() to bytesToHex, and bytesToHex constructs and returns a String from two lowercase hexadecimal characters per input byte.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **Each digest() completion is preceded by one or more update operations on md.**
  The digest() call is unconditional after the read loop, but the source contains no guard requiring the loop to execute at least once. Therefore the method does not enforce the required update-before-digest branch for every execution.

## Migration assessment

**Usage kind:** `external_contract`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** A safe remediation requires a coordinated producer-and-client migration, not a client-only algorithm substitution: the owner of the translations index must define and publish an interoperable SHA-256 (or other governed) expected-digest representation, preferably with explicit algorithm/version identification during any transition, and the client must consume that representation consistently. Retire SHA-1 only after the producer contract and any legacy index behavior are validated.

- getChecksum creates a java.security.MessageDigest instance with the literal algorithm name "SHA-1".
- The selected SHA-1 algorithm does not satisfy the verified MessageDigestSpec algorithm-membership condition.
- The returned checksum is used in getUpdateList as a comparison value against Translation.sha, with a mismatch able to initiate a translation download.
- The comparison's expected sha value is supplied through the translations index JSON, and supplied source includes an external download path for that index.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-003, CLM-005, CLM-006

**Strategy:** A safe remediation requires a coordinated producer-and-client migration, not a client-only algorithm substitution: the owner of the translations index must define and publish an interoperable SHA-256 (or other governed) expected-digest representation, preferably with explicit algorithm/version identification during any transition, and the client must consume that representation consistently. Retire SHA-1 only after the producer contract and any legacy index behavior are validated.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; `digest(byte[])` performs a final update then completes; completion resets the object; `getInstance` selects an implementation through providers.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Documents standard SHA algorithm names, case-insensitive naming, output sizes, and Java SE required-algorithm information.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Oracle provider documentation lists SHA-256, SHA-384, and SHA-512 among MessageDigest algorithms.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Supports the distinction between Java SE requirements and individual provider support on older platforms.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — NIST directs federal agencies to transition away from SHA-1 and use SHA-2 or SHA-3 alternatives, and encourages at least SHA-256 where hash interoperability is required.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — Declares `SPEC java.security.MessageDigest`, the `getInstance`, `update`, and `digest` event patterns, the event protocol, and the SHA-256/SHA-384/SHA-512 membership condition.
- [official](https://csrc.nist.gov/files/pubs/fips/180-4/final/docs/fips180-4.pdf) — FIPS PUB 180-4 defines SHA-1 and specifies its 160-bit message-digest output.
