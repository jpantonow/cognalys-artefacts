<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `lambda$downloadModels$4`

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

The governed java.security.MessageDigest.getInstance calls select the literal MD5, which violates MessageDigestSpec's required SHA-256/SHA-384/SHA-512 algorithm constraint.

## Confirmed facts

- Downloader contains four source expressions that acquire java.security.MessageDigest with the literal MD5 and immediately invoke digest(data).
- MessageDigestSpec governs java.security.MessageDigest and requires a factory algorithm in the set SHA-256, SHA-384, or SHA-512.
- The reviewed MD5 acquisitions do not satisfy the verified MessageDigestSpec algorithm-membership requirement.
- The calculated model and meta-model digest strings gate local acceptance of files: the code deletes files and clears completion state when the relevant comparison does not match.
- The expected comparison operands at the reviewed sites are static checksum literals declared in Downloader rather than values recomputed by the shown digest expressions.

## Unsupported hypotheses

- The digest comparisons plausibly serve file-integrity or checksum validation for downloaded model files, but the supplied evidence does not establish an adversarial integrity, authentication, or exploit scenario.

## Missing evidence

- Whether the embedded MD5 values are controlled solely by this repository or reflect remote-artifact, release-to-release, or other external compatibility requirements.
- Whether the checksum comparisons are intended as adversarial integrity verification, non-adversarial corruption detection, or another file-acceptance discriminator.
- Whether any code or deployment process outside the supplied evidence persists, distributes, regenerates, or otherwise relies on the expected checksum values.
- Whether each reviewed branch is reachable in production and whether the deployed Android/runtime provider supports a candidate governed algorithm.
- Whether the exact detector rule revision used for the report is the same as the supplied verified specification revision.

## Predicate assessment

### `Each reviewed MessageDigest factory acquisition selects an algorithm in the MessageDigestSpec allow-list.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The four reviewed java.security.MessageDigest.getInstance calls use the literal "MD5". The verified specification allows only SHA-256, SHA-384, and SHA-512.

### `Each reviewed factory acquisition resolves to java.security.MessageDigest, the type governed by MessageDigestSpec.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source imports java.security.MessageDigest and uses MessageDigest.getInstance; the supplied binding facts resolve all four factory calls uniquely to java.security.MessageDigest.

### `Each reviewed digest computation invokes digest(byte[]) on the MessageDigest instance acquired in the same chained source expression.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001, WEB-001. Each reviewed expression has the form MessageDigest.getInstance("MD5").digest(data). The specification permits digest(byte[]) after acquisition without a separate update call.

### `The reviewed MessageDigest call sequence conforms to all MessageDigestSpec requirements.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. Although the source uses the permitted direct digest(byte[]) branch after acquisition, the required factory-algorithm allow-list predicate does not hold for the MD5 acquisitions.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The reviewed MessageDigest call sequence conforms to all MessageDigestSpec requirements.**
  Although the source uses the permitted direct digest(byte[]) branch after acquisition, the required factory-algorithm allow-list predicate does not hold for the MD5 acquisitions.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** A client-only algorithm substitution is not safe: the static MD5 checksum literals must be replaced by SHA-256 values generated for the exact model artifacts by their authoritative producer. After that producer and any release/distribution contract are identified, migrate every coupled digest computation and expected value together while retaining the current local accept/reject behavior and hexadecimal comparison shape.

- Downloader contains four source expressions that acquire java.security.MessageDigest with the literal MD5 and immediately invoke digest(data).
- MessageDigestSpec governs java.security.MessageDigest and requires a factory algorithm in the set SHA-256, SHA-384, or SHA-512.
- The reviewed MD5 acquisitions do not satisfy the verified MessageDigestSpec algorithm-membership requirement.
- The calculated model and meta-model digest strings gate local acceptance of files: the code deletes files and clears completion state when the relevant comparison does not match.
- The expected comparison operands at the reviewed sites are static checksum literals declared in Downloader rather than values recomputed by the shown digest expressions.
- The source does not establish the provenance or authority of the static expected checksum values.

## Forward compatibility

**Status:** `unknown`

Claim IDs: C-001, C-002, C-003, C-004, C-005, C-006

**Strategy:** A client-only algorithm substitution is not safe: the static MD5 checksum literals must be replaced by SHA-256 values generated for the exact model artifacts by their authoritative producer. After that producer and any release/distribution contract are identified, migrate every coupled digest computation and expected value together while retaining the current local accept/reject behavior and hexadecimal comparison shape.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest documents digest computation through getInstance, update and digest overloads; digest(byte[]) performs a final update and completes the operation.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html) — MD5 is a 128-bit standard message-digest algorithm name; SHA-256, SHA-384, and SHA-512 have 256-, 384-, and 512-bit outputs.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — SHA-2 algorithms may be used for applications employing secure hash algorithms, and NIST encourages at least SHA-256 where interoperability is required.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule declares `SPEC java.security.MessageDigest`, models getInstance/update/digest event patterns, and constrains `algorithm` to SHA-256, SHA-384, or SHA-512.
