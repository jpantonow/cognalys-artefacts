<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `zzO`

**Project:** `com.tananaev.passportreader_22.apk`  
**Class:** `com.google.android.gms.measurement.internal.zzpp`  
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

No source-level cause is established for the reported constraint violation: the packet does not establish that zzO invokes java.security.MessageDigest.getInstance, that its argument is MD5, or that the reported class/version is present in this checkout. The alleged cause concerns the rule's algorithm-membership constraint.

## Confirmed facts

- No usable target source for com.google.android.gms.measurement.internal.zzpp#zzO was supplied: the target-method evidence contains an empty source path, imports field, and content field.
- The repository directly declares Firebase Analytics and Firebase Crashlytics only for the google product flavor through googleImplementation.
- The dependency evidence does not establish an exact declared artifact or resolved version that owns com.google.android.gms.measurement.internal.zzpp.
- The repository app configuration declares versionCode 23, while the dependency-context evidence identifies the analyzed APK version code as 22; repository-to-APK correspondence is therefore not established.
- The cited current CrySL source constrains the algorithm parameter of java.security.MessageDigest.getInstance to SHA-256, SHA-384, or SHA-512 and requires Get before a permitted digest branch.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which exact artifact and resolved version contributes com.google.android.gms.measurement.internal.zzpp to the analyzed APK?
- Does zzO invoke a java.security.MessageDigest.getInstance overload, and if so, what is the algorithm argument expression and its possible runtime values?
- What receiver-specific Get, Update, and Digest events occur in zzO, and in what order?
- Is the reported digest output persisted, transmitted, externally compared, or otherwise subject to a cross-release or interoperability contract?
- Does the repository at app versionCode 23 correspond to the analyzed APK at version code 22?
- Which detector version and bundled CrySL artifact produced the finding's six-spelling algorithm allow-list?

## Predicate assessment

### `The reported zzO invocation resolves to a java.security.MessageDigest.getInstance overload governed by the cited MessageDigest CrySL rule.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-006. The cited CrySL rule is scoped to java.security.MessageDigest, but the supplied target-method evidence has no source path, imports, or method content. The reported diagnostic cannot establish call binding.

### `The algorithm argument at the governed MessageDigest factory call is a member of the cited rule's allowed set: SHA-256, SHA-384, or SHA-512.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-006. The current cited CrySL rule defines this three-name predicate, but no target source or resolved factory-call argument was supplied. The detector report is informational only and is not used as evidence.

### `A receiver-specific MessageDigest event sequence begins with Get and follows a permitted digest-computation branch.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-006. No source-level Get, Update, DigestWithInput, or DigestAfterUpdate event has been established for zzO. Receiver binding and call ordering cannot be determined from the empty target-method evidence.

### `The digest output associated with zzO is only recomputed and consumed internally in the same process and has no persisted, transmitted, protocol, identity, or security sink.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The target method body and digest-output consumer inventory were not supplied. The examined repository does not contain the target source, so output uses cannot be classified.

### `The reported external class maps to one declared dependency artifact at a resolved version.` — unknown (the evidence does not decide)

Evidence IDs: DEP-001, SUP-002. The dependency evidence identifies ambiguous Firebase declaration candidates and unavailable dependency-graph resolution. Cached metadata provides possible transitive paths but explicitly does not confirm the artifact that supplied the reported class in the analyzed build.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not select or force an upgrade from the ambiguous Firebase declarations. Reassess only after the analyzed artifact is mapped to the exact supplying artifact and resolved version, its authoritative affected/fixed-version information is available, and the reported method can be bound to the governed MessageDigest API. If a source-level change is later considered, it must satisfy the conditional case-policy consumer classification before changing the digest algorithm.

- No usable target source for com.google.android.gms.measurement.internal.zzpp#zzO was supplied: the target-method evidence contains an empty source path, imports field, and content field.
- The dependency evidence does not establish an exact declared artifact or resolved version that owns com.google.android.gms.measurement.internal.zzpp.
- The repository app configuration declares versionCode 23, while the dependency-context evidence identifies the analyzed APK version code as 22; repository-to-APK correspondence is therefore not established.
- The cited current CrySL source constrains the algorithm parameter of java.security.MessageDigest.getInstance to SHA-256, SHA-384, or SHA-512 and requires Get before a permitted digest branch.
- Whether zzO contains a governed MessageDigest factory call, uses MD5 at that call, reaches the call at runtime, or produces a digest with any particular functional purpose is not established.
- The exact detector-bundled CrySL revision is not established; the cited current CrySL source has only hyphenated SHA-2 names, whereas the informational detector report displays additional unhyphenated spellings.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-003, CLM-004, CLM-005, CLM-006, CLM-007

**Strategy:** Do not select or force an upgrade from the ambiguous Firebase declarations. Reassess only after the analyzed artifact is mapped to the exact supplying artifact and resolved version, its authoritative affected/fixed-version information is available, and the reported method can be bound to the governed MessageDigest API. If a source-level change is later considered, it must satisfy the conditional case-policy consumer classification before changing the digest algorithm.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — Official Java SE 25 MessageDigest API reference.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Official Java SE 25 Java Security Standard Algorithm Names specification.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Official Java SE 8 MessageDigest API reference.
- [official](https://developer.android.com/reference/java/security/MessageDigest) — Official Android MessageDigest API reference.
- [official](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-131Ar2.pdf) — NIST SP 800-131A Rev. 2.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — CROSSINGTUD Crypto-API-Rules MessageDigest CrySL rule.
