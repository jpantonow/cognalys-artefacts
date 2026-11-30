<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `lambda$downloadModels$10`

**Project:** `org.woheller69.whobird.debug_54.apk`  
**Class:** `org.tensorflow.lite.examples.soundclassifier.Downloader`  
**Specification:** `MessageDigestSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_FINDING_NO_SAFE_FIX`

## Interpretation

The detector violation was confirmed, but the available evidence does not support a safe automatic code change. This is not classified as a false positive.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

Each reported java.security.MessageDigest.getInstance call is supplied the literal "MD5", which violates the MessageDigestSpec algorithm allow-list requiring SHA-256, SHA-384, or SHA-512 (CLM-001, CLM-002).

## Confirmed facts

- Downloader.java imports java.security.MessageDigest and contains four direct getInstance("MD5").digest(data) expressions at lines 53, 62, 122, and 191.
- The verified MessageDigestSpec governs java.security.MessageDigest and requires the factory algorithm to be one of SHA-256, SHA-384, or SHA-512.
- The MD5 digest output participates in a model-file acceptance decision: mismatches cause deletion and failure-state assignment, whereas matches enable completion-state assignment.
- The examined bounded repository analysis identifies the digest use as an ephemeral runtime discriminator and identifies no persistence, cache, network/protocol, identity, or security sink for the derived value within that analysis scope.
- MD5 and the SHA-2 alternatives named by the evidence are different message-digest algorithms with different specified output lengths, so an algorithm substitution changes the calculated digest value shape.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the fixed expected digest strings are authoritative external artifact checksums, locally generated release metadata, or values with a prior-release compatibility requirement.
- Whether the download URLs and expected digests are updated together under a documented producer or release process.
- Whether the relevant download and verification branches are reachable in the deployed application and under which runtime/provider configuration.
- Whether model acceptance based on these digest comparisons is security-sensitive and attacker-relevant, rather than only a functional artifact-consistency check.
- Whether there are consumers outside the bounded static-analysis scope, including packaged, reflective, generated, or external consumers, that depend on the current digest values.

## Predicate assessment

### `Each governed MessageDigest factory call uses an algorithm in the MessageDigestSpec allow-list.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. Downloader.java invokes java.security.MessageDigest.getInstance with the literal "MD5" at lines 53, 62, 122, and 191. The verified specification allows only SHA-256, SHA-384, or SHA-512 for its algorithm predicate.

### `Each digest(byte[]) invocation in Downloader.java is performed on the MessageDigest instance obtained by the immediately preceding getInstance call in its expression.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. At each of lines 53, 62, 122, and 191, the source directly chains MessageDigest.getInstance("MD5").digest(data). The specification permits the digest(byte[]) branch without an explicit preceding update call.

### `The reported digest computation is reached in a production execution with the stated file and download conditions.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The supplied source defines the computation conditionally on file existence and download paths, but it does not establish a feasible production execution, runtime state, or deployed provider behavior.

### `The fixed expected digest values compared with calculated digests are produced by the same in-process recomputation path as those calculated digests.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The source shows hard-coded expected strings and separately calculates MD5 values from model-file bytes, but it does not show how the expected strings were produced or whether they are governed by an external artifact, release, or backend contract.

### `Within the examined repository slice, the calculated digest-derived values have no identified persistence, network/protocol, identity, or security sink.` — confirmed (the requirement holds)

Evidence IDs: FLOW-001. The bounded repository analysis classifies the value as an ephemeral runtime discriminator and reports no blocking sinks in those categories. This conclusion is limited to the examined repository slice and does not establish the absence of unexamined or external consumers.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not substitute SHA-256 until the producer/release contract for each fixed model and meta-model checksum is identified and SHA-256 expected values can be supplied for the exact artifacts. The remediation must preserve the existing acceptance/rejection decision shape and comparison representation while changing both sides of each comparison consistently.

- Downloader.java imports java.security.MessageDigest and contains four direct getInstance("MD5").digest(data) expressions at lines 53, 62, 122, and 191.
- The verified MessageDigestSpec governs java.security.MessageDigest and requires the factory algorithm to be one of SHA-256, SHA-384, or SHA-512.
- The MD5 digest output participates in a model-file acceptance decision: mismatches cause deletion and failure-state assignment, whereas matches enable completion-state assignment.
- The fixed expected digest strings are governed by an external backend, another repository, or a prior-release contract.
- MD5 and the SHA-2 alternatives named by the evidence are different message-digest algorithms with different specified output lengths, so an algorithm substitution changes the calculated digest value shape.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-005, CLM-007

**Strategy:** Do not substitute SHA-256 until the producer/release contract for each fixed model and meta-model checksum is identified and SHA-256 expected values can be supplied for the exact artifacts. The remediation must preserve the existing acceptance/rejection decision shape and comparison representation while changing both sides of each comparison consistently.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; `getInstance` obtains an implementation; `digest(byte[])` completes a digest after a final update; and Java platform support requirements include SHA-256 and SHA-384.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — The guide documents use of `getInstance`, `update`, and `digest`, including that `digest(byte[])` is a final update followed by completion.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5, SHA-256, SHA-384, and SHA-512 are named message-digest algorithms; their specified digest lengths are 128, 256, 384, and 512 bits respectively; standard algorithm names are case-insensitive.
- [official](https://docs.oracle.com/en/java/javase/13/docs/specs/security/standard-names.html) — The specification notes known cryptanalytic weaknesses in MD5 and assigns applications responsibility for determining whether an algorithm meets their security requirements.
- [official](https://developer.android.com/reference/java/security/MessageDigest) — The Android reference lists MD5, SHA-256, SHA-384, and SHA-512 as supported from API level 1.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule declares `SPEC java.security.MessageDigest`, models `getInstance`, `update`, and `digest` calls, constrains `algorithm` to the three hyphenated SHA-2 spellings, imposes stated bounds predicates, and defines the stated event protocol.
