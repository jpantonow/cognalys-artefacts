<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `calculateChildType`

**Project:** `com.vrem.wifianalyzer_71.apk`  
**Class:** `com.vrem.wifianalyzer.wifi.accesspoint.AccessPointsAdapterData`  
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
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

MessageDigest.getInstance receives the literal MD5, outside the reported algorithm allow-list; the runtime measurement also recorded MD5 (C1, C2).

## Confirmed facts

- The reported source requests MD5 from java.security.MessageDigest, violating the verified rule's algorithm allow-list.
- The runtime detector measured MD5 at the governed call in 99 clean-emulator runs.
- The immediate use is a package-name-derived runtime discriminator against fixed Int constants, rather than a comparison against another value recomputed by the same method.
- The build declares the base application ID and a debug suffix, but the supplied evidence does not establish which discriminator branches those package names take.
- The existing adapter-data test verifies that configuration.size is assigned but does not assert the selected size.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which package names and digest derivations, if any, do TYPE1, TYPE2 and TYPE3 represent?
- For supported application variants, which fixed comparisons match before and after a different digest derivation?
- How is configuration.size subsequently used, and does that use impose a compatibility or security contract?
- Which exact CrySL revision produced the detector report?

## Predicate assessment

### `The MessageDigest factory algorithm is one of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The factory call passes the literal MD5, which is outside the verified rule's allow-list. The runtime measurement also recorded MD5 at this call.

### `On the normal computation path, acquisition is followed by an update and then a no-argument digest on the same MessageDigest instance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. Kotlin's with block uses the acquired MessageDigest as receiver for update(byte[]) and digest(), in that order. This establishes the source sequence, not satisfaction of the separate algorithm constraint or completion in the measured runs.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not substitute SHA-256 until the fixed constants’ package-to-type mapping is established. Any eventual change must preserve that mapping in both the adapter and the independently derived GraphWrapper value.

- The reported source requests MD5 from java.security.MessageDigest, violating the verified rule's algorithm allow-list.
- The runtime detector measured MD5 at the governed call in 99 clean-emulator runs.
- The immediate use is a package-name-derived runtime discriminator against fixed Int constants, rather than a comparison against another value recomputed by the same method.
- The build declares the base application ID and a debug suffix, but the supplied evidence does not establish which discriminator branches those package names take.
- The existing adapter-data test verifies that configuration.size is assigned but does not assert the selected size.
- A security impact or exploit from this digest use is not established by the supplied evidence.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C3, C4, C5, C6

**Strategy:** Do not substitute SHA-256 until the fixed constants’ package-to-type mapping is established. Any eventual change must preserve that mapping in both the adapter and the independently derived GraphWrapper value.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest performs digest computations using an algorithm selected at acquisition.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Java 8 requires MD5, SHA-1 and SHA-256 MessageDigest implementations.
- [official](https://docs.oracle.com/en/java/javase/14/docs/api/java.base/java/security/MessageDigest.html) — Java 14 requires SHA-1 and SHA-256 MessageDigest implementations.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5 is a recognized algorithm name, and MD5 and SHA-256 have different digest lengths.
- [official](https://docs.oracle.com/en/java/javase/17/security/java-cryptography-architecture-jca-reference-guide.html) — Standard algorithm names are preferable to provider-specific names.
- [primary](https://www.rfc-editor.org/info/rfc6151/) — MD5 is unacceptable where collision resistance is required.
- [official](https://csrc.nist.gov/projects/hash-functions/nist-policy-on-hash-functions) — SHA-2 is permitted for applications requiring secure hashes.
- [primary](https://www.rfc-editor.org/info/rfc9530/) — HTTP digest fields support algorithm-labelled digests, preferences and multiple digests.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The declared MessageDigest Get event matches one- or two-argument getInstance forms and constrains algorithm to the three literal SHA-2 names.
