<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `zzG`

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

No source-level cause for the reported constraint violation is established. The supplied evidence does not show a call resolved to java.security.MessageDigest.getInstance or an MD5 algorithm argument in zzG; it only establishes the rule's allow-list requirement and the absence of target source evidence.

## Confirmed facts

- The checked CrySL source declares a rule for java.security.MessageDigest, models getInstance, update, and digest events, requires Get before a permitted digest branch, and constrains the algorithm to SHA-256, SHA-384, or SHA-512.
- The supplied target-method evidence contains no source path, source body, or imports for zzG.
- The application build declares googleImplementation dependencies using version-catalog aliases including libs.play.services.ads, libs.firebase.analytics, and libs.firebase.crashlytics.
- The analyzed APK and repository have different recorded application version codes: 22 and 23, respectively.
- A change from MD5 to SHA-256, SHA-384, or SHA-512 changes digest output characteristics, including documented output size.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which call in zzG, if any, is resolved to java.security.MessageDigest.getInstance, and what algorithm argument reaches that call?
- Does the target receiver execute the CrySL-required Get-to-digest event sequence?
- Which resolved artifact and version contain com.google.android.gms.ads.internal.util.client.zzf?
- Does the analyzed APK correspond to repository version code 23 despite the recorded APK version code 22?
- What data is digested by zzG, and is its result persisted, transmitted, externally compared, or used in a security-sensitive role?
- Which MessageDigest providers and algorithm support exist in the application's actual deployment runtime?

## Predicate assessment

### `The reported zzG invocation resolves to a java.security.MessageDigest.getInstance overload governed by the checked CrySL rule.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-005. The supplied target-method evidence has an empty path and empty source content, so it establishes neither the invocation nor its receiver type. The checked rule is scoped specifically to java.security.MessageDigest.

### `The algorithm argument at the reported governed MessageDigest factory invocation is one of SHA-256, SHA-384, or SHA-512.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-005. No target invocation or algorithm expression is supplied. The detector diagnostic is contextual only and cannot establish the argument value for this assessment.

### `The receiver-specific MessageDigest event sequence at the reported target conforms to Get followed by a permitted digest-computation branch.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-005. The target method body is unavailable, so no acquisition, update, or digest calls and no receiver-specific ordering are established. The checked rule requires Get followed by either digest(input) or one or more Update events and Digest.

### `The reported external class is mapped to one declared artifact and resolved dependency version in this repository.` — unknown (the evidence does not decide)

Evidence IDs: DEP-001, SUP-002. Dependency attribution is explicitly ambiguous, no dependency graph was available, and cached metadata identifies only unconfirmed transitive candidates. The application build declares a play-services-ads version-catalog alias, but the supplied evidence does not provide that alias's coordinate or resolved version.

### `The repository application version code matches the analyzed APK version code.` — violated (the requirement does not hold)

Evidence IDs: DEP-001. The dependency context records APK version code 22 and repository app version code 23.

### `The reported digest result is used only as an internal, same-process recomputed discriminator and has no persisted, transmitted, protocol, identity, or security consumer.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The target source and digest-consumer inventory are unavailable. The supplied case authorization remains conditional on this classification and does not establish it.

### `A CrySL-allowed MessageDigest algorithm is available from the actual deployment runtime and configured provider.` — unknown (the evidence does not decide)

Evidence IDs: WEB-004. No Android/Java runtime or configured-provider evidence is supplied. Oracle-provider documentation is not evidence of capability in the application's actual runtime.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The repository application version code matches the analyzed APK version code.**
  The dependency context records APK version code 22 and repository app version code 23.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not propose an MD5-to-SHA dependency upgrade or a forced transitive-version constraint. First resolve the artifact/version that owns com.google.android.gms.ads.internal.util.client.zzf, establish that the analyzed APK is aligned with the checkout, and obtain an authoritative artifact-specific advisory, changelog, or fix commit showing an affected version and a later fixed version. If a supported direct dependency fix is later established, edit its declared version; if it is transitive, propose upgrading the identified parent rather than constraining the transitive artifact independently.

- The checked CrySL source declares a rule for java.security.MessageDigest, models getInstance, update, and digest events, requires Get before a permitted digest branch, and constrains the algorithm to SHA-256, SHA-384, or SHA-512.
- The supplied target-method evidence contains no source path, source body, or imports for zzG.
- The application build declares googleImplementation dependencies using version-catalog aliases including libs.play.services.ads, libs.firebase.analytics, and libs.firebase.crashlytics.
- The exact artifact and resolved version that supply com.google.android.gms.ads.internal.util.client.zzf are not established by the supplied dependency evidence.
- The analyzed APK and repository have different recorded application version codes: 22 and 23, respectively.
- The purpose and downstream consumers of any digest calculated by zzG are not established by the supplied evidence.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005, CLM-007

**Strategy:** Do not propose an MD5-to-SHA dependency upgrade or a forced transitive-version constraint. First resolve the artifact/version that owns com.google.android.gms.ads.internal.util.client.zzf, establish that the analyzed APK is aligned with the checkout, and obtain an authoritative artifact-specific advisory, changelog, or fix commit showing an affected version and a later fixed version. If a supported direct dependency fix is later established, edit its declared version; if it is transitive, propose upgrading the identified parent rather than constraining the transitive artifact independently.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; `digest(byte[])` performs a final update and completion; `getInstance` is provider-based; Java SE 26 requires SHA-1, SHA-256, and SHA-384.
- [official](https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/security/MessageDigest.html) — Java SE 11 requires implementations to support MD5, SHA-1, and SHA-256 MessageDigest algorithms.
- [official](https://docs.oracle.com/en/java/javase/20/docs/specs/security/standard-names.html) — MD5 is a 128-bit RFC 1321 message digest; SHA-256, SHA-384, and SHA-512 have 256-, 384-, and 512-bit outputs respectively; standard names are case-insensitive.
- [official](https://docs.oracle.com/en/java/javase/20/security/oracle-providers.html) — The documented Oracle provider offers SHA-256, SHA-384, and SHA-512 MessageDigest algorithms.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule declares `SPEC java.security.MessageDigest`, models the quoted `getInstance`, `update`, and `digest` event forms, requires `Get, (DWOU | (Update+, Digest))+`, and constrains `algorithm` to `SHA-256`, `SHA-384`, or `SHA-512`.
- [primary](https://datatracker.ietf.org/doc/rfc6151/) — MD5 is not prudent where collision resistance is required and is no longer acceptable for applications requiring collision resistance, while checksum/error-detection contexts are discussed separately.
- [official](https://csrc.nist.gov/projects/hash-functions/nist-policy-on-hash-functions) — SHA-2 algorithms may be used for applications employing secure hash algorithms, and SHA-256 is encouraged at a minimum where interoperability is required.
- [official](https://csrc.nist.gov/pubs/sp/800/131/a/r2/final) — NIST SP 800-131A Rev. 2 is general cryptographic transition guidance.
