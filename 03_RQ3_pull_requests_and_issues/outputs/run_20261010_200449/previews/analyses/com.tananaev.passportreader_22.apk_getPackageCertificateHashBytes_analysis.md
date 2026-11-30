<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `getPackageCertificateHashBytes`

**Project:** `com.tananaev.passportreader_22.apk`  
**Class:** `com.google.android.gms.common.util.AndroidUtilsLight`  
**Specification:** `MessageDigestSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_FINDING_NO_SAFE_FIX`

## Interpretation

The detector violation was confirmed, but the available evidence does not support a safe automatic code change. This is not classified as a false positive.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `unknown`
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA-1

## Confirmed cause

The rendered detector message identifies SHA-1 as the algorithm at the reported MessageDigest constraint event, and SHA-1 is outside the verified rule allow-list of SHA-256, SHA-384, and SHA-512. This establishes the reported constraint violation, but the source-level invocation and owning dependency artifact are not available in the packet.

## Confirmed facts

- The supplied target-method evidence contains no source-file path, imports, or method content for getPackageCertificateHashBytes.
- The dependency context classifies com.google.android.gms.common.util.AndroidUtilsLight as an external dependency class, while artifact ownership is ambiguous.
- The examined build configuration declares Firebase analytics and Firebase Crashlytics only for the google flavor through version-catalog aliases.
- The supplied version-catalog analysis lists firebase-analytics and firebase-crashlytics module declarations without version expressions.
- The repository app configuration has versionCode 23, whereas the dependency context reports analyzed APK version code 22.
- The supplied current CrySL rule is scoped to java.security.MessageDigest and models getInstance, update, and digest events, with an algorithm allow-list limited to SHA-256, SHA-384, and SHA-512.
- Android documents SHA-256, SHA-384, and SHA-512 MessageDigest support from API level 1; the supplied application configuration has minSdk 23.

## Unsupported hypotheses

- Changing a SHA-1 digest to SHA-256 changes the defined digest output length from 160 bits to 256 bits, but the reported method's consumers and compatibility contract are not established.

## Missing evidence

- Which exact artifact and resolved version provide com.google.android.gms.common.util.AndroidUtilsLight in the analyzed build?
- Does the reported method invoke java.security.MessageDigest.getInstance, and if so, what expression supplies its algorithm argument?
- What receiver-specific MessageDigest event sequence, if any, occurs in the reported method?
- What input bytes are digested, and where does the digest result flow after computation?
- Does the repository revision correspond to the analyzed APK despite the reported version-code mismatch?
- Which CrySL rule revision and scanner implementation produced the report, and how do they handle unhyphenated SHA-2 aliases?

## Predicate assessment

### `The reported invocation is resolved to a java.security.MessageDigest.getInstance(String) or getInstance(String, provider) call.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-005. The governed receiver and factory invocation cannot be established because the supplied target-method evidence has no source content.

### `The algorithm argument at the reported governed factory call is a member of the supplied CrySL rule allow-list {SHA-256, SHA-384, SHA-512}.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-005. The supplied current CrySL source defines this allow-list, but no target invocation or algorithm expression is available to evaluate against it.

### `The receiver-specific MessageDigest event sequence conforms to Get followed by an allowed digest-computation branch.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-005. No receiver-specific Get, Update, or Digest calls are available in the supplied target source.

### `The reported external class is mapped to one declared dependency artifact and its resolved version.` — unknown (the evidence does not decide)

Evidence IDs: DEP-001, SUP-001, SUP-002, SUP-003. The dependency context identifies several possible transitive carriers but marks artifact ownership ambiguous; no resolved dependency graph or lockfile establishes the owning artifact and resolved version.

### `The reviewed scope establishes that any digest result from the reported method remains internal to the process and is not persisted, transmitted, compared with an external value, or used as an identity or security value.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The target method body and its digest-result consumer inventory were not supplied.

### `The configured Android minimum SDK is within Android's documented SHA-256 MessageDigest support range.` — confirmed (the requirement holds)

Evidence IDs: SUP-002, WEB-004. The application build configuration sets minSdk to 23, and Android documents SHA-256 MessageDigest support from API level 1.

### `The supplied current CrySL MessageDigest rule constrains its algorithm variable to SHA-256, SHA-384, or SHA-512.` — confirmed (the requirement holds)

Evidence IDs: WEB-005. The supplied primary rule source is scoped to java.security.MessageDigest and documents that exact algorithm constraint.

### `The exact CrySL rule revision and scanner semantics used for the reported finding are established.` — unknown (the evidence does not decide)

Evidence IDs: WEB-005. The supplied CrySL source explicitly does not establish the detector-bundled rule revision, including its treatment of the unhyphenated aliases shown in the detector report.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Classify this as a third-party finding rather than change an application dependency declaration. Before any dependency change, resolve the analyzed build's exact owning artifact, selected version, and dependency path, then require an authoritative advisory, project changelog, or upstream fix commit that identifies the version as defective and a later version as fixed. If the owning library is transitive, only an upstream-parent upgrade supported by that authority may be considered; do not force or constrain the library version independently.

- The supplied target-method evidence contains no source-file path, imports, or method content for getPackageCertificateHashBytes.
- The dependency context classifies com.google.android.gms.common.util.AndroidUtilsLight as an external dependency class, while artifact ownership is ambiguous.
- The repository app configuration has versionCode 23, whereas the dependency context reports analyzed APK version code 22.
- The supplied evidence does not establish which exact dependency artifact and resolved version supply the reported external class.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-005, CLM-007

**Strategy:** Classify this as a third-party finding rather than change an application dependency declaration. Before any dependency change, resolve the analyzed build's exact owning artifact, selected version, and dependency path, then require an authoritative advisory, project changelog, or upstream fix commit that identifies the version as defective and a later version as fixed. If the owning library is transitive, only an upstream-parent upgrade supported by that authority may be considered; do not force or constrain the library version independently.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; callers obtain an instance through `getInstance`, update it or supply final input through `digest(byte[])`, and complete a digest with `digest(...)`.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — SHA-1, SHA-256, SHA-384, and SHA-512 have defined 160-, 256-, 384-, and 512-bit digest sizes respectively; algorithm names are case-insensitive.
- [official](https://csrc.nist.gov/projects/hash-functions/nist-policy-on-hash-functions) — NIST directs transition away from SHA-1 where collision resistance is required and encourages SHA-256 at a minimum for interoperability, while identifying limited legacy or non-collision-resistance uses in its policy.
- [official](https://developer.android.com/reference/java/security/MessageDigest) — Android documents SHA-256, SHA-384, and SHA-512 `MessageDigest` support from API level 1.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule declares `SPEC java.security.MessageDigest`, models the quoted `getInstance`, `update`, and `digest` events, and constrains `algorithm` to `SHA-256`, `SHA-384`, or `SHA-512`.
- [official](https://csrc.nist.gov/news/2022/nist-transitioning-away-from-sha-1-for-all-apps) — NIST notes that SHA-1 may still be needed to handle information protected before its planned termination date, while not prescribing a specific migration design.
