<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `zzj`

**Project:** `com.tananaev.passportreader_22.apk`  
**Class:** `com.google.android.gms.ads.internal.util.client.zzf`  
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

No source-level cause is confirmed: the reported zzj implementation is unavailable, so the evidence does not establish a java.security.MessageDigest.getInstance call or an MD5 argument in that method. No authoritative artifact-specific source establishes that an owning dependency version is defective and a later version fixes it.

## Confirmed facts

- No target-method source content for zzj is supplied.
- The supplied primary CrySL source scopes MessageDigestSpec to java.security.MessageDigest and constrains its algorithm value to SHA-256, SHA-384, or SHA-512.
- The supplied evidence does not establish a receiver binding, algorithm expression, event sequence, or digest-result use for the reported zzj method.
- The supplied dependency analysis does not establish the exact artifact or resolved version that owns the reported external class.
- The application build configuration declares libs.play.services.ads only for the google product flavor.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether zzj contains a call resolved to java.security.MessageDigest.getInstance.
- Which algorithm expression, if any, is passed to the reported MessageDigest factory call.
- Whether a receiver-specific Get, Update, and Digest sequence exists and conforms to the referenced CrySL order.
- How any digest result produced by zzj is consumed, including whether it is persisted, transmitted, or compared with externally or previously produced data.
- Which resolved artifact and version own com.google.android.gms.ads.internal.util.client.zzf.
- Whether the repository source corresponds to the analyzed APK, given the version-code mismatch.

## Predicate assessment

### `The reported zzj method contains an acquisition call resolved to java.security.MessageDigest.getInstance.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-006. The supplied target-method evidence has empty content, so it does not establish any receiver type or factory invocation in zzj. The referenced rule governs java.security.MessageDigest only.

### `The algorithm argument of the reported governed MessageDigest acquisition is an allowed algorithm under the referenced CrySL rule.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-006. The referenced CrySL source permits SHA-256, SHA-384, and SHA-512 for its algorithm constraint, but the supplied target source contains no algorithm expression or value flow for zzj.

### `The reported MessageDigest receiver follows the referenced rule's required Get-then-digest computation order.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-006. No target method body or receiver-specific event trace is supplied, so neither factory acquisition nor update/digest events and their order can be established.

### `One declared and resolved dependency artifact and version own com.google.android.gms.ads.internal.util.client.zzf.` — unknown (the evidence does not decide)

Evidence IDs: DEP-001, SUP-002. The dependency context identifies the reported class as external but marks artifact ownership ambiguous and provides no resolved dependency graph. The app build file declares a play-services-ads version-catalog alias, but the supplied evidence does not map that alias to an exact coordinate or establish that it owns the reported class.

### `The Android platform supports SHA-256 at the application's declared minimum SDK level.` — confirmed (the requirement holds)

Evidence IDs: SUP-002, WEB-003. The app declares minSdk 23, and the supplied official Android API evidence states that SHA-256 is supported from Android API level 1.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not change the declared ads alias or constrain an unresolved transitive artifact. First obtain the artifact source or bytecode for com.google.android.gms.ads.internal.util.client.zzf#zzj, a resolved dependency graph that maps the class to its owning coordinate/version and dependency path, and artifact-alignment evidence for the analyzed APK. A dependency upgrade is supportable only if an authoritative advisory, changelog, or fix commit identifies that owning version as defective and a later version as fixed; if it is transitive, the supported change would be to its resolved parent rather than forcing the transitive version.

- No target-method source content for zzj is supplied.
- The supplied primary CrySL source scopes MessageDigestSpec to java.security.MessageDigest and constrains its algorithm value to SHA-256, SHA-384, or SHA-512.
- The supplied evidence does not establish a receiver binding, algorithm expression, event sequence, or digest-result use for the reported zzj method.
- The supplied dependency analysis does not establish the exact artifact or resolved version that owns the reported external class.
- The application build configuration declares libs.play.services.ads only for the google product flavor.

## Forward compatibility

**Status:** `unknown`

Claim IDs: C-001, C-002, C-003, C-004, C-005

**Strategy:** Do not change the declared ads alias or constrain an unresolved transitive artifact. First obtain the artifact source or bytecode for com.google.android.gms.ads.internal.util.client.zzf#zzj, a resolved dependency graph that maps the class to its owning coordinate/version and dependency path, and artifact-alignment evidence for the analyzed APK. A dependency upgrade is supportable only if an authoritative advisory, changelog, or fix commit identifies that owning version as defective and a later version as fixed; if it is transitive, the supported change would be to its resolved parent rather than forcing the transitive version.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — Defines `MessageDigest` API semantics and provider/factory behavior.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Documents standard algorithm names and SHA-2 digest sizes.
- [official](https://developer.android.com/reference/java/security/MessageDigest) — Lists SHA-256, SHA-384, and SHA-512 as supported from Android API level 1.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — States that SHA-2 family algorithms may be used for secure-hash applications.
- [official](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-131Ar2.pdf) — Describes SHA-2 family functions as acceptable for hash-function applications and distinguishes keyed MAC assurance from unkeyed hashes.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — Scopes the rule to `java.security.MessageDigest` and permits only the three hyphenated SHA-2 algorithm strings in its `algorithm` constraint.
