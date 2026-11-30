<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `digest$okio`

**Project:** `org.wikipedia_50595.apk`  
**Class:** `okio.ByteString`  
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

The rendered diagnostic identifies MD5 as the algorithm at the governed MessageDigest factory constraint. Cached Okio bytecode establishes that digest$okio(String) directly supplies its algorithm parameter to MessageDigest.getInstance(String) [CLM-001], and the verified rule requires SHA-256, SHA-384, or SHA-512 [CLM-003]. This confirms the reported constraint for the detector’s cached third-party target, not that this application ships that artifact.

## Confirmed facts

- The cached `com.squareup.okio:okio-jvm:3.9.1` bytecode defines `okio.ByteString.digest$okio(String)` and directly invokes `java.security.MessageDigest.getInstance(String)`.
- The cached method obtains a MessageDigest, updates it with `ByteString.data` using offset zero and `ByteString.size()`, calls `digest()`, and wraps the returned bytes in a new `okio.ByteString`.
- The supplied CrySL source governs exactly `java.security.MessageDigest` and requires its factory algorithm to be one of `SHA-256`, `SHA-384`, or `SHA-512`.
- The examined repository scope contains no source caller of a method with the target method name, but this does not establish absence of callers in packaged or external dependency code.
- The cached bytecode alone does not establish that the analyzed APK ships this cached artifact version.
- Cached metadata confirms one declared dependency path from `androidx.datastore:datastore-preferences:1.2.1` to `com.squareup.okio:okio:3.9.1`, while the project dependency graph could not be resolved from the supplied build environment.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which Okio artifact and version the analyzed APK actually packages.
- Which values are supplied to the `algorithm` parameter at executable call sites, including callers outside the examined repository source.
- Whether the packaged method's `ByteString.size()` is always positive and no greater than the `data` array length.
- Whether the returned digest value is persisted, transmitted, used in a protocol or identity context, or compared against a value produced by another process or release.
- Which exact CrySL rule revision and detector resolution behavior produced the informational diagnostic.

## Predicate assessment

### `The cached `okio.ByteString.digest$okio(String)` factory algorithm argument belongs to the supplied CrySL allow-list of `SHA-256`, `SHA-384`, or `SHA-512`.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-004. The cached bytecode passes the method's `String algorithm` parameter directly to `java.security.MessageDigest.getInstance(String)`. No evidence establishes the values supplied for that parameter. The supplied detector report is informational only and cannot establish the argument value.

### `The cached method's MessageDigest call sequence places `getInstance` before `update(byte[], int, int)` and `digest()`.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-004. The cached bytecode invokes `MessageDigest.getInstance`, stores the resulting receiver, invokes `update` on that receiver, and subsequently invokes `digest()` on the same local receiver.

### `The cached method's `update(byte[], int, int)` offset is non-negative.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-004. The cached bytecode supplies literal `0` as the update offset.

### `The cached method's `update(byte[], int, int)` length is positive.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-004. The update length is obtained from `ByteString.size()`. The supplied bytecode does not establish that this value is positive for every invocation.

### `The cached method's `update(byte[], int, int)` input range is within the input array bounds.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-004. The update call uses the `data` field, offset zero, and `size()`. The supplied evidence does not establish the invariant between the `data` array length and `size()`.

### `The analyzed APK contains the cached `com.squareup.okio:okio-jvm:3.9.1` implementation of `okio.ByteString`.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, DEP-001. The bytecode is from a local Gradle cache, and its stated bound says the analyzed APK may ship a different version. The resolved dependency graph and packaged artifact inventory are unavailable.

### `The project resolves a dependency path that supplies the cached Okio version containing the examined method.` — unknown (the evidence does not decide)

Evidence IDs: DEP-001. Cached metadata confirms that the declared `androidx.datastore:datastore-preferences:1.2.1` has a metadata path to `com.squareup.okio:okio:3.9.1`, but Gradle resolution for this project was not obtained and the dependency graph is unavailable.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not alter Okio or propose a dependency upgrade from this finding. First establish the application’s resolved and packaged Okio coordinate/version, then obtain an authoritative Okio advisory, release note, or fix commit that identifies an affected version and a later fixed version. If such authority exists, change only the directly declared dependency version; if Okio is transitive, identify the resolved parent before proposing that parent’s upgrade. Cached metadata’s datastore-to-Okio path is insufficient to propose upgrading datastore.

- The cached `com.squareup.okio:okio-jvm:3.9.1` bytecode defines `okio.ByteString.digest$okio(String)` and directly invokes `java.security.MessageDigest.getInstance(String)`.
- The supplied CrySL source governs exactly `java.security.MessageDigest` and requires its factory algorithm to be one of `SHA-256`, `SHA-384`, or `SHA-512`.
- The cached bytecode alone does not establish that the analyzed APK ships this cached artifact version.
- Cached metadata confirms one declared dependency path from `androidx.datastore:datastore-preferences:1.2.1` to `com.squareup.okio:okio:3.9.1`, while the project dependency graph could not be resolved from the supplied build environment.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-003, CLM-005, CLM-006

**Strategy:** Do not alter Okio or propose a dependency upgrade from this finding. First establish the application’s resolved and packaged Okio coordinate/version, then obtain an authoritative Okio advisory, release note, or fix commit that identifies an affected version and a later fixed version. If such authority exists, change only the directly declared dependency version; if Okio is transitive, identify the resolved parent before proposing that parent’s upgrade. Cached metadata’s datastore-to-Okio path is insufficient to propose upgrading datastore.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — Official Java SE API documentation for `java.security.MessageDigest`.
- [official](https://docs.oracle.com/en/java/javase/22/security/java-cryptography-architecture-jca-reference-guide.html) — Oracle Java Cryptography Architecture Reference Guide.
- [official](https://docs.oracle.com/en/java/javase/20/docs/specs/security/standard-names.html) — Oracle Java Security Standard Algorithm Names documentation.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — CROSSINGTUD Crypto-API-Rules `MessageDigest.crysl` source.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Oracle Java SE 8 `MessageDigest` API documentation.
