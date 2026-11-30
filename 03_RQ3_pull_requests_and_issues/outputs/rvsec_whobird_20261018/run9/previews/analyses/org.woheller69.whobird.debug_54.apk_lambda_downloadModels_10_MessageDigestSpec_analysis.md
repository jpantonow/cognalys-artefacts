<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `lambda$downloadModels$10`

**Project:** `org.woheller69.whobird.debug_54.apk`  
**Class:** `org.tensorflow.lite.examples.soundclassifier.Downloader`  
**Specification:** `MessageDigestSpec`  
**Decision:** `SAFE_INTERNAL_DIGEST_MIGRATION`  
**Review status:** `SAFE_INTERNAL_DIGEST_MIGRATION`

## Interpretation

The LLM analysis was not available as valid JSON.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `confirmed`
- **Scope:** `complete`
- **Generation:** `supported`
- **Publication:** `eligible_after_validation`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

Each of the four reviewed java.security.MessageDigest.getInstance calls supplies the literal algorithm "MD5", which is outside the MessageDigest rule's allowed SHA-2 algorithm set. These digests gate acceptance of files downloaded from fixed URLs and deletion of mismatching artifacts [CLM-001, CLM-002, CLM-003, CLM-004, CLM-005].

## Confirmed facts

- Downloader.java contains four statically literal MD5 MessageDigest acquisitions, each immediately followed by digest(data).
- The governed algorithm constraint is not satisfied at each of the four reviewed factory calls because MD5 is not in the verified specification allow-list.
- The MD5 digest results are rendered as hexadecimal strings and used to decide whether model artifacts are accepted or deleted.
- The download flows retrieve model artifacts from fixed URL constants before computing and checking their MD5 digests.
- The reviewed usage is an artifact integrity check: computed file digests are compared against fixed expected constants and mismatches reject the files.
- The specification permits the observed getInstance(...).digest(data) shape without a separate update call.

## Unsupported hypotheses

- The source establishes a digest-based artifact-validation mechanism, but does not by itself establish an attacker model, exploitability, or a complete external compatibility contract.

## Missing evidence

- Whether all four reviewed digest paths execute in production and under which Android provider configuration.
- Which artifact, if any, corresponds to the legacy metaModelV1MD5 value and what its SHA-256 digest is.
- Whether fixed expected digest constants or their hexadecimal representation are subject to persisted, cross-release, packaged, or external compatibility contracts.
- Whether the code's hexadecimal conversion is an established artifact-format contract, including behavior for digests with leading zero bytes.
- Whether a fixed expected digest value represents an external backend/repository contract or is exclusively maintained with this client.

## Predicate assessment

### `Each reviewed MessageDigest factory acquisition resolves to java.security.MessageDigest.getInstance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. Downloader.java imports java.security.MessageDigest and invokes MessageDigest.getInstance at lines 53, 62, 122, and 191; the supplied specification governs that type.

### `Each reviewed MessageDigest factory algorithm argument is a member of the specification allow-list {SHA-256, SHA-384, SHA-512}.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. All four reviewed factory calls supply the literal "MD5", while the verified specification permits only SHA-256, SHA-384, and SHA-512.

### `Each reviewed digest(byte[]) call is preceded by its corresponding MessageDigest factory acquisition in the same chained expression.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001, WEB-001. Each occurrence has the form MessageDigest.getInstance("MD5").digest(data). The specification permits digest(byte[]) after Get without a separate update call.

### `The reviewed digest computations use the digest-with-input overload defined by the MessageDigest specification.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The four digest invocations each have one byte-array argument, data, and the supplied specification identifies digest(byte[]) as the DigestWithInput branch.

### `The artifact-acceptance decisions compare the computed file digest representation with fixed expected digest constants.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The code converts each digest byte array using new BigInteger(1, hash).toString(16), assigns the result to calcModelMD5 or calcMetaModelMD5, and compares those strings with model16MD5, model32MD5, metaModelMD5, and, during existing-file checks, metaModelV1MD5.

### `A mismatching computed digest causes the associated downloaded or existing model file to be rejected by deletion.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. checkModels deletes modelFile or metaModelFile after a mismatch; each download worker also deletes its downloaded file and marks the corresponding download as unfinished after a mismatch.

### `The reviewed MD5 computations execute on a feasible deployed runtime path.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source defines the computations and download workers, but the supplied evidence does not establish production execution or provider behavior for the relevant paths.

### `Changing the digest algorithm and expected values preserves all persisted, cross-release, and external compatibility contracts.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-003. The reviewed source does not establish all consumers of the fixed expected values, any legacy-file contract, or any external agreement governing the artifact bytes and expected digest representation.

## Migration assessment

**Usage kind:** `security`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `True`

**Safe strategy:** Use SHA-256 for all four identified internal artifact-validation computations, replace the three verified expected values exactly with the authorized SHA-256 values, and remove acceptance of the unmatched legacy meta-model digest. Preserve the existing download URLs, file names, digest comparison/rejection flow, and mismatch deletion behavior; no fallback algorithm is needed.

- Downloader.java contains four statically literal MD5 MessageDigest acquisitions, each immediately followed by digest(data).
- The governed algorithm constraint is not satisfied at each of the four reviewed factory calls because MD5 is not in the verified specification allow-list.
- The MD5 digest results are rendered as hexadecimal strings and used to decide whether model artifacts are accepted or deleted.
- The download flows retrieve model artifacts from fixed URL constants before computing and checking their MD5 digests.
- The reviewed usage is an artifact integrity check: computed file digests are compared against fixed expected constants and mismatches reject the files.

## Forward compatibility

**Status:** `preserved`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005

**Strategy:** Use SHA-256 for all four identified internal artifact-validation computations, replace the three verified expected values exactly with the authorized SHA-256 values, and remove acceptance of the unmatched legacy meta-model digest. Preserve the existing download URLs, file names, digest comparison/rejection flow, and mismatch deletion behavior; no fallback algorithm is needed.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; `getInstance` obtains an implementation; `digest(byte[])` completes a digest after a final update; and Java platform support requirements include SHA-256 and SHA-384.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — The guide documents use of `getInstance`, `update`, and `digest`, including that `digest(byte[])` is a final update followed by completion.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5, SHA-256, SHA-384, and SHA-512 are named message-digest algorithms; their specified digest lengths are 128, 256, 384, and 512 bits respectively; standard algorithm names are case-insensitive.
- [official](https://docs.oracle.com/en/java/javase/13/docs/specs/security/standard-names.html) — The specification notes known cryptanalytic weaknesses in MD5 and assigns applications responsibility for determining whether an algorithm meets their security requirements.
- [official](https://developer.android.com/reference/java/security/MessageDigest) — The Android reference lists MD5, SHA-256, SHA-384, and SHA-512 as supported from API level 1.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule declares `SPEC java.security.MessageDigest`, models `getInstance`, `update`, and `digest` calls, constrains `algorithm` to the three hyphenated SHA-2 spellings, imposes stated bounds predicates, and defines the stated event protocol.
