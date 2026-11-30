<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `zzh`

**Project:** `com.craxiom.networksurvey_114.apk`  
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

The rendered finding reports MD5 for the MessageDigestSpec algorithm constraint; MD5 is outside the verified rule allow-list of SHA-256, SHA-384, and SHA-512. The reported code is third-party dependency code, but no authoritative release evidence establishes a dependency version defect and fixed successor.

## Confirmed facts

- The reviewed repository does not supply source content for com.google.android.gms.measurement.internal.zzgi#zzh.
- The reported class is identified in the supplied dependency context as an external dependency class.
- The supplied current CrySL rule is scoped to java.security.MessageDigest and defines factory, update, and digest events with an algorithm constraint allowing SHA-256, SHA-384, and SHA-512.
- No supplied target-source evidence resolves a MessageDigest factory receiver, shows an algorithm argument, or establishes a MessageDigest event sequence in zzh.
- The output length of MD5 differs from the documented output lengths of SHA-256, SHA-384, and SHA-512.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which resolved artifact and version contain com.google.android.gms.measurement.internal.zzgi?
- Does zzh invoke java.security.MessageDigest.getInstance, and if so, what algorithm expression reaches that call?
- Does the relevant receiver satisfy the CrySL Get and digest event-order requirements?
- Does the reported digest output participate in persisted data, network communication, protocol fields, external comparisons, identity, or security processing?
- Does the detector-bundled MessageDigestSpec revision or detector normalization account for SHA256, SHA384, and SHA512 spellings in addition to the current source rule's hyphenated names?
- Which Android build variant and resolved dependency graph produced the reported external class?

## Predicate assessment

### `The reported target invocation resolves to java.security.MessageDigest.getInstance(String) or a provider-selecting overload.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The target method source is empty and the call binding is unresolved, so no receiver-resolution or factory-call evidence establishes this requirement.

### `The algorithm argument at the reported governed factory call is one of SHA-256, SHA-384, or SHA-512.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-004. The current CrySL rule requires one of these hyphenated algorithm names, but the supplied repository evidence contains no target method body or algorithm argument expression.

### `A receiver-specific MessageDigest event sequence conforms to Get followed by one or more permitted digest-computation branches.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-004. The source for zzh and any receiver-specific Get, Update, or Digest events were not supplied, so event order cannot be assessed.

### `The reported target method is available for source-level review in the supplied evidence.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, DEP-001. The mandatory target-method evidence contains an empty source path and empty content. The supplied dependency context also identifies the class as external to the checkout.

### `One declared artifact and resolved version are established as the owner of com.google.android.gms.measurement.internal.zzgi.` — unknown (the evidence does not decide)

Evidence IDs: DEP-001, SUP-001, SUP-002, SUP-003. The dependency context provides only a likely candidate based on token overlap and expressly does not establish the exact artifact or resolved version. The supplied Gradle files do not provide a resolved dependency graph or artifact metadata for this class.

### `The digest value produced by the reported method has no persisted, transmitted, externally compared, protocol-bound, identity, or security-sensitive consumer.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SUP-001, SUP-002, SUP-003. No target method implementation or digest-value consumer inventory was supplied. The relevant consumer classification cannot be established from the available build files.

### `A change to the reported digest algorithm preserves every applicable output-format and cross-release compatibility contract.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-002. The target implementation, output consumers, and any persisted or external digest-value contracts are unavailable. Official API sources document differing digest output lengths but do not establish this application's compatibility requirements.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The reported target method is available for source-level review in the supplied evidence.**
  The mandatory target-method evidence contains an empty source path and empty content. The supplied dependency context also identifies the class as external to the checkout.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not change a dependency declaration or force a transitive version from the available evidence. First resolve the artifact and effective version that own com.google.android.gms.measurement.internal.zzgi, obtain an authoritative advisory, changelog, or fix commit establishing an affected and fixed release, and then upgrade the declaring direct dependency or the resolved parent dependency as appropriate. Do not infer ownership from lexical package-token overlap or constrain the transitive library independently.

- The reviewed repository does not supply source content for com.google.android.gms.measurement.internal.zzgi#zzh.
- The reported class is identified in the supplied dependency context as an external dependency class.
- The exact artifact and resolved version supplying com.google.android.gms.measurement.internal.zzgi are not established by the supplied evidence.
- The supplied current CrySL rule is scoped to java.security.MessageDigest and defines factory, update, and digest events with an algorithm constraint allowing SHA-256, SHA-384, and SHA-512.
- No supplied target-source evidence resolves a MessageDigest factory receiver, shows an algorithm argument, or establishes a MessageDigest event sequence in zzh.
- The reported algorithm selection and rule conformance of zzh cannot be determined from the supplied repository source evidence.
- Whether the digest output has a persisted, transmitted, protocol, or external compatibility contract is not established in the supplied scope.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005, CLM-006, CLM-008

**Strategy:** Do not change a dependency declaration or force a transitive version from the available evidence. First resolve the artifact and effective version that own com.google.android.gms.measurement.internal.zzgi, obtain an authoritative advisory, changelog, or fix commit establishing an affected and fixed release, and then upgrade the declaring direct dependency or the resolved parent dependency as appropriate. Do not infer ownership from lexical package-token overlap or constrain the transitive library independently.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `getInstance` accepts an algorithm name; `update` and `digest` provide the documented digest lifecycle; `digest(byte[])` performs a final update followed by completion; completion resets the object.
- [official](https://docs.oracle.com/en/java/javase/17/docs/specs/security/standard-names.html) — MD5, SHA-256, SHA-384, and SHA-512 are standard names; their documented output lengths are 128, 256, 384, and 512 bits respectively.
- [official](https://developer.android.com/reference/java/security/MessageDigest) — Android lists MD5, SHA-256, SHA-384, and SHA-512 as supported from API level 1.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule declares `SPEC java.security.MessageDigest`, models `getInstance`, `update`, and `digest` events, and requires `algorithm in {"SHA-256", "SHA-384", "SHA-512"};` along with its stated order and bounds constraints.
- [official](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-131Ar2.pdf) — SHA-2 functions including SHA-256, SHA-384, and SHA-512 are acceptable for all hash-function applications; a MAC uses a MAC algorithm and a cryptographic key.
