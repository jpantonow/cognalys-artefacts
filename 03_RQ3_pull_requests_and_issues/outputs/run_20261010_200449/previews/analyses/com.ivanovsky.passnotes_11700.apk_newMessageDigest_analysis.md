<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `newMessageDigest`

**Project:** `com.ivanovsky.passnotes_11700.apk`  
**Class:** `org.eclipse.jgit.lib.Constants`  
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

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA-1

## Confirmed cause

The cached third-party JGit `Constants.newMessageDigest()` method calls `java.security.MessageDigest.getInstance(String)` with literal `SHA-1`; that argument violates the verified MessageDigest CrySL algorithm-membership constraint (CLM-001, CLM-002, CLM-003).

## Confirmed facts

- The cached org.eclipse.jgit:org.eclipse.jgit:6.2.0.202206071550-r bytecode defines Constants.newMessageDigest() to request SHA-1 from java.security.MessageDigest.getInstance(String) and return the resulting MessageDigest.
- The verified CrySL specification is scoped to java.security.MessageDigest and its documented algorithm predicate admits SHA-256, SHA-384, and SHA-512.
- The cached method's SHA-1 factory argument does not satisfy the verified CrySL algorithm predicate.
- The application declares org.eclipse.jgit:org.eclipse.jgit and org.eclipse.jgit:org.eclipse.jgit.ssh.jsch directly with the same catalog version expression, 6.2.0.202206071550-r.
- The supplied evidence does not establish that the cached JGit artifact is the dependency version resolved into the application or included in a produced APK.
- The supplied evidence does not establish the inputs to the returned MessageDigest instances, their completion paths, or the uses of their digest outputs.
- The supplied external materials do not identify a JGit-specific target version, replacement artifact, or official JGit migration source.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the cached JGit artifact is the version resolved into and packaged by the application build variant.
- Which reachable callers receive MessageDigest instances from Constants.newMessageDigest and whether those receivers follow the required update/digest sequence.
- What data is supplied to those MessageDigest instances and how their output bytes are consumed.
- Whether digest outputs participate in persisted data, cache keys, protocols, external interoperability, identity values, or comparisons against values from prior releases or other programs.
- Which MessageDigest provider is used in deployed environments and whether a selected governed algorithm is available there.
- Which exact CrySL rule revision and scanner normalization behavior produced the detector report; the verified rule lists dashed SHA-2 names only, while the diagnostic context lists additional undashed aliases.
- Whether an official JGit migration source identifies a compatible target version or replacement.

## Predicate assessment

### `The factory call in org.eclipse.jgit.lib.Constants.newMessageDigest selects an algorithm admitted by the verified MessageDigest CrySL allow-list.` — violated (the requirement does not hold)

Evidence IDs: BYTE-001, WEB-005. The cached bytecode loads the literal "SHA-1" immediately before invoking java.security.MessageDigest.getInstance(String). The verified rule admits only "SHA-256", "SHA-384", and "SHA-512".

### `The relevant factory invocation is a java.security.MessageDigest.getInstance(String) call governed by the verified MessageDigest CrySL specification.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-005. The bytecode resolves the invoked static method to java/security/MessageDigest.getInstance:(Ljava/lang/String;)Ljava/security/MessageDigest;. The verified specification is scoped to java.security.MessageDigest and models getInstance.

### `Each MessageDigest instance returned by Constants.newMessageDigest follows the receiver-specific CrySL computation sequence required after acquisition.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-005. The supplied bytecode establishes only the factory method and its return value. It does not establish update or digest calls on returned receivers, their receiver identity, or reachable caller paths.

### `The application resolves or packages org.eclipse.jgit:org.eclipse.jgit at version 6.2.0.202206071550-r.` — unknown (the evidence does not decide)

Evidence IDs: DEP-001, SUP-002, BYTE-001. The application directly declares the jgit catalog alias, the catalog maps that alias to org.eclipse.jgit:org.eclipse.jgit with version 6.2.0.202206071550-r, and a matching artifact exists in the local cache. No resolved dependency tree or packaged-artifact inventory establishes what the application actually resolves or ships.

### `Digest values produced by MessageDigest instances returned from Constants.newMessageDigest are used only as in-process recomputed values without persistence, transmission, protocol, identity, or security-sensitive consumers.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001. No receiver-specific caller trace or digest-consumer inventory is supplied. The factory method returns a MessageDigest instance, but the later input and output flows are not present in the examined evidence.

### `A governed replacement algorithm selected for this dependency is supported by the deployed runtime provider configuration.` — unknown (the evidence does not decide)

Evidence IDs: SUP-002, WEB-002. The supplied build configuration establishes compileSdk, minSdk, targetSdk, and a JVM toolchain, but it does not establish the deployed MessageDigest provider configuration or candidate-algorithm support on deployed devices.

### `A target JGit version or replacement accompanied by an official advisory, release note, or migration guide has been identified for this dependency change.` — unknown (the evidence does not decide)

Evidence IDs: WEB-001, WEB-002, WEB-004, WEB-005. The supplied external materials document MessageDigest semantics, standard names, general SHA-1 transition guidance, and the CrySL rule; none identifies a JGit target version, replacement, or official JGit migration source.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Classify this as a third-party JGit finding rather than upgrade or patch it. The cached `org.eclipse.jgit:org.eclipse.jgit:6.2.0.202206071550-r` bytecode contains the prohibited SHA-1 acquisition, but the declared catalog version is not established as the effective packaged version and no authoritative JGit advisory, release note, or fix commit identifies a later non-defective version. Re-adjudication requires both effective-resolution evidence and an authoritative JGit remediation source; do not force a transitive constraint or substitute an unverified version.

- The cached method's SHA-1 factory argument does not satisfy the verified CrySL algorithm predicate.
- The supplied evidence does not establish that the cached JGit artifact is the dependency version resolved into the application or included in a produced APK.
- The supplied external materials do not identify a JGit-specific target version, replacement artifact, or official JGit migration source.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-003, CLM-005, CLM-007

**Strategy:** Classify this as a third-party JGit finding rather than upgrade or patch it. The cached `org.eclipse.jgit:org.eclipse.jgit:6.2.0.202206071550-r` bytecode contains the prohibited SHA-1 acquisition, but the declared catalog version is not established as the effective packaged version and no authoritative JGit advisory, release note, or fix commit identifies a later non-defective version. Re-adjudication requires both effective-resolution evidence and an authoritative JGit remediation source; do not force a transitive constraint or substitute an unverified version.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; `getInstance` takes an algorithm name; `digest(byte[])` performs a final update followed by digest completion; `digest()` resets the instance.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — SHA family standard names and their output sizes are documented here; standard names are case-insensitive; platform support requirements are version-specific.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Java SE 8 documentation identifies its mandatory MessageDigest algorithms and directs users to implementation/provider documentation for additional support.
- [official](https://csrc.nist.gov/projects/hash-functions/nist-policy-on-hash-functions) — NIST recommends transitioning away from SHA-1 and using SHA-2 or SHA-3; it encourages SHA-256 at minimum for interoperability-sensitive hash applications.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is scoped to `java.security.MessageDigest`, models `getInstance`, `update`, and `digest`, and contains the exact dashed SHA-2 algorithm predicate quoted in the findings.
