<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `run`

**Project:** `com.tananaev.passportreader_22.apk`  
**Class:** `com.google.android.gms.internal.ads.zzazu`  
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

No source-level cause is confirmed. The finding reports an MD5 constraint failure, but the reported third-party method's source, call binding, algorithm expression, and exact artifact/version are absent; therefore neither a governed java.security.MessageDigest.getInstance call nor its MD5 argument can be established.

## Confirmed facts

- The supplied current CrySL specification is declared for java.security.MessageDigest and models getInstance, update, and digest events, with an algorithm constraint allowing SHA-256, SHA-384, and SHA-512.
- The supplied target-method evidence for run contains no source content or imports.
- The repository's google product flavor declares libs.play.services.ads through googleImplementation.
- The dependency analysis classifies com.google.android.gms.internal.ads.zzazu as an external dependency class, but does not establish its owning artifact or declared resolved version.
- The repository build has versionCode 23 while the analyzed APK is recorded with version code 22.
- The supplied current CrySL rule source does not itself establish the exact detector-bundled rule revision or explain the discrepancy between its hyphenated SHA-2 names and the finding's additional unhyphenated spellings.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which exact artifact and resolved version contain com.google.android.gms.internal.ads.zzazu?
- Does run invoke java.security.MessageDigest.getInstance, and if so, what algorithm argument reaches that factory call?
- Does the reported receiver satisfy the required CrySL call order and any range predicates?
- What data is hashed, where the resulting digest flows, and whether any persisted, transmitted, interoperability, identity, or security contract depends on its bytes or length?
- Does the supplied repository source correspond to the analyzed APK despite the recorded version-code mismatch?
- Which exact CrySL rule revision and algorithm-spelling policy did the reporting detector use?
- Which provider configuration is deployed and whether it supports any candidate governed algorithm?

## Predicate assessment

### `The reported run method contains a factory call resolved to java.security.MessageDigest.getInstance.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The supplied target-method evidence has empty source content and imports, so no receiver type, factory call, or call binding can be established.

### `The algorithm argument supplied to the reported governed MessageDigest factory call belongs to the applicable CrySL allow-list.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-005. The current primary CrySL source allows SHA-256, SHA-384, and SHA-512, but the target method source and its algorithm expression are not supplied. Therefore membership of the actual target argument cannot be determined.

### `The reported MessageDigest receiver follows the CrySL event order of Get followed by a permitted digest-computation branch.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-005. No target method body or receiver-specific call sequence is supplied.

### `The reported external class is mapped to one declared dependency artifact and its resolved version.` — unknown (the evidence does not decide)

Evidence IDs: DEP-001, SUP-002. The dependency analysis identifies the class as external and provides only ambiguous candidate relationships; no resolved dependency graph establishes the owning artifact or version. The app build declares an ads alias, but its coordinate and resolved version are not provided.

### `The repository source build version code matches the analyzed APK version code.` — violated (the requirement does not hold)

Evidence IDs: DEP-001. The dependency context records repository versionCode 23 and analyzed APK version code 22.

### `The reported digest result has no persisted, transmitted, protocol, identity, or security consumer.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The target method body, result use, and consumer inventory are not supplied. No conclusion about downstream consumers is possible.

### `A candidate replacement digest algorithm is supported by the deployed runtime provider configuration.` — unknown (the evidence does not decide)

Evidence IDs: WEB-001, WEB-002. Provider selection and runtime algorithm availability are deployment-dependent, and no deployed provider configuration or runtime reproduction is supplied.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The repository source build version code matches the analyzed APK version code.**
  The dependency context records repository versionCode 23 and analyzed APK version code 22.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not edit or upgrade any dependency from this packet. First establish source-to-APK provenance, the exact artifact and resolved version that own com.google.android.gms.internal.ads.zzazu, and an authoritative upstream advisory, changelog, or fix commit showing that the resolved version is defective and a later version is fixed. If that evidence supports a change, upgrade only the direct declared dependency version; do not force a transitive version or infer a parent upgrade from the ads alias alone.

- The supplied target-method evidence for run contains no source content or imports.
- The repository's google product flavor declares libs.play.services.ads through googleImplementation.
- The dependency analysis classifies com.google.android.gms.internal.ads.zzazu as an external dependency class, but does not establish its owning artifact or declared resolved version.
- The repository build has versionCode 23 while the analyzed APK is recorded with version code 22.
- The supplied current CrySL rule source does not itself establish the exact detector-bundled rule revision or explain the discrepancy between its hyphenated SHA-2 names and the finding's additional unhyphenated spellings.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-002, CLM-003, CLM-004, CLM-005, CLM-006

**Strategy:** Do not edit or upgrade any dependency from this packet. First establish source-to-APK provenance, the exact artifact and resolved version that own com.google.android.gms.internal.ads.zzazu, and an authoritative upstream advisory, changelog, or fix commit showing that the resolved version is defective and a later version is fixed. If that evidence supports a change, upgrade only the direct declared dependency version; do not force a transitive version or infer a parent upgrade from the ads alias alone.

## External sources

- [official](https://docs.oracle.com/en/java/javase/24/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; `digest()` finalizes and resets; `digest(byte[])` is a final update followed by finalization; `getInstance` is provider-based and can throw `NoSuchAlgorithmException`.
- [official](https://docs.oracle.com/en/java/javase/24/docs/specs/security/standard-names.html) — MD5 has a 128-bit output; SHA-256, SHA-384, and SHA-512 have 256-, 384-, and 512-bit outputs; current Java SE requirements list SHA-1 and SHA-256 as required message-digest algorithms.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — Applications should use standard algorithm names rather than provider aliases because provider aliases may not be consistent; standard names are case-insensitive.
- [official](https://docs.oracle.com/en/java/javase/12/docs/specs/security/standard-names.html) — Cryptanalysis has found weaknesses in MD5, and assessing whether an algorithm meets application security requirements is the application owner's responsibility.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The specification is declared as `SPEC java.security.MessageDigest`; it models the quoted `getInstance`, `update`, and `digest` events and constrains `algorithm` to `SHA-256`, `SHA-384`, or `SHA-512`, plus the quoted order and bounds predicates.
