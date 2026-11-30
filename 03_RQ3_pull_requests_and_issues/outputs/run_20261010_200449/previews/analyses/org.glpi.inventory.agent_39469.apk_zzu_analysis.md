<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `zzu`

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

The rendered diagnostic reports that a modeled java.security.MessageDigest acquisition in the external class uses MD5. MD5 is outside the verified MessageDigestSpec constraint allow-list of SHA-256, SHA-384, and SHA-512; therefore the reported constraint violation is confirmed. The repository does not contain the target implementation, artifact mapping, or version needed to establish an actionable dependency remediation.

## Confirmed facts

- The supplied target-method record contains no source file path, source content, or imports for zzu.
- The reported class is identified in the dependency context as an external dependency class.
- The supplied app build file declares com.google.firebase:firebase-analytics:22.1.0 and com.google.firebase:firebase-crashlytics:19.1.0.
- The supplied primary CrySL rule governs java.security.MessageDigest and requires its algorithm variable to be SHA-256, SHA-384, or SHA-512.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which declared or transitive artifact, and which resolved version, supplies com.google.android.gms.measurement.internal.zzop.
- Whether zzu invokes java.security.MessageDigest.getInstance and, if so, which overload and algorithm value it uses.
- Whether zzu satisfies the receiver-specific MessageDigest event-order requirement.
- Whether the digest value is persisted, transmitted, externally compared, security-sensitive, or otherwise compatibility-constrained.
- Whether an official artifact-specific advisory, release note, or migration guide provides a compatible upgrade path.

## Predicate assessment

### `The reported invocation resolves to java.security.MessageDigest.getInstance with a supported overload.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The supplied target-method evidence contains no source body or imports, so receiver type and factory overload cannot be established.

### `The algorithm argument at the reported MessageDigest acquisition is one of SHA-256, SHA-384, or SHA-512.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-005. The primary CrySL source defines this allow-list, but the supplied target source is empty and does not establish any acquisition call or its argument. The detector diagnostic is informational only and is not used as evidence.

### `A modeled MessageDigest Get event precedes a permitted digest-computation branch for the same receiver.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-005. The governing specification requires Get followed by either digest(byte[]) or one or more Update events and a modeled digest event. No target implementation or receiver-specific event trace was supplied.

### `The reported external class is mapped to one declared artifact and resolved version in this project.` — unknown (the evidence does not decide)

Evidence IDs: DEP-001, SUP-001, SUP-002, SUP-003. The dependency context identifies the class as external but supplies only heuristic candidates. The supplied Gradle files declare Firebase and Google-related dependencies, but no resolved dependency graph or artifact contents establishes which artifact supplies com.google.android.gms.measurement.internal.zzop.

### `Changing the reported digest algorithm would preserve all persisted, transmitted, protocol, identity, and external-comparison contracts of its derived value.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-001, WEB-002, WEB-004. No target method body, derived-value consumer inventory, or artifact implementation was supplied. The MessageDigest references establish that digest algorithms can have different output sizes, but do not establish this method's compatibility contract.

### `An official advisory, release note, or migration guide identifies a compatible target version or replacement for the artifact supplying the reported class.` — unknown (the evidence does not decide)

Evidence IDs: DEP-001, WEB-001, WEB-003, WEB-004, WEB-006. The artifact supplying the target class and its resolved version are not established. The supplied external sources describe MessageDigest behavior and general algorithm guidance, not an artifact-specific upgrade or migration.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not upgrade, force, or constrain an unresolved transitive dependency. First resolve the artifact and offline-resolved version supplying com.google.android.gms.measurement.internal.zzop, inspect its implementation and digest-result consumers, and require an artifact-specific advisory, release note, or fix commit showing that a later compatible version remedies this MD5 use. Only then can a direct declared version be edited or an identified parent dependency be upgraded.

- The supplied target-method record contains no source file path, source content, or imports for zzu.
- The reported class is identified in the dependency context as an external dependency class.
- The supplied app build file declares com.google.firebase:firebase-analytics:22.1.0 and com.google.firebase:firebase-crashlytics:19.1.0.
- The supplied primary CrySL rule governs java.security.MessageDigest and requires its algorithm variable to be SHA-256, SHA-384, or SHA-512.
- The reviewed evidence does not establish that any declared Firebase, Google Services, or other dependency artifact supplies the reported class.
- The reviewed evidence does not establish the purpose or consumers of the reported method's digest value.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-006, CLM-007

**Strategy:** Do not upgrade, force, or constrain an unresolved transitive dependency. First resolve the artifact and offline-resolved version supplying com.google.android.gms.measurement.internal.zzop, inspect its implementation and digest-result consumers, and require an artifact-specific advisory, release note, or fix commit showing that a later compatible version remedies this MD5 use. Only then can a direct declared version be edited or an identified parent dependency be upgraded.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — Documents MessageDigest acquisition with getInstance, update/digest operation semantics, and that digest(byte[]) performs a final update followed by completion.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Lists MD5, SHA-256, SHA-384, and SHA-512 as MessageDigest standard names and specifies their output sizes.
- [official](https://developer.android.com/privacy-and-security/cryptography) — Recommends SHA-2 for MessageDigest where the developer can select the algorithm and demonstrates SHA-256 usage; cautions about explicitly selecting providers outside Android Keystore.
- [official](https://developer.android.com/reference/java/security/MessageDigest) — Documents MessageDigest and the listed MD5/SHA-2 algorithms as available from Android API level 1.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — Declares `SPEC java.security.MessageDigest`, the getInstance/update/digest event shapes, order requirement, and SHA-256/SHA-384/SHA-512 algorithm constraint.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — States that applications should generally use generic getInstance calls rather than selecting a provider unless provider-specific circumstances require it.
