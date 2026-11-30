<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `hash`

**Project:** `com.tananaev.passportreader_22.apk`  
**Class:** `com.google.firebase.crashlytics.internal.common.CommonUtils`  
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

The detector rendered a constraint message that associates SHA-1 with the relevant java.security.MessageDigest.getInstance invocation. SHA-1 is outside the verified MessageDigestSpec allow-list, so the reported algorithm-constraint predicate is violated. The reported implementation is third-party Firebase Crashlytics code; the exact packaged artifact/version remains unresolved.

## Confirmed facts

- The cached firebase-crashlytics-20.1.1 artifact contains CommonUtils and two private hash overloads: hash(String, String) and hash(byte[], String).
- In the cached hash(byte[], String) method, MessageDigest construction, update, digest completion, hex conversion, and return occur on the non-exception path; a NoSuchAlgorithmException path logs and returns an empty String.
- The repository directly declares firebase-crashlytics without a version expression in gradle/libs.versions.toml and references it from the app's googleImplementation configuration.
- The supplied primary CrySL source declares a specification for java.security.MessageDigest and constrains its factory algorithm parameter to SHA-256, SHA-384, or SHA-512.
- SHA-1, SHA-256, SHA-384, and SHA-512 have documented different standard output sizes: 160, 256, 384, and 512 bits respectively.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which artifact version and variant supplied com.google.firebase.crashlytics.internal.common.CommonUtils to the analyzed APK?
- What value or set of values reaches the String algorithm parameter of the relevant hash(byte[], String) invocation?
- Does the finding apply to the cached 20.1.1 bytecode, a different resolved Firebase Crashlytics version, or another packaged class copy?
- How is the returned hex digest consumed by all reachable callers, including any persistence, protocol, cache-key, identity, or security use?
- Which exact MessageDigest CrySL rule revision and scanner behavior produced the finding, particularly regarding unhyphenated SHA-2 aliases?
- Which MessageDigest providers and algorithms are available in the deployed Android runtime configuration?

## Predicate assessment

### `The cached artifact method's successful branch invokes java.security.MessageDigest.getInstance before MessageDigest.update(byte[]) and MessageDigest.digest().` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. The cached bytecode for private static hash(byte[], String) invokes getInstance at bytecode offset 3, update(byte[]) at offset 47, and digest() at offset 51. The exception branch returns an empty string before update or digest.

### `The MessageDigest factory call in the cached artifact resolves to java.security.MessageDigest.getInstance(String).` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. The cached bytecode method reference is java/security/MessageDigest.getInstance:(Ljava/lang/String;)Ljava/security/MessageDigest;.

### `The algorithm argument used by the relevant MessageDigest factory invocation is in the applicable governed allow-list.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, SRC-001, WEB-003. The cached method passes its String parameter directly to getInstance, but evidence does not establish the value supplied to that parameter. The reviewed target source is empty, and the cached artifact is not established as the version in the analyzed build. The supplied primary CrySL source declares only SHA-256, SHA-384, and SHA-512 as allowed values, but does not establish this invocation's argument.

### `The cached method's MessageDigest completion is preceded by a modeled MessageDigest update on the same local receiver.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. After storing the getInstance result in local variable 2, the successful branch loads local variable 2 for update(byte[]) and then again for digest().

### `The cached method's successful MessageDigest path conforms to the supplied CrySL rule's complete allowed algorithm and event requirements.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-003. The structural getInstance-update-digest order is established, but conformance also requires an allowed factory algorithm. The String parameter's producing value is not established. Further, the supplied raw CrySL source is a moving master-branch source and does not establish the exact detector-bundled rule revision.

### `The reported class is mapped to a declared artifact and resolved version for the reviewed project's analyzed build.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, DEP-001. The repository declares a firebase-crashlytics catalog module and uses it in a googleImplementation configuration, while the cached class is from firebase-crashlytics 20.1.1. However, the catalog declaration has no version expression, Gradle resolution was unavailable, the cached artifact explicitly is not version-exact, and repository version code 23 differs from the analyzed APK version code 22.

### `The digest value produced by the relevant current build remains internal to the process and has no persisted, network, protocol, identity, or security consumer.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, SRC-001. The cached method passes digest bytes to hexify and returns a String, but the supplied evidence does not establish callers, consumers of that return value, or consumers in the resolved artifact version used by the analyzed build.

### `A governed replacement algorithm is supported by the deployed Android runtime and configured provider set.` — unknown (the evidence does not decide)

Evidence IDs: WEB-005. The supplied materials contain no deployed runtime, provider, or security-provider configuration evidence. Oracle provider documentation is not evidence for the application's actual Android provider set.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Treat this as a third-party Firebase Crashlytics finding. First resolve the exact artifact/version and variant packaged in the analyzed build, then require an authoritative Firebase advisory, release note, or fix commit identifying a later non-defective version before changing the direct dependency declaration or the version-controlling platform/catalog entry. Do not force or constrain an independently selected transitive version. Any future upgrade must preserve consumers of the returned digest because SHA-1 and SHA-256 produce differently sized values.

- The cached firebase-crashlytics-20.1.1 artifact contains CommonUtils and two private hash overloads: hash(String, String) and hash(byte[], String).
- The repository directly declares firebase-crashlytics without a version expression in gradle/libs.versions.toml and references it from the app's googleImplementation configuration.
- The supplied primary CrySL source declares a specification for java.security.MessageDigest and constrains its factory algorithm parameter to SHA-256, SHA-384, or SHA-512.
- The evidence does not establish that the cached artifact is the artifact version present in the analyzed APK or that it is the exact version to which the detector finding applies.
- The evidence does not establish the runtime value of the String passed as the algorithm argument to the cached hash(byte[], String) method.
- SHA-1, SHA-256, SHA-384, and SHA-512 have documented different standard output sizes: 160, 256, 384, and 512 bits respectively.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLAIM-001, CLAIM-003, CLAIM-004, CLAIM-005, CLAIM-006, CLAIM-007

**Strategy:** Treat this as a third-party Firebase Crashlytics finding. First resolve the exact artifact/version and variant packaged in the analyzed build, then require an authoritative Firebase advisory, release note, or fix commit identifying a later non-defective version before changing the direct dependency declaration or the version-controlling platform/catalog entry. Do not force or constrain an independently selected transitive version. Any future upgrade must preserve consumers of the returned digest because SHA-1 and SHA-256 produce differently sized values.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — Documents `getInstance`, `update`, `digest`, `digest(byte[])` semantics, supported-required algorithms, and relevant API introduction versions.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Lists SHA-1, SHA-256, SHA-384, and SHA-512 message-digest algorithm names and their 160-, 256-, 384-, and 512-bit digest sizes.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — Declares `SPEC java.security.MessageDigest`, `getInstance(algorithm)` and `getInstance(algorithm, _)` events, and the constraint `algorithm in {"SHA-256", "SHA-384", "SHA-512"};`.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — Recommends transitioning away from SHA-1 and identifies SHA-2 or SHA-3 as alternatives.
- [official](https://docs.oracle.com/en/java/javase/26/security/oracle-providers.html) — Documents SHA-1, SHA-256, SHA-384, and SHA-512 among Oracle JDK 26 SUN-provider MessageDigest algorithms.
