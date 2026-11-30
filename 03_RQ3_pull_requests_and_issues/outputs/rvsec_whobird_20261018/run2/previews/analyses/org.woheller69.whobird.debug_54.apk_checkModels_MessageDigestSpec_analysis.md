<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `checkModels`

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
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

Both java.security.MessageDigest.getInstance calls in Downloader.checkModels pass the literal "MD5", which violates the MessageDigestSpec constraint requiring SHA-256, SHA-384, or SHA-512. [CLM-001, CLM-002]

## Confirmed facts

- `Downloader.checkModels` contains two calls to `java.security.MessageDigest.getInstance("MD5").digest(data)`, one for the model file and one for the meta-model file.
- The MD5 literals supplied to the two `checkModels` MessageDigest factory calls do not satisfy the verified MessageDigestSpec algorithm allow-list.
- The calculated digest strings in `checkModels` are compared with four fixed MD5-formatted string constants, and failed comparisons trigger deletion of the corresponding file.
- `checkModels` returns a boolean based on the model and meta-model digest comparisons, and its resolved `DownloadActivity.onResume` caller uses a true result before navigating to `MainActivity`.

## Unsupported hypotheses

None reported.

## Missing evidence

- Who produced each fixed expected MD5 string, and what process updates it when the downloadable model artifacts change?
- Whether any released version, external artifact producer, repository, service, or packaging workflow relies on the existing MD5-derived strings.
- Whether the digest comparison is intended to defend against adversarial modification or is solely an application-level model-version/validity discriminator.
- Which providers and Android runtime configurations execute the factory calls in deployment, and whether they support a chosen governed algorithm.
- Whether the observed callers are reached in production runtime paths; source callers establish call relationships but not lifecycle execution.

## Predicate assessment

### `The `checkModels` factory calls resolve to `java.security.MessageDigest.getInstance(String)`.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The target source imports `java.security.MessageDigest` and invokes `MessageDigest.getInstance("MD5")`; call-binding evidence resolves both target calls to the governed JCA type.

### `Each `checkModels` factory algorithm argument belongs to the verified MessageDigestSpec allow-list {`SHA-256`, `SHA-384`, `SHA-512`}.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. Both factory calls in `checkModels` pass the compile-time literal `"MD5"`, while the verified specification requires one of the three listed SHA-2 literals.

### `Each reviewed `checkModels` digest computation follows its MessageDigest acquisition and uses the permitted `digest(byte[])` computation branch.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001, WEB-001. Each relevant expression is `MessageDigest.getInstance("MD5").digest(data)`. The source therefore establishes acquisition before `digest(data)`, and the specification permits `digest(byte[])` directly after Get without an explicit `update` call.

### `The expected digest values compared by `checkModels` are recomputed from live data by the same code path in the same process.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, FLOW-001. The computed values are compared with fixed string literals declared as class fields (`model16MD5`, `model32MD5`, `metaModelMD5`, and `metaModelV1MD5`), rather than with values recomputed in `checkModels`.

### `The examined source establishes that changing the digest algorithm preserves every expected-value compatibility contract.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, FLOW-001. The source establishes fixed expected MD5 strings, but does not establish their producer, provenance, update mechanism, or whether another release, service, artifact, or distribution channel depends on those values.

### `The reviewed digest use satisfies an established adversarial security requirement.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source establishes file-content digest comparisons and deletion on mismatch, but an equality comparison alone does not establish an attacker model, authentication requirement, or adversarial integrity requirement.

### `The reviewed `checkModels` execution path is reachable in the deployed application runtime.` — unknown (the evidence does not decide)

Evidence IDs: CALL-001, SRC-002. A resolved call exists in `DownloadActivity.onResume`, but supplied source does not establish actual installation, activity lifecycle execution, or runtime path feasibility.

### `A provider supporting a governed replacement algorithm is available in the deployed Android runtime.` — unknown (the evidence does not decide)

Evidence IDs: BUILD-001, WEB-001, WEB-006. The build declares a minimum Android SDK, but the supplied evidence does not identify the deployed provider set or establish runtime support for a particular replacement algorithm in every deployment.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The expected digest values compared by `checkModels` are recomputed from live data by the same code path in the same process.**
  The computed values are compared with fixed string literals declared as class fields (`model16MD5`, `model32MD5`, `metaModelMD5`, and `metaModelV1MD5`), rather than with values recomputed in `checkModels`.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not make a client-only algorithm substitution. Establish the authoritative producer and lifecycle of the four fixed expected digests, obtain SHA-256 values for the corresponding model artifacts, and migrate every producer and consumer governed by that contract together. The surrounding comparison and mismatch-handling behavior must remain intact.

- `Downloader.checkModels` contains two calls to `java.security.MessageDigest.getInstance("MD5").digest(data)`, one for the model file and one for the meta-model file.
- The MD5 literals supplied to the two `checkModels` MessageDigest factory calls do not satisfy the verified MessageDigestSpec algorithm allow-list.
- The calculated digest strings in `checkModels` are compared with four fixed MD5-formatted string constants, and failed comparisons trigger deletion of the corresponding file.
- The supplied source does not establish whether the fixed expected MD5 strings are maintained solely by this repository or originate from an external, persisted, or cross-release value contract.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-005

**Strategy:** Do not make a client-only algorithm substitution. Establish the authoritative producer and lifecycle of the four fixed expected digests, obtain SHA-256 values for the corresponding model artifacts, and migrate every producer and consumer governed by that contract together. The surrounding comparison and mismatch-handling behavior must remain intact.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; `getInstance` selects an implementation; `digest(byte[])` performs final input processing and completes the digest.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5, SHA-256, SHA-384, and SHA-512 have documented digest lengths, and standard algorithm naming is specified here.
- [official](https://docs.oracle.com/javase/8/docs/technotes/guides/security/StandardNames.html) — Oracle notes known MD5 weaknesses and places responsibility for determining suitability on the application.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — NIST encourages use of SHA-2 for applications requiring secure hash algorithms.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — The JDK 8 `MessageDigest` API documents its required-algorithm baseline, including SHA-256.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Algorithm availability can be provider-specific.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is scoped to `java.security.MessageDigest`, declares the listed event shapes, and requires `algorithm in {"SHA-256", "SHA-384", "SHA-512"}` among its constraints.
