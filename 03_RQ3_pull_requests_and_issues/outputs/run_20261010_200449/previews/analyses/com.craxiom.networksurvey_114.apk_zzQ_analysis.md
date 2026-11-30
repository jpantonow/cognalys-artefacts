<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `zzQ`

**Project:** `com.craxiom.networksurvey_114.apk`  
**Class:** `com.google.android.gms.measurement.internal.zzpp`  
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

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

The rendered detector message identifies MD5 as the algorithm associated with a modeled java.security.MessageDigest acquisition; MD5 violates the MessageDigestSpec algorithm constraint. The repository packet does not contain zzQ source or bytecode to independently establish the invocation or its consumers.

## Confirmed facts

- The primary CrySL source declares a specification for java.security.MessageDigest and models getInstance, update, and digest operations.
- The primary CrySL source constrains the algorithm parameter to SHA-256, SHA-384, or SHA-512 and defines additional bounds predicates for modeled offset-and-length overloads.
- The target-method evidence for com.google.android.gms.measurement.internal.zzpp.zzQ supplies empty content and imports, so it establishes no method implementation details.
- Repository static-analysis evidence identifies com.google.android.gms.measurement.internal.zzpp as an external dependency class and identifies com.google.gms:google-services:4.4.4 only as a likely dependency candidate based on lexical matching.
- The module build declares the Firebase BOM at version 34.13.0 and declares firebase-analytics and firebase-crashlytics only for the regular variant; this evidence does not identify the artifact containing zzpp.
- Official MessageDigest documentation describes provider lookup and API behavior but does not establish provider availability for the application's deployed runtime.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which exact dependency artifact and resolved version contains com.google.android.gms.measurement.internal.zzpp?
- Does zzQ invoke java.security.MessageDigest.getInstance, and if so, which overload and algorithm argument does it use?
- Does zzQ satisfy the required receiver-specific MessageDigest call sequence and any applicable range predicates?
- What data is hashed and how is the resulting digest consumed?
- Does any persisted value, wire format, protocol, external producer, or earlier release depend on the digest output?
- Which Android or Java runtime and security providers are deployed, and which governed algorithms do they support?
- Which exact CrySL rule revision or rule processing produced the reported allow-list, given that the supplied primary rule contains only hyphenated SHA-2 names?

## Predicate assessment

### `The reported acquisition call resolves to java.security.MessageDigest.getInstance.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-003. The supplied target-method evidence contains no source body or imports for zzQ, so its receiver type and invoked overload cannot be established. The primary rule governs java.security.MessageDigest specifically.

### `The algorithm argument at the reported MessageDigest acquisition is one of SHA-256, SHA-384, or SHA-512.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-003. No algorithm expression or value-flow evidence from zzQ is supplied. The primary rule defines this allow-list, but the target invocation and its argument are unavailable.

### `The receiver-specific MessageDigest event sequence satisfies Get followed by a permitted digest-computation branch.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-003. No source events are available for zzQ. The primary rule defines the required Get, update, and digest event forms and order, but no receiver-specific trace is supplied.

### `Any modeled offset-and-length update or digest invocation satisfies the rule's buffer-bound, non-negative-offset, and positive-length conditions.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-003. The target method body is unavailable, so no overload choice, buffers, offsets, or lengths can be evaluated.

### `The artifact containing com.google.android.gms.measurement.internal.zzpp is mapped to an exact declared dependency and resolved version in this project.` — unknown (the evidence does not decide)

Evidence IDs: DEP-001, SUP-001, SUP-002, SUP-003. Repository analysis records candidate dependencies based on package-token overlap, but it does not establish the exact carrier artifact or a resolved dependency version for the reported class. The supplied build files declare Firebase and Google-services-related entries but do not provide a resolved dependency tree or artifact contents for zzpp.

### `The reported digest value is used only as an internally recomputed in-process value and has no persistence, network, protocol, identity, security, export, or external-comparison consumer.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SUP-002. No zzQ body or derived-value consumer inventory is available. The supplied build configuration does not establish the digest result's consumers or compatibility contract.

### `A governed replacement algorithm is supported by the deployed runtime and configured security providers.` — unknown (the evidence does not decide)

Evidence IDs: WEB-001, WEB-002. The supplied material does not identify the deployed Android or Java runtime or its provider configuration. The official API documentation describes provider lookup but does not establish support for a particular deployment.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not change or force a version based on the lexical candidate com.google.gms:google-services:4.4.4. First resolve the artifact and effective version that ships com.google.android.gms.measurement.internal.zzpp, then require an authoritative advisory, project changelog, or upstream fix commit that identifies an affected version and fixed successor. If the owning library is direct, change its declared version; if transitive, upgrade the identified parent dependency rather than constraining the transitive library independently.

- The primary CrySL source declares a specification for java.security.MessageDigest and models getInstance, update, and digest operations.
- The primary CrySL source constrains the algorithm parameter to SHA-256, SHA-384, or SHA-512 and defines additional bounds predicates for modeled offset-and-length overloads.
- The target-method evidence for com.google.android.gms.measurement.internal.zzpp.zzQ supplies empty content and imports, so it establishes no method implementation details.
- Repository static-analysis evidence identifies com.google.android.gms.measurement.internal.zzpp as an external dependency class and identifies com.google.gms:google-services:4.4.4 only as a likely dependency candidate based on lexical matching.
- The module build declares the Firebase BOM at version 34.13.0 and declares firebase-analytics and firebase-crashlytics only for the regular variant; this evidence does not identify the artifact containing zzpp.

## Forward compatibility

**Status:** `unknown`

Claim IDs: C-001, C-002, C-003, C-004, C-005

**Strategy:** Do not change or force a version based on the lexical candidate com.google.gms:google-services:4.4.4. First resolve the artifact and effective version that ships com.google.android.gms.measurement.internal.zzpp, then require an authoritative advisory, project changelog, or upstream fix commit that identifies an affected version and fixed successor. If the owning library is direct, change its declared version; if transitive, upgrade the identified parent dependency rather than constraining the transitive library independently.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — Documents the `MessageDigest` API behavior; it does not define a universal algorithm-selection or persisted-data migration policy.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Documents names including MD5 and SHA-2 and their associated digest sizes.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — Declares `SPEC java.security.MessageDigest`; models `getInstance`, `update`, and `digest`; and constrains `algorithm` to `SHA-256`, `SHA-384`, or `SHA-512` along with the displayed bounds conditions.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — Provides NIST secure-hash-function policy guidance, including encouragement to implement SHA-256 at a minimum where a secure hash function is required.
