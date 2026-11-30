<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `hash`

**Project:** `org.glpi.inventory.agent_39469.apk`  
**Class:** `com.google.firebase.crashlytics.internal.common.CommonUtils`  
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

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA-1

## Confirmed cause

No source-level cause is established for the reported constraint: the packet does not identify the application-resolved CommonUtils implementation, confirm that its factory call binds to java.security.MessageDigest, or establish that SHA-1 reaches that factory. The only observed implementation is the version-mismatched cached 19.4.2 artifact.

## Confirmed facts

- The application build configuration directly declares com.google.firebase:firebase-crashlytics:19.1.0.
- The supplied cached firebase-crashlytics 19.4.2 bytecode contains CommonUtils.hash(byte[], String), which calls java.security.MessageDigest.getInstance(String), then update(byte[]), then digest().
- The cached bytecode is not version-exact for the application's declared firebase-crashlytics:19.1.0 dependency.
- The current supplied CrySL rule governs java.security.MessageDigest and constrains its factory algorithm argument to SHA-256, SHA-384, or SHA-512.
- The supplied evidence does not establish the actual resolved artifact version, the reported factory argument value, or the reported invocation's receiver binding.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which resolved or packaged artifact version supplies com.google.firebase.crashlytics.internal.common.CommonUtils to the application?
- Does the reported version's CommonUtils.hash resolve its factory invocation to java.security.MessageDigest, and what algorithm values can reach that invocation?
- Does the digest-derived value cross persistence, network, protocol, interoperability, identity, or fixed-length value boundaries?
- Does official Firebase material identify a version or replacement that addresses this behavior?
- Which Android or Java runtime and security provider configuration applies if a candidate algorithm's availability must be assessed?

## Predicate assessment

### `The project declares the dependency com.google.firebase:firebase-crashlytics at version 19.1.0.` — confirmed (the requirement holds)

Evidence IDs: SUP-002, DEP-001. The app module build file contains a direct implementation declaration for com.google.firebase:firebase-crashlytics:19.1.0.

### `The reported CommonUtils.hash invocation is supplied by an identified resolved artifact and version in the application's dependency graph or packaged application.` — unknown (the evidence does not decide)

Evidence IDs: DEP-001, SUP-002, BYTE-001. The project declares firebase-crashlytics:19.1.0, but the resolved dependency graph and packaged-artifact inventory are unavailable. The only examined bytecode is a cache artifact at version 19.4.2, which is explicitly not version-exact.

### `The invocation evaluated under MessageDigestSpec resolves to java.security.MessageDigest.getInstance(String) or java.security.MessageDigest.getInstance(String, provider).` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, BYTE-001. The supplied target source is empty. A cached, version-mismatched firebase-crashlytics 19.4.2 class calls java.security.MessageDigest.getInstance(String), but that does not establish the receiver binding for the artifact actually used by the application.

### `The algorithm argument at the MessageDigest factory invocation evaluated under MessageDigestSpec belongs to {SHA-256, SHA-384, SHA-512}.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, BYTE-001, WEB-006. No target source or version-matched bytecode establishes the actual factory argument. In the cached 19.4.2 bytecode, the argument is the hash(byte[], String) method's second parameter; its possible values are not supplied.

### `The MessageDigest call sequence evaluated under MessageDigestSpec has a permitted Get-before-update-before-digest order.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, BYTE-001, WEB-006. The actual target artifact and source are not established. The cached 19.4.2 hash(byte[], String) method has a getInstance call followed by update(byte[]) and digest(), but that version-mismatched observation cannot establish the reported artifact's complete receiver-specific sequence or its factory constraint.

### `The cached firebase-crashlytics 19.4.2 implementation of hash(byte[], String) invokes MessageDigest.getInstance before MessageDigest.update(byte[]) and MessageDigest.digest().` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. The supplied disassembly shows getInstance at bytecode offset 3, update at offset 47, and digest at offset 51 in that order.

### `A candidate dependency migration has an official Firebase advisory, release note, or migration guide that identifies a fixed version or replacement applicable to this finding.` — unknown (the evidence does not decide)

Evidence IDs: WEB-001, WEB-006. No official Firebase release, advisory, or migration material is supplied. The available external material documents MessageDigest and the CrySL rule, rather than a Firebase Crashlytics fixed version or migration.

### `Changing the digest algorithm in the artifact used by the application preserves all persisted, transmitted, interoperability, and fixed-length digest-value contracts.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-003. No version-matched target implementation, consumer inventory, persisted-value inventory, protocol evidence, or external-contract evidence is supplied. The documented digest sizes differ across SHA-1 and the SHA-2 algorithms, so output compatibility cannot be established from the Java API alone.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Classify this as an uncorroborated finding in third-party Firebase Crashlytics rather than modify application code or force a transitive version. First resolve the artifact that supplies com.google.firebase.crashlytics.internal.common.CommonUtils and inspect version-matched source or bytecode. A dependency upgrade is supportable only if authoritative Firebase material identifies the resolved version as affected and a later fixed version; because firebase-crashlytics is directly declared, that future change would update the declared dependency version rather than constrain a transitive artifact.

- The application build configuration directly declares com.google.firebase:firebase-crashlytics:19.1.0.
- The supplied cached firebase-crashlytics 19.4.2 bytecode contains CommonUtils.hash(byte[], String), which calls java.security.MessageDigest.getInstance(String), then update(byte[]), then digest().
- The cached bytecode is not version-exact for the application's declared firebase-crashlytics:19.1.0 dependency.
- The current supplied CrySL rule governs java.security.MessageDigest and constrains its factory algorithm argument to SHA-256, SHA-384, or SHA-512.
- The supplied evidence does not establish the actual resolved artifact version, the reported factory argument value, or the reported invocation's receiver binding.
- Compatibility of an algorithm change is unknown because the supplied evidence does not establish consumers or external value contracts for the digest result.

## Forward compatibility

**Status:** `unknown`

Claim IDs: C-001, C-002, C-003, C-004, C-005, C-006

**Strategy:** Classify this as an uncorroborated finding in third-party Firebase Crashlytics rather than modify application code or force a transitive version. First resolve the artifact that supplies com.google.firebase.crashlytics.internal.common.CommonUtils and inspect version-matched source or bytecode. A dependency upgrade is supportable only if authoritative Firebase material identifies the resolved version as affected and a later fixed version; because firebase-crashlytics is directly declared, that future change would update the declared dependency version rather than constrain a transitive artifact.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; `digest(byte[])` adds final input and completes the digest; completion resets the object.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — Applications should use standard algorithm names because aliases may not be supported uniformly across providers.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — SHA-1, SHA-256, SHA-384, and SHA-512 have distinct documented digest sizes and algorithm support is specified in relation to Java/platform requirements and providers.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Java SE 8 lists MD5, SHA-1, and SHA-256 as required `MessageDigest` algorithms.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — Federal agencies should transition away from SHA-1 as soon as possible and use SHA-2 or SHA-3; SHA-256 is encouraged as a minimum when interoperability is required.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is declared for `java.security.MessageDigest`; it binds `getInstance`'s `algorithm` argument and constrains it to the three hyphenated SHA-2 names, with the quoted protocol and array bounds constraints.
