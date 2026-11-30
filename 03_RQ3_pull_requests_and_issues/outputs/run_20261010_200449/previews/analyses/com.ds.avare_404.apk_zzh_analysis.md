<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `zzh`

**Project:** `com.ds.avare_404.apk`  
**Class:** `com.google.android.gms.measurement.internal.zzgi`  
**Specification:** `MessageDigestSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `UNCONFIRMED_FINDING`

## Interpretation

No root cause was confirmed. This may be a false positive, but it can also mean that required runtime or source evidence is missing.

## Evidence status

- **Cause:** `unknown`
- **Detector violation:** `unknown`
- **Runtime security impact:** `unknown`
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

No source-level constraint cause is confirmed: the supplied record contains no zzh implementation, resolved java.security.MessageDigest.getInstance call, or algorithm expression to connect to the reported MD5 value.

## Confirmed facts

- The supplied target-method record for zzh contains an empty source file path and empty method content.
- The repository build declares the Google Services Gradle plugin com.google.gms:google-services at version 4.3.14.
- The application build declares the Firebase BOM at version 34.13.0 and declares firebase-analytics, firebase-crashlytics, and firebase-auth without individual version expressions.
- The supplied dependency context identifies Google Services and Firebase declarations as candidates based on package-token overlap, but does not establish an exact artifact owner or resolved version for com.google.android.gms.measurement.internal.zzgi.
- The cited current CrySL source scopes its MessageDigest rule to java.security.MessageDigest and constrains a matched factory algorithm to SHA-256, SHA-384, or SHA-512.
- The supplied sources do not establish whether the reported external method computes a digest, the algorithm expression it uses, or any consumer of a resulting digest value.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which resolved dependency artifact and version supply com.google.android.gms.measurement.internal.zzgi.
- Whether zzh invokes java.security.MessageDigest.getInstance and, if so, which algorithm expression reaches that factory call.
- Whether any receiver-specific MessageDigest event sequence in zzh conforms to the CrySL protocol.
- Whether a digest value from zzh is persisted, transmitted, consumed by another program, or compared across releases.
- Which exact CrySL rule revision and scanner configuration produced the contextual detector report.

## Predicate assessment

### `The cited current CrySL rule requires the algorithm argument of a matched java.security.MessageDigest.getInstance factory event to be one of SHA-256, SHA-384, or SHA-512.` — confirmed (the requirement holds)

Evidence IDs: WEB-005. The supplied primary rule source defines the governed type as java.security.MessageDigest and its algorithm condition as membership in the three hyphenated SHA-2 names. This establishes the current rule's requirement, not that the reported external method reaches such a factory event.

### `The reported zzh method invokes a factory resolved to java.security.MessageDigest.getInstance.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The supplied target-method evidence contains no source content, and no dependency bytecode or resolved call trace is supplied. Therefore the receiver and factory target cannot be established.

### `The algorithm argument at the reported target factory invocation satisfies the applicable MessageDigest algorithm allow-list.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. No target implementation, resolved factory invocation, or algorithm expression is supplied. The detector diagnostic is contextual only and cannot establish the source-level argument or its resolved call target.

### `The MessageDigest event sequence in the reported target method conforms to the rule's required Get followed by a permitted digest-computation branch.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. No method body or receiver-specific call trace is supplied, so Get, update, and digest events and their order cannot be determined.

### `A declared artifact and resolved version are identified as supplying com.google.android.gms.measurement.internal.zzgi.` — unknown (the evidence does not decide)

Evidence IDs: DEP-001, SUP-001, SUP-002, SUP-003. The build files declare several Google and Firebase dependencies, but the supplied evidence contains no resolved dependency graph or artifact metadata tying the reported class to one artifact and version. The static dependency context identifies only candidates, not a resolved owner.

### `The digest value produced by the reported method has no persisted, transmitted, external, or cross-release consumer.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SUP-001, SUP-002, SUP-003. The target method implementation and digest-consumer inventory are absent. The supplied build configuration does not determine how a value computed inside the external dependency is consumed.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Classify this as unresolved rather than changing any Google Services or Firebase declaration. The candidate declarations are only lexical/package-overlap candidates and do not establish that they supply com.google.android.gms.measurement.internal.zzgi; no carrier upgrade or transitive-version constraint is supportable. A future dependency adjudication requires the supplying artifact and offline-resolved version, target source or dependency bytecode establishing the governed MessageDigest call and its algorithm, and authoritative upstream release/advisory evidence that identifies a fixed version.

- The supplied target-method record for zzh contains an empty source file path and empty method content.
- The supplied dependency context identifies Google Services and Firebase declarations as candidates based on package-token overlap, but does not establish an exact artifact owner or resolved version for com.google.android.gms.measurement.internal.zzgi.
- The cited current CrySL source scopes its MessageDigest rule to java.security.MessageDigest and constrains a matched factory algorithm to SHA-256, SHA-384, or SHA-512.
- The supplied sources do not establish whether the reported external method computes a digest, the algorithm expression it uses, or any consumer of a resulting digest value.

## Forward compatibility

**Status:** `unknown`

Claim IDs: C-001, C-004, C-005, C-006

**Strategy:** Classify this as unresolved rather than changing any Google Services or Firebase declaration. The candidate declarations are only lexical/package-overlap candidates and do not establish that they supply com.google.android.gms.measurement.internal.zzgi; no carrier upgrade or transitive-version constraint is supportable. A future dependency adjudication requires the supplying artifact and offline-resolved version, target source or dependency bytecode establishing the governed MessageDigest call and its algorithm, and authoritative upstream release/advisory evidence that identifies a fixed version.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` governs message-digest computation; instances are acquired by `getInstance`, receive input by `update` or `digest(byte[])`, and complete through `digest`.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5 and SHA-family algorithms are standard names; MD5 and SHA-2 algorithms have different documented digest lengths; SHA-256 and SHA-384 are required Java SE algorithms while SHA-512 is not listed as mandatory in this specification.
- [official](https://developer.android.com/reference/java/security/MessageDigest) — Android documents MD5, SHA-256, SHA-384, and SHA-512 under `MessageDigest` from API level 1.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — NIST states that SHA-2 algorithms may be used for applications employing secure hash algorithms and encourages SHA-256 at minimum for interoperability.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is scoped to `java.security.MessageDigest`, matches one- and two-argument `getInstance` factory calls as declared by `g1` and `g2`, and evaluates `algorithm in {"SHA-256", "SHA-384", "SHA-512"};`.
