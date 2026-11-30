<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `zzh`

**Project:** `com.tananaev.passportreader_22.apk`  
**Class:** `com.google.android.gms.measurement.internal.zzgi`  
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

The rendered constraint finding associates MD5 with a modeled java.security.MessageDigest factory acquisition, and MD5 is outside the verified rule's SHA-256/SHA-384/SHA-512 allow-list. The code-level invocation and its owning artifact cannot be corroborated from the packet.

## Confirmed facts

- The supplied target-method evidence contains no source content for zzh.
- The cited CrySL specification governs java.security.MessageDigest and requires the algorithm predicate to use SHA-256, SHA-384, or SHA-512.
- The application build declares Firebase Analytics and Firebase Crashlytics only for the google flavor through googleImplementation.
- The repository versionCode is 23, whereas the dependency evidence identifies the analyzed APK version code as 22.
- MD5, SHA-256, SHA-384, and SHA-512 have different documented digest sizes, so an algorithm substitution can change derived bytes and length.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which exact artifact and resolved version provide com.google.android.gms.measurement.internal.zzgi in the analyzed APK?
- Does zzh invoke java.security.MessageDigest.getInstance, and if so, which overload and algorithm value does it use?
- Does the receiver-specific call sequence satisfy the CrySL ordering and any relevant range predicates?
- What data is hashed, and how is the derived output consumed?
- Does the digest output participate in persisted data, cache keys, wire formats, external comparisons, or cross-release contracts?
- Does the supplied repository revision correspond to the analyzed APK revision?
- Which official release note, advisory, or migration guide applies once the owning artifact and target version are known?

## Predicate assessment

### `The reported target invocation resolves to a java.security.MessageDigest.getInstance overload.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-003. The target method source content is empty, so the receiver type and invoked overload cannot be established.

### `The algorithm argument at the reported MessageDigest acquisition is one of SHA-256, SHA-384, or SHA-512.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-003. The governing CrySL rule requires one of these three hyphenated algorithm strings, but the supplied target source contains no invocation or argument expression. The informational detector report is not decision evidence.

### `The receiver-specific MessageDigest event sequence begins with Get and follows a permitted digest-computation branch.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-003. No target method body or source-level MessageDigest events were supplied. The rule requires Get followed by either digest(byte[]) or one or more updates followed by a modeled digest event.

### `The dependency artifact containing com.google.android.gms.measurement.internal.zzgi and its resolved version are identified.` — unknown (the evidence does not decide)

Evidence IDs: DEP-001, SUP-004. The dependency graph is unavailable, candidate declarations are ambiguous, and the supplied ownership record is unresolved. Cached metadata describes possible transitive paths but does not confirm the artifact that supplied the reported class.

### `Any compatibility contract for the target method's derived digest value is identified before an algorithm change.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The target method body and its consumer inventory were not supplied, so persistence, transmission, external comparison, and cross-release compatibility cannot be determined.

### `An official advisory, release note, or migration guide identifies a compatible target version or replacement for the resolved owning artifact.` — unknown (the evidence does not decide)

Evidence IDs: DEP-001, SUP-004. The owning artifact and its resolved version are not identified, and no artifact-specific official migration source is supplied.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Before any dependency change, establish that the analyzed APK corresponds to the checkout, resolve the coordinate and effective version that supplies com.google.android.gms.measurement.internal.zzgi, and obtain an authoritative advisory, release note, or fix commit showing that version is defective and a later version is not. If it is direct, only then update its declared version; if transitive, identify and update the parent dependency rather than forcing the transitive version. Do not substitute MD5 in the reported method without source, consumer, and compatibility evidence.

- The supplied target-method evidence contains no source content for zzh.
- The cited CrySL specification governs java.security.MessageDigest and requires the algorithm predicate to use SHA-256, SHA-384, or SHA-512.
- The reported class's owning artifact and resolved version are not established by the supplied dependency evidence.
- The repository versionCode is 23, whereas the dependency evidence identifies the analyzed APK version code as 22.
- MD5, SHA-256, SHA-384, and SHA-512 have different documented digest sizes, so an algorithm substitution can change derived bytes and length.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-005, CLM-006, CLM-007

**Strategy:** Before any dependency change, establish that the analyzed APK corresponds to the checkout, resolve the coordinate and effective version that supplies com.google.android.gms.measurement.internal.zzgi, and obtain an authoritative advisory, release note, or fix commit showing that version is defective and a later version is not. If it is direct, only then update its declared version; if transitive, identify and update the parent dependency rather than forcing the transitive version. Do not substitute MD5 in the reported method without source, consumer, and compatibility evidence.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest instances are acquired with getInstance; update supplies input; digest completes computation; digest(byte[]) performs a final update and completion; completion resets the object.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5, SHA-256, SHA-384, and SHA-512 are standard MessageDigest names; standard names are not case-sensitive; their digest sizes differ; and Java SE 25 mandates SHA-256 and SHA-384 but not SHA-512 in the relevant table.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is declared as `SPEC java.security.MessageDigest`; matches the stated getInstance, update, and digest event forms; orders them with `Get, (DWOU | (Update+, Digest))+`; and requires `algorithm in {"SHA-256", "SHA-384", "SHA-512"}` plus stated offset/length constraints.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — SHA-2 algorithms may be used for secure-hash applications, and SHA-256 is encouraged as a minimum when interoperability is required.
- [primary](https://www.rfc-editor.org/rfc/rfc6151.html) — MD5 is no longer acceptable where collision resistance is required; checksum/error-detection and security purposes require distinct consideration.
- [official](https://developer.android.com/reference/java/security/MessageDigest) — Android documents MessageDigest, getInstance, SHA-256, SHA-384, and SHA-512 from API level 1.
