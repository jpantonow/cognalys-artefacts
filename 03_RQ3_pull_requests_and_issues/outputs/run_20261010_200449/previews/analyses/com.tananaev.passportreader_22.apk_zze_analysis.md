<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `zze`

**Project:** `com.tananaev.passportreader_22.apk`  
**Class:** `com.google.android.gms.internal.ads.zzazv`  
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

The rendered finding identifies MD5 as the algorithm associated with a modeled java.security.MessageDigest acquisition. MD5 is outside the verified MessageDigestSpec allow-list of SHA-256, SHA-384, and SHA-512; this confirms the reported algorithm-membership constraint violation, although the target source is unavailable for independent source corroboration.

## Confirmed facts

- The supplied target-method record contains an empty source body and imports, so it establishes no call binding, algorithm expression, MessageDigest event, or return-value handling for zze.
- The current primary CrySL rule is scoped to java.security.MessageDigest and defines a Get event, Update events, digest events, an algorithm allow-list, and an order condition.
- The supplied app module declares googleImplementation(libs.play.services.ads), alongside Firebase Analytics and Crashlytics aliases, in its Google product flavor.
- The supplied dependency analysis does not resolve an artifact or declared version owning com.google.android.gms.internal.ads.zzazv; its candidate matches are Firebase declarations and its dependency graph is unavailable.
- The supplied provenance information identifies a version-code mismatch: the analyzed APK is recorded as version code 22 and the repository app build file as version code 23.
- Android documentation supplied in the evidence states that SHA-256, SHA-384, and SHA-512 are supported from API level 1; the supplied app build file sets minSdk to 23.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which exact artifact and resolved version contain com.google.android.gms.internal.ads.zzazv?
- Does zze invoke java.security.MessageDigest.getInstance, and if so, what receiver binding and algorithm expression does it use?
- Does the target's MessageDigest event sequence satisfy the applicable CrySL order and argument constraints?
- Does the analyzed APK correspond to the supplied repository revision despite the version-code mismatch?
- What data is hashed, how is the derived value consumed, and whether any persistence, network, protocol, identity, security, external, or cross-release contract depends on it?
- Which official dependency release or migration guidance applies after the owning artifact is resolved?

## Predicate assessment

### `The reported target invocation resolves to a java.security.MessageDigest.getInstance overload governed by MessageDigestSpec.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-001. The supplied target-method evidence contains no source body or imports, so it does not establish the receiver type or factory call binding. The verified CrySL rule governs java.security.MessageDigest only.

### `The algorithm argument at the reported target factory invocation is a member of the applicable MessageDigestSpec allow-list.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-001. The current primary CrySL rule permits SHA-256, SHA-384, and SHA-512, but no target invocation or algorithm expression is supplied. The detector diagnostic is informational only and is not used as decision evidence.

### `The target method's receiver-specific MessageDigest event sequence conforms to the applicable Get followed by permitted digest-computation branches.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-001. No Get, Update, DigestWithInput, or DigestAfterUpdate event was observed because the target method body is unavailable. The rule's event order therefore cannot be assessed for the reported method.

### `An exact declared artifact and resolved version owning com.google.android.gms.internal.ads.zzazv are established.` — unknown (the evidence does not decide)

Evidence IDs: DEP-001, SUP-002, SUP-004. The dependency analysis records artifact ownership as unresolved, provides only ambiguous candidate declarations, and has no resolved dependency tree. The supplied app build file declares a Google-flavor play-services-ads alias, but the supplied evidence does not resolve that alias or connect it to the reported class.

### `The app module declares a Google-flavor dependency through the libs.play.services.ads alias.` — confirmed (the requirement holds)

Evidence IDs: SUP-002. The app build file contains googleImplementation(libs.play.services.ads). This establishes the alias declaration in that flavor, not the alias's coordinate, resolved version, or ownership of the reported class.

### `The current repository source is proven to correspond to the analyzed APK artifact.` — unknown (the evidence does not decide)

Evidence IDs: DEP-001, SUP-002. The dependency analysis reports APK version code 22 while the supplied repository build file records versionCode 23. This mismatch prevents establishing provenance correspondence from the supplied materials.

### `Any digest value produced by the reported target is confined to the authorized internal recomputed in-process use classification.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, DEP-001. No target body, return-value handling, or derived-value consumer inventory is supplied. The evidence therefore cannot determine persistence, transmission, cross-release comparison, external consumption, or the digest's purpose.

### `A selected algorithm is supported by the actual packaged runtime and configured provider for the reported target.` — unknown (the evidence does not decide)

Evidence IDs: SUP-002, WEB-005. The app declares minSdk 23, and Android documentation states that SHA-256, SHA-384, and SHA-512 are supported from API level 1. However, the actual packaged artifact, target invocation, and configured provider behavior are not established.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not change the Google Play-services alias or constrain a transitive version. First resolve the APK-version-22 dependency graph and provenance, identify the artifact and version that ship com.google.android.gms.internal.ads.zzazv, and require an authoritative release note, advisory, or fix commit identifying a compatible fixed release. If it is transitive, any supported change must upgrade its resolved parent rather than force the library version directly.

- The supplied target-method record contains an empty source body and imports, so it establishes no call binding, algorithm expression, MessageDigest event, or return-value handling for zze.
- The current primary CrySL rule is scoped to java.security.MessageDigest and defines a Get event, Update events, digest events, an algorithm allow-list, and an order condition.
- The supplied app module declares googleImplementation(libs.play.services.ads), alongside Firebase Analytics and Crashlytics aliases, in its Google product flavor.
- The supplied dependency analysis does not resolve an artifact or declared version owning com.google.android.gms.internal.ads.zzazv; its candidate matches are Firebase declarations and its dependency graph is unavailable.
- The supplied provenance information identifies a version-code mismatch: the analyzed APK is recorded as version code 22 and the repository app build file as version code 23.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005

**Strategy:** Do not change the Google Play-services alias or constrain a transitive version. First resolve the APK-version-22 dependency graph and provenance, identify the artifact and version that ship com.google.android.gms.internal.ads.zzazv, and require an authoritative release note, advisory, or fix commit identifying a compatible fixed release. If it is transitive, any supported change must upgrade its resolved parent rather than force the library version directly.

## External sources

- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is scoped to `java.security.MessageDigest`; it declares the `getInstance`, `update`, and `digest` event patterns; it constrains the algorithm and certain offset/length variables; and it defines the required event order.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` provides the documented digest lifecycle; `digest(byte[])` is final update plus completion; and unsupported algorithm requests may throw `NoSuchAlgorithmException`.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5 is listed as a 128-bit `MessageDigest` algorithm; SHA-256, SHA-384, and SHA-512 are listed as 256-, 384-, and 512-bit algorithms respectively.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Java SE 8 lists MD5, SHA-1, and SHA-256 among required `MessageDigest` support.
- [official](https://developer.android.com/reference/java/security/MessageDigest) — Android documents SHA-256, SHA-384, and SHA-512 as supported from API level 1.
- [official](https://csrc.nist.gov/projects/hash-functions/nist-policy-on-hash-functions) — NIST states that SHA-2 functions may be used for secure-hash applications and encourages SHA-256 at minimum when interoperability is required.
