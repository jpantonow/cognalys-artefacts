<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `digest$okio`

**Project:** `org.openhab.habdroid_589.apk`  
**Class:** `okio.ByteString`  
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

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

The detector-reported path supplies MD5 to java.security.MessageDigest.getInstance(String), violating the MessageDigestSpec factory-algorithm constraint, which admits only SHA-256, SHA-384, or SHA-512. Cached Okio bytecode confirms that digest$okio forwards its String parameter to that factory, but does not identify the caller or prove that cached Okio 3.6.0 is the APK-packaged implementation.

## Confirmed facts

- The supplied cached artifact com.squareup.okio:okio-jvm:3.6.0 contains okio.ByteString.digest$okio(java.lang.String), which invokes MessageDigest.getInstance(String), update(byte[], int, int), and digest().
- The inspected cached method passes its String parameter to MessageDigest.getInstance(String), rather than a statically shown MD5 literal.
- The cited CrySL rule governs java.security.MessageDigest and requires the factory algorithm to be SHA-256, SHA-384, or SHA-512.
- The repository build version code is 594, while the analyzed APK version code recorded in dependency context is 589.
- No repository files calling a method of the reported name were found in the examined checkout.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which algorithm values reach okio.ByteString.digest$okio(String) in the analyzed application, including whether MD5 reaches its MessageDigest.getInstance call.
- Whether com.squareup.okio:okio-jvm:3.6.0 is the dependency variant resolved and packaged in the analyzed APK.
- Whether the digest result has persisted, transmitted, protocol, external-comparison, identity, or security consumers.
- Whether any candidate dependency version or replacement has official release or migration material applicable to the project.
- Whether the deployed Android runtime and provider configuration support any future selected algorithm.

## Predicate assessment

### `The inspected cached implementation acquires a java.security.MessageDigest through MessageDigest.getInstance(String).` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-007. The cached bytecode for okio.ByteString.digest$okio(java.lang.String) invokes java/security/MessageDigest.getInstance with descriptor (Ljava/lang/String;)Ljava/security/MessageDigest;. The cited CrySL rule governs java.security.MessageDigest.

### `The algorithm argument passed to the inspected MessageDigest.getInstance invocation is one of SHA-256, SHA-384, or SHA-512.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-007. The inspected invocation receives the digest$okio method's String parameter. The supplied bytecode does not establish that parameter's value, and the CrySL constraint admits only SHA-256, SHA-384, and SHA-512. The detector's MD5 report is informational only and is not used as evidence of the parameter value.

### `A MessageDigest acquisition precedes update(byte[], int, int) and digest() on the same local MessageDigest receiver in the inspected cached method.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-007. The bytecode stores the MessageDigest returned by getInstance in local 3, invokes update([BII) on local 3, then invokes digest() on that same local. This establishes the observed call order in the cached artifact.

### `The inspected update(byte[], int, int) call satisfies the CrySL input-range conditions length[input] >= offset + len, offset >= 0, and len > 0.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-007. The bytecode establishes offset 0, but it does not establish the relationship between the data-array length and size(), nor that size() is positive for every invocation. The ByteString implementation and values needed to settle these conditions were not supplied.

### `The inspected cached method has a fully conforming MessageDigestSpec path.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-007. The factory/update/digest order is established, but conformance also requires an allowed algorithm argument and satisfaction of the applicable update range conditions. Neither is established by the supplied evidence.

### `The inspected okio.ByteString implementation belongs to the dependency artifact resolved and packaged into the analyzed APK.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, DEP-001. A cached okio-jvm:3.6.0 artifact contains the inspected class and method, but no resolved dependency graph or packaged-artifact inventory was supplied. The repository build has version code 594 while the analyzed APK has version code 589, so repository-to-APK alignment is not established.

### `A selected dependency version or replacement is supported by official release or migration material.` — unknown (the evidence does not decide)

Evidence IDs: . No target dependency version or replacement is identified in the supplied evidence, and no official Okio release note or migration guide is supplied.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not upgrade or constrain Okio based on this finding. First resolve the dependency graph and packaged artifact inventory to identify the Okio coordinate/version actually in the analyzed APK and whether it is direct or which resolved parent brings it in. Then require a primary or official Okio advisory, changelog, or fix commit that identifies an affected version and a later fixed version. The cached metadata only suggests that Okio may arrive through com.squareup.okhttp3:okhttp:4.12.0; it is not resolved-graph evidence and must not be used to propose upgrading that carrier. If a supported parent or direct-dependency upgrade is later available, separately establish that digest-result consumers do not require the MD5-sized or MD5-derived representation.

- The supplied cached artifact com.squareup.okio:okio-jvm:3.6.0 contains okio.ByteString.digest$okio(java.lang.String), which invokes MessageDigest.getInstance(String), update(byte[], int, int), and digest().
- The inspected cached method passes its String parameter to MessageDigest.getInstance(String), rather than a statically shown MD5 literal.
- The cited CrySL rule governs java.security.MessageDigest and requires the factory algorithm to be SHA-256, SHA-384, or SHA-512.
- The repository build version code is 594, while the analyzed APK version code recorded in dependency context is 589.
- No repository files calling a method of the reported name were found in the examined checkout.
- The supplied repository extraction does not establish the value supplied as the digest$okio algorithm parameter at the inspected cached factory call.
- The supplied evidence does not establish that the cached okio-jvm:3.6.0 class is packaged in the analyzed APK.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005, CLM-006, CLM-007

**Strategy:** Do not upgrade or constrain Okio based on this finding. First resolve the dependency graph and packaged artifact inventory to identify the Okio coordinate/version actually in the analyzed APK and whether it is direct or which resolved parent brings it in. Then require a primary or official Okio advisory, changelog, or fix commit that identifies an affected version and a later fixed version. The cached metadata only suggests that Okio may arrive through com.squareup.okhttp3:okhttp:4.12.0; it is not resolved-graph evidence and must not be used to propose upgrading that carrier. If a supported parent or direct-dependency upgrade is later available, separately establish that digest-result consumers do not require the MD5-sized or MD5-derived representation.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest is acquired through getInstance, updated, and finalized through digest; digest(byte[]) performs a final update and completion; provider selection affects availability.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5, SHA-256, SHA-384, and SHA-512 are MessageDigest standard names; MD5 is 128 bits and SHA-2 choices have differing output lengths.
- [official](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-131Ar2.pdf) — SHA-256, SHA-384, and SHA-512 are within the SHA-2 family that NIST states is acceptable for all hash-function applications.
- [official](https://docs.oracle.com/javase/7/docs/api/java/security/MessageDigest.html) — Java SE 7 lists MD5, SHA-1, and SHA-256 as MessageDigest algorithms that every implementation must support.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Java SE 8 lists MD5, SHA-1, and SHA-256 as MessageDigest algorithms that every implementation must support.
- [official](https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/security/MessageDigest.html) — Java SE 11 lists MD5, SHA-1, and SHA-256 as MessageDigest algorithms that every implementation must support.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is declared for `java.security.MessageDigest`; its Get event models getInstance calls and its algorithm constraint is `algorithm in {"SHA-256", "SHA-384", "SHA-512"};`.
