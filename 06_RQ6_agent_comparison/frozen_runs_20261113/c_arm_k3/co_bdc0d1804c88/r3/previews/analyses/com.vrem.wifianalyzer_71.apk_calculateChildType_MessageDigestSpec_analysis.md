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
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

calculateChildType passes the literal MD5 to java.security.MessageDigest.getInstance, outside the detector’s accepted algorithm list. The subsequent update-before-digest sequence is separately supported by the source. [C1, C2, SRC-001, SPEC-001, RUN-001]

## Confirmed facts

- The reported factory call resolves through the explicit import to java.security.MessageDigest and uses the literal MD5.
- MD5 reached the governed call in each of 99 measured application runs.
- The digest-derived value acts as a runtime size discriminator against fixed internal constants in the supplied flow.
- The supplied evidence does not establish a security use or security impact for this digest.
- The release application ID and debug suffix are declared as com.vrem.wifianalyzer and .BETA, respectively.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which package names, if any, are intended to match each fixed TYPE constant, and what classifications do the supported variants receive?
- How is configuration.size consumed after assignment, and are its resulting classifications subject to a compatibility contract?
- Whether changing the digest algorithm would preserve the fixed-constant comparisons and the behavior shared with GraphWrapper is not established.
- The exact CrySL revision bundled with the reporting detector and the deployed provider behavior are not established.

## Predicate assessment

### `The MessageDigest factory algorithm is SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source passes the literal "MD5" to java.security.MessageDigest.getInstance, and the runtime measurement records MD5 at that call.

### `After successful acquisition, the MessageDigest receives an update before its no-argument digest call.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The Kotlin with block uses the acquired MessageDigest as its receiver, calls update with the package-name bytes, and then calls digest(). This assesses the sequence separately from the violated algorithm constraint.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not replace MD5 in isolation. First establish the intended package-name classifications represented by the fixed constants and their shared use in GraphWrapper.

- The reported factory call resolves through the explicit import to java.security.MessageDigest and uses the literal MD5.
- MD5 reached the governed call in each of 99 measured application runs.
- The digest-derived value acts as a runtime size discriminator against fixed internal constants in the supplied flow.
- The supplied evidence does not establish a security use or security impact for this digest.
- The release application ID and debug suffix are declared as com.vrem.wifianalyzer and .BETA, respectively.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C3, C4, C5

**Strategy:** Do not replace MD5 in isolation. First establish the intended package-name classifications represented by the fixed constants and their shared use in GraphWrapper.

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
