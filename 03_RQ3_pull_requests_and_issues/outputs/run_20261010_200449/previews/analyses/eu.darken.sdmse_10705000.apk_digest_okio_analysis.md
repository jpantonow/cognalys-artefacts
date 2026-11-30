<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `digest$okio`

**Project:** `eu.darken.sdmse_10705000.apk`  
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

The detector reported that the `java.security.MessageDigest.getInstance` algorithm for the named Okio digest invocation is MD5, which violates the MessageDigest rule's SHA-2 algorithm-membership constraint. Cached Okio bytecode corroborates that `digest$okio(String)` forwards its String argument to `MessageDigest.getInstance`, but it does not establish that this cached implementation or version is the one the application resolves.

## Confirmed facts

- The cached com.squareup.okio:okio-jvm 3.6.0 ByteString.digest$okio(String) implementation obtains a java.security.MessageDigest from its algorithm parameter, updates it with the ByteString backing data over offset zero and size(), completes it with digest(), and returns a new ByteString from the resulting bytes.
- The verified current MessageDigest CrySL rule governs java.security.MessageDigest and requires the factory algorithm to be one of SHA-256, SHA-384, or SHA-512, with Get followed by either digest(byte[]) or one or more updates followed by a modeled digest operation.
- No repository call site for a method named okio.ByteString.digest$okio was found in the examined checkout.
- The supplied source contains utilities that serialize ByteString values as Base64 to Android Parcel strings and kotlinx.serialization string values, but it does not establish that these utilities consume a digest$okio result.
- The verified current CrySL source does not by itself establish the detector's additional non-hyphenated SHA-2 aliases or the exact rule revision used for this report.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which Okio artifact and version the reviewed application's build variant actually resolves and packages.
- Which value or values callers supply for digest$okio's algorithm parameter in the reviewed application.
- Whether the reported class/method corresponds to the cached artifact bytecode rather than another packaged Okio version.
- Whether ByteString.size() is always positive and bounded by the backing data array for the cached update call.
- Whether a digest$okio result reaches persistence, network, protocol, identity, security, or cross-process consumers.
- Which exact CrySL rule revision and scanner version generated the report and why its expected-value list includes non-hyphenated aliases.

## Predicate assessment

### `The cached implementation of okio.ByteString.digest$okio invokes java.security.MessageDigest.getInstance with its String method parameter as the algorithm argument.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. The cached bytecode loads local variable 1, the String parameter, immediately before the resolved MessageDigest.getInstance(String) invocation.

### `The algorithm argument passed by the reviewed application's reported digest invocation belongs to the verified CrySL rule's allowed set {"SHA-256", "SHA-384", "SHA-512"}.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-004. The cached method forwards a caller-provided String parameter to MessageDigest.getInstance, but no supplied source or resolved caller establishes that parameter's value for the application's shipped artifact. The verified current CrySL rule identifies the stated three allowed values.

### `The algorithm argument passed by the reviewed application's reported digest invocation is MD5.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001. MD5 appears only in informational detector output, which has no decision authority. The admissible bytecode evidence establishes only that the factory receives the method's String parameter, not its value.

### `In the cached okio-jvm artifact, a resolved MessageDigest Get event occurs before update(byte[], int, int) and digest() on the same local MessageDigest receiver.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-004. The bytecode stores the getInstance result in local variable 3, invokes update on that local, then invokes digest on the same local. This satisfies the observed Get–Update–Digest ordering in the cached artifact.

### `The offset supplied to the cached update(byte[], int, int) call is nonnegative.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. The bytecode pushes iconst_0 as the offset immediately before invoking update(byte[], int, int).

### `The length supplied to the cached update(byte[], int, int) call is positive and does not exceed the input array length after the offset.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001. The length is returned by ByteString.size(), while the supplied evidence does not establish the relationship between size() and the backing data array or whether size() is positive for each invocation.

### `The reviewed application resolves and ships com.squareup.okio:okio-jvm version 3.6.0 containing the cached digest$okio implementation.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, DEP-001. The artifact cache contains okio-jvm 3.6.0, but its requested-version confirmation is false and the dependency graph could not be resolved. Cached Coil metadata traces an unconfirmed path through cached Coil 2.5.0 rather than the repository's declared Coil 2.7.0.

### `The return value of the reported digest invocation remains solely an internal in-process recomputed discriminator and has no persistence, network, protocol, identity, or security consumer.` — unknown (the evidence does not decide)

Evidence IDs: SUP-002, SUP-003, SUP-007. No repository caller of digest$okio was found, but the target source, resolved dependency graph, packaged artifact, and a return-value consumer inventory are incomplete. Generic ByteString serialization utilities do not establish that they receive this method's return value.

### `The CrySL rule revision used by the detector has an algorithm allow-list represented by the verified current rule source.` — unknown (the evidence does not decide)

Evidence IDs: WEB-004. The verified current rule allows the three hyphenated SHA-2 literals, whereas the detector report's expected values also include non-hyphenated aliases. The detector's bundled rule revision and scanner provenance were not supplied.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** First resolve the application's offline dependency graph and packaged artifact to identify whether it ships `com.squareup.okio:okio-jvm`, its selected version, and the declaring direct dependency or parent through which it is reached. Then obtain an authoritative Okio advisory, release note, or fix commit that identifies an affected version and a later fixed version. If supported, edit the declared direct dependency version; if Okio is transitive, propose upgrading its resolved parent rather than forcing an Okio version constraint. Before publishing any algorithm-changing update, determine whether digest values cross persistence, process, release, protocol, identity, or network boundaries.

- The cached com.squareup.okio:okio-jvm 3.6.0 ByteString.digest$okio(String) implementation obtains a java.security.MessageDigest from its algorithm parameter, updates it with the ByteString backing data over offset zero and size(), completes it with digest(), and returns a new ByteString from the resulting bytes.
- The verified current MessageDigest CrySL rule governs java.security.MessageDigest and requires the factory algorithm to be one of SHA-256, SHA-384, or SHA-512, with Get followed by either digest(byte[]) or one or more updates followed by a modeled digest operation.
- The supplied repository evidence does not establish that the reviewed application resolves or packages the cached okio-jvm 3.6.0 artifact.
- The exact algorithm value supplied to the cached digest$okio method for the reviewed application's reported invocation is not established by admissible evidence.
- The verified current CrySL source does not by itself establish the detector's additional non-hyphenated SHA-2 aliases or the exact rule revision used for this report.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-006, CLM-007

**Strategy:** First resolve the application's offline dependency graph and packaged artifact to identify whether it ships `com.squareup.okio:okio-jvm`, its selected version, and the declaring direct dependency or parent through which it is reached. Then obtain an authoritative Okio advisory, release note, or fix commit that identifies an affected version and a later fixed version. If supported, edit the declared direct dependency version; if Okio is transitive, propose upgrading its resolved parent rather than forcing an Okio version constraint. Before publishing any algorithm-changing update, determine whether digest values cross persistence, process, release, protocol, identity, or network boundaries.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest is the JCA message-digest API; digest(byte[]) performs a final update followed by completion; provider lookup may throw NoSuchAlgorithmException; the API returns byte arrays and does not define application persistence or protocol formats.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5, SHA-256, SHA-384, and SHA-512 are standard MessageDigest algorithm names; standard algorithm names are case-insensitive.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Java SE 8 lists MD5, SHA-1, and SHA-256 among required MessageDigest implementations.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule declares `SPEC java.security.MessageDigest`; matches the quoted getInstance, update, and digest event shapes; and evaluates the quoted SHA-256/SHA-384/SHA-512 algorithm constraint plus length and ordering constraints.
- [official](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-131Ar2.pdf) — SHA-256, SHA-384, and SHA-512 are acceptable for all hash-function applications.
- [primary](https://www.rfc-editor.org/rfc/rfc1321.html) — MD5 produces a 128-bit message digest.
- [official](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.180-4.pdf) — SHA-256, SHA-384, and SHA-512 produce 256-, 384-, and 512-bit outputs, respectively.
