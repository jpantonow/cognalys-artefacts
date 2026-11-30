<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `zza`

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

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA1

## Confirmed cause

The rendered finding identifies SHA-1 as the MessageDigest factory algorithm. SHA-1 is not among the verified rule's permitted SHA-256, SHA-384, and SHA-512 values (CLM-001, CLM-002).

## Confirmed facts

- The supplied primary CrySL rule governs java.security.MessageDigest and models MessageDigest getInstance, update, and digest event forms.
- The supplied primary CrySL rule requires the factory algorithm to be one of SHA-256, SHA-384, or SHA-512 and specifies the order Get followed by either digest-with-input or one or more updates followed by digest.
- The target method source content for zza was not supplied.
- The repository build configuration declares a google flavor and declares Firebase Analytics and Firebase Crashlytics as dependencies for that flavor.
- The supplied dependency evidence does not resolve an owning artifact or declared version for com.google.android.gms.common.util.AndroidUtilsLight.
- The supplied dependency evidence reports repository version code 23 and analyzed APK version code 22.
- SHA-1, SHA-256, SHA-384, and SHA-512 are documented MessageDigest standard names, with output lengths of 160, 256, 384, and 512 bits respectively.
- Android documentation lists SHA-256, SHA-384, and SHA-512 as supported MessageDigest algorithms from API level 1.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which artifact and resolved version contain com.google.android.gms.common.util.AndroidUtilsLight in the analyzed APK?
- Does AndroidUtilsLight.zza invoke java.security.MessageDigest.getInstance, and if so, which overload and algorithm expression does it use?
- Does the reported target have a receiver-specific MessageDigest sequence that satisfies the modeled Get and digest-computation order?
- Does the analyzed APK correspond to the supplied repository revision, given the reported version-code difference?
- Which exact CrySL rule revision and algorithm-name normalization behavior did the reporting detector use?
- Does any digest output from the reported target participate in persisted data, network/protocol data, external interoperability, or a fixed-width representation?

## Predicate assessment

### `The reported invocation resolves to a java.security.MessageDigest.getInstance(String) or getInstance(String, provider) call.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SUP-004, WEB-006. The supplied target-method evidence has no source content, and no dependency bytecode was supplied. The reported diagnostic is informational only and cannot establish call binding.

### `The algorithm argument at the reported MessageDigest factory call belongs to the governed allow-list.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-006. The primary CrySL rule requires one of SHA-256, SHA-384, or SHA-512, but the reviewed source contains no factory invocation or algorithm expression from which the actual argument can be established.

### `The receiver-specific MessageDigest event sequence conforms to Get followed by a permitted digest-computation branch.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-006. No target method body or bytecode is supplied. Therefore neither a Get event nor a subsequent digest branch can be established for a single resolved receiver.

### `The reported external class is mapped to one declared artifact and resolved version in the analyzed build.` — unknown (the evidence does not decide)

Evidence IDs: DEP-001, SUP-001, SUP-002, SUP-003, SUP-004. The dependency context identifies only ambiguous Firebase candidates and cached, explicitly unconfirmed transitive metadata. The resolved dependency graph is unavailable, and no artifact ownership record identifies an artifact or version.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Classify this as an unresolved dependency finding rather than propose an application-source change. Obtain APK/build provenance and an offline resolved dependency graph that maps AndroidUtilsLight to an owning coordinate and resolved version, then obtain an authoritative advisory, release note, or fix commit establishing an affected version and later fixed version. Only then: edit the declared version for a direct dependency, or propose upgrading the resolved parent for a transitive dependency; do not force a transitive version constraint.

- The target method source content for zza was not supplied.
- The supplied dependency evidence does not resolve an owning artifact or declared version for com.google.android.gms.common.util.AndroidUtilsLight.
- The supplied dependency evidence reports repository version code 23 and analyzed APK version code 22.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-003, CLM-005, CLM-006

**Strategy:** Classify this as an unresolved dependency finding rather than propose an application-source change. Obtain APK/build provenance and an offline resolved dependency graph that maps AndroidUtilsLight to an owning coordinate and resolved version, then obtain an authoritative advisory, release note, or fix commit establishing an affected version and later fixed version. Only then: edit the declared version for a direct dependency, or propose upgrading the resolved parent for a transitive dependency; do not force a transitive version constraint.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest computes message digests; callers obtain an implementation with `getInstance`, feed data with `update` or `digest(byte[])`, and finalize with `digest`. Unsupported requested algorithms result in `NoSuchAlgorithmException`.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — SHA-1, SHA-256, SHA-384, and SHA-512 are MessageDigest standard names; standard names are case-insensitive; their documented output lengths are 160, 256, 384, and 512 bits respectively.
- [official](https://developer.android.com/reference/java/security/MessageDigest) — The Android reference lists SHA-1, SHA-256, SHA-384, and SHA-512 as supported from API level 1.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — NIST directs transition away from SHA-1 toward SHA-2 or SHA-3, encourages SHA-256 at minimum where interoperability is needed, and identifies December 31, 2030 as the target completion date for its SHA-1 transition in cryptographic-protection applications.
- [official](https://csrc.nist.gov/News/2022/nist-transitioning-away-from-sha-1-for-all-apps) — NIST’s transition notice states that SHA-1 may still be needed to handle information protected before the transition deadline, while calling for transition away from SHA-1.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule declares `SPEC java.security.MessageDigest`, models `getInstance`, `update`, and `digest` event forms, requires `algorithm in {"SHA-256", "SHA-384", "SHA-512"};`, and specifies `Get, (DWOU | (Update+, Digest))+`.
