<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `lambda$downloadModels$10`

**Project:** `org.woheller69.whobird.debug_54.apk`  
**Class:** `org.tensorflow.lite.examples.soundclassifier.Downloader`  
**Specification:** `MessageDigestSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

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

Four java.security.MessageDigest.getInstance calls in Downloader pass the literal "MD5", which violates the MessageDigest rule's required algorithm allow-list of SHA-256, SHA-384, or SHA-512. Their resulting digest strings enforce acceptance of downloaded model and metadata artifacts.

## Confirmed facts

- Downloader contains four literal-MD5 java.security.MessageDigest factory acquisitions, each immediately followed by digest(data).
- The reviewed MD5 digest results are converted to hexadecimal strings and compared with embedded expected digest constants to determine whether local model files are retained, deleted, or treated as successfully downloaded.
- The reviewed digest usage is an artifact-integrity validation mechanism for model and metadata files obtained from fixed URLs, rather than merely a display or in-memory identifier computation.
- The verified MessageDigest specification applies an unconditional factory-algorithm allow-list that excludes the reviewed MD5 literals.
- MD5 has documented cryptanalytic weaknesses, but the supplied evidence does not establish a particular exploit path or attacker capability against these downloads.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the fixed remote artifacts currently match the embedded MD5 constants at runtime.
- Which artifact, if any, is represented by metaModelV1MD5 and whether legacy acceptance remains contractually required.
- Whether any consumer outside the bounded examined scope depends on the digest representation, expected constants, or legacy accepted values.
- Whether the reviewed download-validation branches are reachable in the deployed application and provider environment.
- Which exact CrySL specification revision and alias handling were used by the reporting detector; the verified primary specification shows only hyphenated SHA-2 allow-list spellings.

## Predicate assessment

### `Each reviewed MessageDigest acquisition resolves to java.security.MessageDigest.getInstance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. Downloader imports java.security.MessageDigest and invokes MessageDigest.getInstance at four reviewed locations; the supplied specification governs that type.

### `Each reviewed MessageDigest factory algorithm is a member of the specification allow-list {SHA-256, SHA-384, SHA-512}.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. All four reviewed factory calls use the literal "MD5", while the verified specification permits only SHA-256, SHA-384, and SHA-512.

### `Each reviewed digest(byte[]) computation is preceded by its MessageDigest acquisition on the same chained expression.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001, WEB-001. Each reviewed computation has the form MessageDigest.getInstance("MD5").digest(data). The specification permits the digest(byte[]) branch after Get without a separate update call.

### `Downloaded model artifacts are accepted only when the computed digest text equals the expected constant(s) checked by the corresponding download path.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The model download path deletes the file and marks its download unfinished unless calcModelMD5 equals model16MD5 or model32MD5. The metadata download path deletes the file and marks its download unfinished unless calcMetaModelMD5 equals metaModelMD5.

### `Every expected digest constant used by the reviewed artifact-validation paths has a verified governed-algorithm value for the corresponding downloaded artifact.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The reviewed source supplies MD5 constants and fixed download URLs, but it does not itself establish that replacement values were computed from the current remote artifact bytes. It also includes the legacy metaModelV1MD5 acceptance path in checkModels.

### `The derived digest text has no persisted, transmitted, protocol, identity, or external-consumer use outside the examined scope.` — unknown (the evidence does not decide)

Evidence IDs: FLOW-001, SRC-001. The supplied bounded analysis reports no such sink in its examined slice, but absence from that examined scope does not establish absence from all repository, packaged, reflective, or external consumers.

## Migration assessment

**Usage kind:** `security`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Replace all four java.security.MessageDigest MD5 acquisitions in Downloader with SHA-256; replace metaModelMD5, model16MD5, and model32MD5 with the exact authorized SHA-256 values; and remove the metaModelV1MD5 acceptance path rather than retaining MD5 for legacy metadata. Preserve the existing download URLs, variant-selection logic, comparison/deletion flow, and completion-flag behavior.

- Downloader contains four literal-MD5 java.security.MessageDigest factory acquisitions, each immediately followed by digest(data).
- The reviewed MD5 digest results are converted to hexadecimal strings and compared with embedded expected digest constants to determine whether local model files are retained, deleted, or treated as successfully downloaded.
- The reviewed digest usage is an artifact-integrity validation mechanism for model and metadata files obtained from fixed URLs, rather than merely a display or in-memory identifier computation.
- The verified MessageDigest specification applies an unconditional factory-algorithm allow-list that excludes the reviewed MD5 literals.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: MD-CLAIM-001, MD-CLAIM-002, MD-CLAIM-003, MD-CLAIM-004

**Strategy:** Replace all four java.security.MessageDigest MD5 acquisitions in Downloader with SHA-256; replace metaModelMD5, model16MD5, and model32MD5 with the exact authorized SHA-256 values; and remove the metaModelV1MD5 acceptance path rather than retaining MD5 for legacy metadata. Preserve the existing download URLs, variant-selection logic, comparison/deletion flow, and completion-flag behavior.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; `getInstance` obtains an implementation; `digest(byte[])` completes a digest after a final update; and Java platform support requirements include SHA-256 and SHA-384.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — The guide documents use of `getInstance`, `update`, and `digest`, including that `digest(byte[])` is a final update followed by completion.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5, SHA-256, SHA-384, and SHA-512 are named message-digest algorithms; their specified digest lengths are 128, 256, 384, and 512 bits respectively; standard algorithm names are case-insensitive.
- [official](https://docs.oracle.com/en/java/javase/13/docs/specs/security/standard-names.html) — The specification notes known cryptanalytic weaknesses in MD5 and assigns applications responsibility for determining whether an algorithm meets their security requirements.
- [official](https://developer.android.com/reference/java/security/MessageDigest) — The Android reference lists MD5, SHA-256, SHA-384, and SHA-512 as supported from API level 1.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule declares `SPEC java.security.MessageDigest`, models `getInstance`, `update`, and `digest` calls, constrains `algorithm` to the three hyphenated SHA-2 spellings, imposes stated bounds predicates, and defines the stated event protocol.
