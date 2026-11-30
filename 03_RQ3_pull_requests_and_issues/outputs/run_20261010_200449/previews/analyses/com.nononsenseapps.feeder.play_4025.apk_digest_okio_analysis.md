<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `digest$okio`

**Project:** `com.nononsenseapps.feeder.play_4025.apk`  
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

For the detector-reported cached Okio analysis path, MD5 is associated with the String argument flowing directly into java.security.MessageDigest.getInstance(String). MD5 is outside the verified MessageDigest CrySL algorithm allow-list. The bytecode establishes the governed factory/update/digest sequence, but it does not establish that cached okio-jvm:3.9.1 is the artifact resolved or shipped by this repository.

## Confirmed facts

- The supplied source for the reported target method is empty; the target source file path is also empty.
- Cached bytecode for com.squareup.okio:okio-jvm:3.9.1 contains okio.ByteString.digest$okio(String), which invokes java.security.MessageDigest.getInstance(String), then update(byte[], int, int), then digest(), and constructs a ByteString from the resulting byte array.
- The repository dependency catalog declares com.squareup.okio:okio with version expression 3.16.2.
- The examined cached Okio bytecode version, 3.9.1, differs from the repository's declared Okio version expression, 3.16.2.
- The supplied CrySL rule governs java.security.MessageDigest and requires an allowed factory algorithm together with its specified Get, update, and digest event ordering and range constraints.
- MD5 has a documented 128-bit output, whereas SHA-256, SHA-384, and SHA-512 have documented 256-, 384-, and 512-bit outputs, respectively.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which Okio artifact variant and exact version the application resolves and packages.
- Which algorithm values callers provide to ByteString.digest$okio at runtime.
- Whether the returned digest values are restricted to internal recomputation or reach persisted, network, protocol, identity, or security consumers.
- Whether the deployed runtime and configured provider support a candidate governed algorithm.
- Whether the exact detector rule revision is the supplied CrySL source, including the detector message's additional unhyphenated algorithm spellings.

## Predicate assessment

### `The algorithm supplied to java.security.MessageDigest.getInstance in the examined digest$okio method is one of SHA-256, SHA-384, or SHA-512.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-006. The cached method bytecode passes its String algorithm parameter directly to MessageDigest.getInstance, but no caller or value-flow evidence establishes the parameter's possible values.

### `A java.security.MessageDigest acquisition precedes the update and digest calls in the examined cached digest$okio method.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. The cached bytecode invokes MessageDigest.getInstance, stores the returned receiver, invokes update(byte[], int, int) on that receiver, and then invokes digest().

### `The MessageDigest update(byte[], int, int) input range in the examined cached digest$okio method satisfies the CrySL bounds requirements.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-006. The bytecode supplies the ByteString data field, offset 0, and size() result to update, but the supplied evidence does not establish the data-array length or prove that size() is positive and within that array's bounds.

### `The examined cached digest$okio invocation sequence conforms to the complete MessageDigest CrySL protocol and constraints.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-006. The bytecode establishes factory, update, and digest call order, but conformance also requires an allowed algorithm and applicable range predicates, neither of which is fully established.

### `The application resolves and packages the same Okio artifact version whose ByteString bytecode was examined.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, DEP-001. The repository declares Okio version 3.16.2, while the cached bytecode is from okio-jvm 3.9.1. No resolved dependency graph or packaged-artifact inventory was supplied.

### `The returned digest value is used only within an internal, recomputed in-process comparison path.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001. The cached method returns a new ByteString containing the computed digest, but no complete caller or downstream-consumer inventory establishes whether returned values are persisted, transmitted, used as keys, or otherwise externally consumed.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Classify this as a report in third-party Okio bytecode, not as an application-source change. Do not alter the declared Okio coordinate or force a transitive Okio version. A future dependency remediation would require: (1) an offline resolved/packaged dependency inventory identifying the owning Okio variant and version, (2) dependency context establishing whether it is direct or the parent through which it is reached, and (3) a primary or official Okio advisory, changelog, or fix commit identifying an affected version and a later fixed version. Any subsequently supported algorithm change must preserve the digest-value contract unless repository evidence establishes the policy's internal recomputed-discriminator conditions.

- The supplied source for the reported target method is empty; the target source file path is also empty.
- Cached bytecode for com.squareup.okio:okio-jvm:3.9.1 contains okio.ByteString.digest$okio(String), which invokes java.security.MessageDigest.getInstance(String), then update(byte[], int, int), then digest(), and constructs a ByteString from the resulting byte array.
- The repository dependency catalog declares com.squareup.okio:okio with version expression 3.16.2.
- The examined cached Okio bytecode version, 3.9.1, differs from the repository's declared Okio version expression, 3.16.2.
- The supplied CrySL rule governs java.security.MessageDigest and requires an allowed factory algorithm together with its specified Get, update, and digest event ordering and range constraints.
- The supplied evidence does not establish the algorithm values passed by application callers to the cached digest$okio method.
- The supplied evidence does not establish the purpose or downstream consumers of the digest value returned by digest$okio.
- MD5 has a documented 128-bit output, whereas SHA-256, SHA-384, and SHA-512 have documented 256-, 384-, and 512-bit outputs, respectively.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005, CLM-006, CLM-007, CLM-008

**Strategy:** Classify this as a report in third-party Okio bytecode, not as an application-source change. Do not alter the declared Okio coordinate or force a transitive Okio version. A future dependency remediation would require: (1) an offline resolved/packaged dependency inventory identifying the owning Okio variant and version, (2) dependency context establishing whether it is direct or the parent through which it is reached, and (3) a primary or official Okio advisory, changelog, or fix commit identifying an affected version and a later fixed version. Any subsequently supported algorithm change must preserve the digest-value contract unless repository evidence establishes the policy's internal recomputed-discriminator conditions.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; `getInstance` selects an algorithm; `digest(byte[])` performs a final update and completion.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html) — MD5 has a 128-bit output; SHA-256, SHA-384, and SHA-512 have 256-, 384-, and 512-bit outputs.
- [official](https://csrc.nist.gov/projects/hash-functions/nist-policy-on-hash-functions) — SHA-2 algorithms may be used for secure-hash applications, and SHA-256 is encouraged at minimum where interoperability is required.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Documents the Java SE 8 required `MessageDigest` algorithms referenced in the research evidence.
- [official](https://docs.oracle.com/en/java/javase/26/security/oracle-providers.html) — Lists algorithms available from Oracle JDK 26 providers, including the relevant `SUN` provider information.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — Declares `SPEC java.security.MessageDigest`, the matched event forms, the required event order, and the algorithm/bounds constraints.
