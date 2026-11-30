<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `zza`

**Project:** `org.glpi.inventory.agent_39469.apk`  
**Class:** `com.google.android.gms.measurement.internal.zzop`  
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

The rendered diagnostic identifies MD5 as the algorithm selected for the detector-modeled MessageDigest acquisition; MD5 is outside the verified rule's SHA-256/SHA-384/SHA-512 allow-list. The actual dependency source is absent, so no repository edit target or upstream artifact/version is established.

## Confirmed facts

- The published CrySL MessageDigest rule governs java.security.MessageDigest and requires the factory algorithm to be one of SHA-256, SHA-384, or SHA-512.
- The supplied target-method evidence contains no source content for zza.
- The supplied top-level build file declares com.google.gms:google-services:4.3.14 as a buildscript classpath dependency.
- The supplied app build file declares com.google.firebase:firebase-analytics:22.1.0 and com.google.firebase:firebase-crashlytics:19.1.0 as implementation dependencies.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which exact resolved dependency artifact and version contain com.google.android.gms.measurement.internal.zzop?
- Does zza invoke java.security.MessageDigest.getInstance, and if so, which overload and algorithm argument does it use?
- Does the reported invocation satisfy the applicable CrySL algorithm predicate and event-order requirements?
- What data is digested, and where does the resulting digest value flow?
- Does any persisted, transmitted, protocol, external-comparison, identity, or security contract depend on the digest output?
- Which CrySL rule revision and detector resolution trace produced the reported diagnostic?

## Predicate assessment

### `The reported factory invocation resolves to java.security.MessageDigest.getInstance with a modeled overload.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The target method source is empty, so the receiver type and invoked overload cannot be established.

### `The algorithm selected at the reported factory invocation belongs to the applicable MessageDigest rule allow-list.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-005. The published CrySL rule requires SHA-256, SHA-384, or SHA-512 for its governed factory event, but no reviewed target source establishes an invocation, its argument, or its value.

### `The reported receiver-specific MessageDigest event sequence conforms to the applicable CrySL protocol.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-005. No target method body or source-level Get, Update, or Digest event is supplied for the reported method.

### `A declared and resolved repository dependency artifact owns com.google.android.gms.measurement.internal.zzop at a known version.` — unknown (the evidence does not decide)

Evidence IDs: DEP-001, SUP-001, SUP-002, SUP-003. The supplied build files declare Google Services, Firebase, and other dependencies, but they do not resolve the reported class to an exact artifact or provide a resolved dependency tree.

### `The reported digest output has no persisted, transmitted, external-comparison, protocol, identity, or security consumer.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The target method body and digest-output consumer inventory are unavailable. The supplied repository scope therefore does not establish the output's downstream uses.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not modify a dependency declaration or force a transitive version. First resolve the artifact that contains com.google.android.gms.measurement.internal.zzop and inspect its exact version and contents; only an authoritative advisory, release note, or fix commit establishing an affected version and later fixed version could support an upstream dependency update.

- The published CrySL MessageDigest rule governs java.security.MessageDigest and requires the factory algorithm to be one of SHA-256, SHA-384, or SHA-512.
- The supplied target-method evidence contains no source content for zza.
- The supplied top-level build file declares com.google.gms:google-services:4.3.14 as a buildscript classpath dependency.
- The supplied app build file declares com.google.firebase:firebase-analytics:22.1.0 and com.google.firebase:firebase-crashlytics:19.1.0 as implementation dependencies.
- The supplied evidence does not establish that any declared dependency is the exact artifact that contains com.google.android.gms.measurement.internal.zzop.
- The supplied evidence does not establish that the reported method invokes java.security.MessageDigest or selects any particular algorithm at runtime.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLAIM-001, CLAIM-002, CLAIM-003, CLAIM-004, CLAIM-005, CLAIM-006

**Strategy:** Do not modify a dependency declaration or force a transitive version. First resolve the artifact that contains com.google.android.gms.measurement.internal.zzop and inspect its exact version and contents; only an authoritative advisory, release note, or fix commit establishing an affected version and later fixed version could support an upstream dependency update.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` acquires digest implementations with `getInstance`, accepts input through update/digest methods, finishes with digest methods, and specifies the stated lifecycle and provider behavior.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5, SHA-256, SHA-384, and SHA-512 are standard digest names with documented 128-, 256-, 384-, and 512-bit outputs respectively; standard names are case-insensitive.
- [official](https://developer.android.com/privacy-and-security/cryptography) — Android recommends SHA-2, such as SHA-256, for `MessageDigest` when compatibility constraints do not dictate otherwise, and advises against provider pinning when no particular provider is required.
- [official](https://developer.android.com/reference/java/security/MessageDigest) — The Android API reference lists MD5, SHA-256, SHA-384, and SHA-512 as available from Android API level 1.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule declares `SPEC java.security.MessageDigest`, models `getInstance(algorithm)` and `getInstance(algorithm, _)`, and requires `algorithm in {"SHA-256", "SHA-384", "SHA-512"};`.
