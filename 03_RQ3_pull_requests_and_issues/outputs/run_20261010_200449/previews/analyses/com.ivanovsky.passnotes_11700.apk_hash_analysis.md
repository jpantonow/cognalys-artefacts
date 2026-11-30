<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `hash`

**Project:** `com.ivanovsky.passnotes_11700.apk`  
**Class:** `org.eclipse.jgit.storage.file.FileBasedConfig`  
**Specification:** `MessageDigestSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_FINDING_NO_SAFE_FIX`

## Interpretation

The detector violation was confirmed, but the available evidence does not support a safe automatic code change. This is not classified as a false positive.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA-1

## Confirmed cause

The detector rendered a concrete constraint violation identifying SHA-1 as the MessageDigest factory algorithm, which is outside the verified rule's SHA-256/SHA-384/SHA-512 allow-list. The inspected bytecode confirms a MessageDigest digest(byte[]) computation in cached third-party JGit but does not independently expose the helper acquisition or argument.

## Confirmed facts

- The cached JGit bytecode for FileBasedConfig.hash(byte[]) invokes Constants.newMessageDigest(), invokes java.security.MessageDigest.digest(byte[]) using the method parameter, and converts the returned bytes using ObjectId.fromRaw(byte[]).
- The cached target class is from org.eclipse.jgit:org.eclipse.jgit:6.2.0.202206071550-r, and the repository version catalog declares that same main JGit artifact version.
- The supplied CrySL specification governs java.security.MessageDigest and constrains the algorithm captured from getInstance to SHA-256, SHA-384, or SHA-512.
- The observed digest(byte[]) invocation is on a bytecode-resolved java.security.MessageDigest receiver, but the factory acquisition and its algorithm argument are not visible in the supplied target method bytecode.
- SHA-1 and the SHA-2 algorithms have differing defined digest output lengths, and the supplied Java sources do not define application-specific migration behavior for stored or exchanged digest values.

## Unsupported hypotheses

None reported.

## Missing evidence

- What implementation and algorithm-selection behavior does org.eclipse.jgit.lib.Constants.newMessageDigest() have in the artifact actually packaged by the application?
- Which artifact version is resolved and packaged for the analyzed application, as distinct from the matching local Gradle-cache artifact?
- Does the returned ObjectId or its underlying digest-derived value participate in persisted data, interoperability formats, network exchanges, identity, or security-sensitive comparisons?
- Which precise CrySL rule revision and detector call-resolution trace produced the report?
- Which providers and digest algorithms are available in the deployed Android runtime?

## Predicate assessment

### `The digest invocation in the cached FileBasedConfig.hash(byte[]) bytecode has a receiver of type java.security.MessageDigest.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. The cached bytecode invokes java/security/MessageDigest.digest with a byte-array argument.

### `The MessageDigest computation in FileBasedConfig.hash(byte[]) is preceded by a resolved MessageDigest.getInstance acquisition on the same receiver.` — unknown (the evidence does not decide)

Evidence IDs: . The supplied bytecode shows a call to Constants.newMessageDigest() before digest(byte[]), but does not include that helper's implementation or otherwise establish its factory call and returned receiver identity.

### `The algorithm selected by the MessageDigest factory acquisition used for FileBasedConfig.hash(byte[]) belongs to the governed allow-list.` — unknown (the evidence does not decide)

Evidence IDs: . The supplied CrySL rule allows SHA-256, SHA-384, and SHA-512 for its MessageDigest factory algorithm parameter. The supplied bytecode has no visible factory call or algorithm argument, and the helper implementation is not supplied. The detector diagnostic is informational only and is not decision evidence.

### `The receiver-specific MessageDigest event sequence used by FileBasedConfig.hash(byte[]) conforms to the governed Get followed by digest-computation protocol.` — unknown (the evidence does not decide)

Evidence IDs: . digest(byte[]) is observed, but acquisition and algorithm-selection evidence for the helper-returned receiver is absent. Therefore the required receiver-specific Get-to-DigestWithInput sequence is not established.

### `The JGit artifact cached as org.eclipse.jgit:org.eclipse.jgit:6.2.0.202206071550-r is the artifact version resolved and packaged by the analyzed application.` — unknown (the evidence does not decide)

Evidence IDs: . The cached artifact is exact and contains the target class, and the repository declares a matching JGit module version. The supplied dependency graph and packaged-artifact provenance do not establish what the analyzed application resolved or shipped.

### `The deployed runtime provider supports the selected governed digest algorithm for this application.` — unknown (the evidence does not decide)

Evidence IDs: . The supplied materials do not establish the application's deployed runtime, configured providers, or the actual algorithm selected by the helper.

### `The ObjectId produced from the digest in FileBasedConfig.hash(byte[]) has no persisted, transmitted, protocol, identity, or security-sensitive consumer.` — unknown (the evidence does not decide)

Evidence IDs: . The bytecode establishes conversion of the digest bytes to ObjectId, but the downstream consumers of that ObjectId within JGit and any packaged application behavior are not supplied.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not alter the declared JGit version or force a transitive JGit version from this finding. First obtain primary/official upstream evidence that org.eclipse.jgit:org.eclipse.jgit 6.2.0.202206071550-r is defective for this specific SHA-1 use and identify a later fixed version or upstream remediation. Then establish the resolved dependency path: update the declared coordinate only if JGit is directly resolved; if it is transitive, upgrade its resolved parent rather than constraining JGit independently. Any eventual change must preserve ObjectId compatibility or be accompanied by an upstream-supported compatibility strategy.

- The cached JGit bytecode for FileBasedConfig.hash(byte[]) invokes Constants.newMessageDigest(), invokes java.security.MessageDigest.digest(byte[]) using the method parameter, and converts the returned bytes using ObjectId.fromRaw(byte[]).
- The cached target class is from org.eclipse.jgit:org.eclipse.jgit:6.2.0.202206071550-r, and the repository version catalog declares that same main JGit artifact version.
- The supplied CrySL specification governs java.security.MessageDigest and constrains the algorithm captured from getInstance to SHA-256, SHA-384, or SHA-512.
- The observed digest(byte[]) invocation is on a bytecode-resolved java.security.MessageDigest receiver, but the factory acquisition and its algorithm argument are not visible in the supplied target method bytecode.
- The supplied evidence does not establish that the locally cached JGit artifact is the version packaged by the analyzed application.
- SHA-1 and the SHA-2 algorithms have differing defined digest output lengths, and the supplied Java sources do not define application-specific migration behavior for stored or exchanged digest values.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005, CLM-007

**Strategy:** Do not alter the declared JGit version or force a transitive JGit version from this finding. First obtain primary/official upstream evidence that org.eclipse.jgit:org.eclipse.jgit 6.2.0.202206071550-r is defective for this specific SHA-1 use and identify a later fixed version or upstream remediation. Then establish the resolved dependency path: update the declared coordinate only if JGit is directly resolved; if it is transitive, upgrade its resolved parent rather than constraining JGit independently. Any eventual change must preserve ObjectId compatibility or be accompanied by an upstream-supported compatibility strategy.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest computes message digests; digest methods finalize and reset state; digest(byte[]) performs a final update and digest; Java SE 26 documents required algorithms and standard-name use.
- [official](https://docs.oracle.com/en/java/javase/20/docs/specs/security/standard-names.html) — SHA-1, SHA-256, SHA-384, and SHA-512 have defined, differing digest lengths and standard names.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — SHA-256 is required support for MessageDigest in the documented Java SE versions.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — NIST directs transition away from SHA-1 for new cryptographic protection and identifies SHA-2/SHA-3 alternatives, while addressing limited legacy processing separately.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is scoped to `java.security.MessageDigest`, models `getInstance`, `update`, and `digest`, and contains the stated algorithm and bounds constraints.
