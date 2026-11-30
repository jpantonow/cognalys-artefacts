<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `zzQ`

**Project:** `com.ds.avare_404.apk`  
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

No source-level cause is established: the reviewed method content is absent, so the reported constraint predicate cannot be tied to a resolved `java.security.MessageDigest.getInstance` invocation or a verified MD5 argument. The rule's allow-list is established, but the application of that constraint to `zzQ` is not.

## Confirmed facts

- The supplied target-method evidence for zzQ has an empty source-content field.
- The examined build configuration applies the com.google.gms.google-services plugin and declares Firebase BoM-managed Firebase Analytics, Crashlytics, and Auth dependencies.
- The supplied build evidence does not establish the exact resolved artifact and version that supply com.google.android.gms.measurement.internal.zzpp.
- The supplied CrySL primary source declares java.security.MessageDigest as its governed API type and constrains its algorithm argument to SHA-256, SHA-384, or SHA-512.
- Java SE documentation supplied here does not establish Android-specific provider support for a candidate digest algorithm.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which artifact and resolved version provide com.google.android.gms.measurement.internal.zzpp in the built application?
- Does zzQ invoke java.security.MessageDigest.getInstance, and if so, what algorithm expression and runtime values does it use?
- What receiver-specific getInstance, update, and digest call sequence occurs in zzQ?
- Where does the digest result flow, and does any persisted, transmitted, protocol, identity, security, cross-release, or external compatibility contract consume it?
- Which Android API level and security provider configuration execute the reported component, and do they support the relevant governed algorithm?
- Which exact CrySL rule revision and detector type-resolution behavior produced the reported diagnostic?

## Predicate assessment

### `The reported invocation resolves to a java.security.MessageDigest.getInstance overload.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The supplied target-method evidence contains no source content, so it does not establish the receiver type or invoked overload.

### `The algorithm argument at the reported factory invocation belongs to the supplied CrySL rule's allowed set.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-004. The target method source is empty; the actual factory invocation and its argument cannot be inspected. The detector diagnostic is informational only and is not used as evidence.

### `The supplied CrySL source's algorithm constraint admits SHA-256, SHA-384, and SHA-512.` — confirmed (the requirement holds)

Evidence IDs: WEB-004. The supplied primary CrySL source declares the algorithm membership predicate with those three allowed literals.

### `The reported receiver-specific MessageDigest event sequence conforms to the supplied CrySL protocol.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-004. No target-method body or bytecode is supplied, and no Get, Update, or Digest event is observed in the supplied target source.

### `One declared and resolved dependency artifact and version are identified as supplying com.google.android.gms.measurement.internal.zzpp.` — unknown (the evidence does not decide)

Evidence IDs: DEP-001, SUP-001, SUP-002, SUP-003. The examined build files declare Firebase dependencies and a Google Services Gradle plugin, but no resolved dependency graph or artifact metadata identifies the artifact and resolved version containing the reported class. The dependency-context candidate attribution is not an exact ownership resolution.

### `The digest value produced by zzQ has no persistence, network, protocol, identity, security, or external-consumer compatibility contract.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SUP-001, SUP-002, SUP-003. The target method and its digest-consumer inventory were unavailable. The supplied build files do not establish the result's downstream consumers or representation.

### `A governed algorithm has provider support in the deployed Android runtime for this component.` — unknown (the evidence does not decide)

Evidence IDs: WEB-002, WEB-003. The supplied Java SE references explicitly do not establish Android provider availability, and no Android runtime/provider evidence is supplied.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not propose a dependency upgrade or an in-repository algorithm substitution from this packet. First resolve the artifact and offline-resolved version that owns `com.google.android.gms.measurement.internal.zzpp`, recover the reviewed method source or bytecode, and establish the digest result's consumers. A dependency change would be supportable only if an authoritative artifact-specific advisory, changelog, or fix commit identifies this resolved version as defective and a later version as fixed. If that artifact is direct, change its declared version; if transitive, propose upgrading its resolved parent rather than forcing the transitive version. Any future literal replacement must also satisfy the existing case-policy conditions and Android-provider compatibility.

- The supplied target-method evidence for zzQ has an empty source-content field.
- The supplied build evidence does not establish the exact resolved artifact and version that supply com.google.android.gms.measurement.internal.zzpp.
- The supplied CrySL primary source declares java.security.MessageDigest as its governed API type and constrains its algorithm argument to SHA-256, SHA-384, or SHA-512.
- Java SE documentation supplied here does not establish Android-specific provider support for a candidate digest algorithm.

## Forward compatibility

**Status:** `unknown`

Claim IDs: C-001, C-003, C-004, C-006

**Strategy:** Do not propose a dependency upgrade or an in-repository algorithm substitution from this packet. First resolve the artifact and offline-resolved version that owns `com.google.android.gms.measurement.internal.zzpp`, recover the reviewed method source or bytecode, and establish the digest result's consumers. A dependency change would be supportable only if an authoritative artifact-specific advisory, changelog, or fix commit identifies this resolved version as defective and a later version as fixed. If that artifact is direct, change its declared version; if transitive, propose upgrading its resolved parent rather than forcing the transitive version. Any future literal replacement must also satisfy the existing case-policy conditions and Android-provider compatibility.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; `digest(byte[])` performs a final update followed by completion; completion resets the instance.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Oracle JCA material uses `MessageDigest.getInstance("SHA-256")`; standard-names documentation identifies digest sizes and states that applications must determine whether an algorithm meets their security requirements.
- [official](https://docs.oracle.com/en/java/javase/11/docs/specs/security/standard-names.html) — Algorithm implementation requirements are version-specific Java SE documentation and are not an Android compatibility determination.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule declares `SPEC java.security.MessageDigest`, models `getInstance`, `update`, and `digest`, requires `algorithm in {"SHA-256", "SHA-384", "SHA-512"};`, and specifies the stated protocol and bounds constraints.
