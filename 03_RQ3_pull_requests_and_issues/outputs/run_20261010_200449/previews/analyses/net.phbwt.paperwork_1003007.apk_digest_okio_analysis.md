<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `digest$okio`

**Project:** `net.phbwt.paperwork_1003007.apk`  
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

The rendered finding identifies MD5 as the algorithm associated with a java.security.MessageDigest factory call in the analyzed external target. MD5 violates the verified MessageDigestSpec algorithm-membership constraint. The violation is confirmed for the detector-reported target, but the supplied evidence does not establish that this checkout resolves or packages that external implementation. [WEB-004, CLM-005]

## Confirmed facts

- The supplied cached bytecode for okio.ByteString.digest$okio(String) invokes java.security.MessageDigest.getInstance(String), then update(byte[], int, int), then digest().
- In the cached bytecode, the MessageDigest factory algorithm is supplied by the digest$okio(String) parameter rather than by a literal within the displayed method body.
- The supplied evidence does not establish the algorithm value passed by a caller to the cached digest$okio(String) implementation.
- The published CrySL source governs java.security.MessageDigest and requires its captured algorithm argument to be one of SHA-256, SHA-384, or SHA-512.
- The project dependency graph was unavailable, so the cached artifact does not establish the project's resolved Okio coordinate or version.
- The supplied evidence does not establish the application purpose, persistence, transmission, or external compatibility contract of digest values produced by the reported method.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which Okio coordinate and exact version are resolved and packaged by this project?
- Does the packaged implementation of okio.ByteString.digest$okio(String) match the supplied cached okio-jvm 3.9.1 bytecode?
- What values can reach the digest$okio(String) algorithm parameter on relevant execution paths?
- Does any relevant execution pass MD5 to MessageDigest.getInstance?
- Can the update length be zero, and does the input array length always cover the supplied size() value?
- How are returned digest values consumed, including any persisted, transmitted, protocol, identifier, cache-key, or cross-release use?
- Which runtime and MessageDigest providers are deployed, and which governed algorithm names they support?
- Does the reporting detector use the same CrySL revision as the cited published source?

## Predicate assessment

### `The reviewed project's resolved and packaged artifact provides the reported okio.ByteString.digest$okio(String) implementation.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, DEP-001. The supplied bytecode is a cached okio-jvm 3.9.1 artifact, but its requested version is unconfirmed and the dependency graph and packaged-class inventory are unavailable. It therefore does not establish the artifact actually resolved or packaged by this project.

### `The cached okio.ByteString.digest$okio(String) method acquires a java.security.MessageDigest through MessageDigest.getInstance(String).` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. The cached artifact's disassembly invokes java/security/MessageDigest.getInstance with descriptor (Ljava/lang/String;)Ljava/security/MessageDigest;.

### `The cached method's MessageDigest factory algorithm argument satisfies the governed allow-list.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, SUP-001, WEB-004. The bytecode passes the digest$okio method parameter to MessageDigest.getInstance, and no producing value or caller value is supplied. Thus the actual algorithm value, including whether it is MD5, is not established from admissible evidence.

### `The cached method executes the modeled MessageDigest event order of acquisition, update, and digest on the same stored digest receiver.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-004. The disassembly stores the MessageDigest factory result in local 3, calls update(byte[], int, int) on local 3, and subsequently calls digest() on local 3. The published CrySL order permits Get followed by one or more Update events and Digest.

### `The cached update(byte[], 0, size()) invocation satisfies all modeled range predicates.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-004. The bytecode establishes offset 0 and passes the ByteString data field and size() result, but it does not establish that the data length is at least size() or that size() is greater than zero. The published rule requires sufficient input length, nonnegative offset, and positive length.

### `The governed MessageDigest specification applies to java.security.MessageDigest factory, update, and digest calls.` — confirmed (the requirement holds)

Evidence IDs: WEB-004. The primary CrySL source identifies its governed type as java.security.MessageDigest and models getInstance, update, and digest forms.

### `A declared artifact and resolved version can be mapped to the reported external class for this project.` — unknown (the evidence does not decide)

Evidence IDs: DEP-001, BYTE-001. No resolved dependency graph is supplied. Cached metadata identifies possible transitive Okio carriers, but each such relationship is explicitly unconfirmed because cached versions differ from declared versions or the declared version is unresolved.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Classify this as a reported constraint violation in third-party Okio code, not as a repository patch candidate. First obtain the offline-resolved dependency graph or packaged-class inventory to identify the actual owning Okio coordinate and version. Then require an authoritative Okio advisory, release note, or fix commit that identifies an affected version and a later non-affected version before proposing a dependency change. If such support is later found, edit a directly declared Okio version only when it is direct; if transitive, propose upgrading the identified parent dependency rather than forcing an Okio version.

- The supplied evidence does not establish the algorithm value passed by a caller to the cached digest$okio(String) implementation.
- The published CrySL source governs java.security.MessageDigest and requires its captured algorithm argument to be one of SHA-256, SHA-384, or SHA-512.
- The project dependency graph was unavailable, so the cached artifact does not establish the project's resolved Okio coordinate or version.
- The supplied evidence does not establish the application purpose, persistence, transmission, or external compatibility contract of digest values produced by the reported method.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-003, CLM-004, CLM-005, CLM-006

**Strategy:** Classify this as a reported constraint violation in third-party Okio code, not as a repository patch candidate. First obtain the offline-resolved dependency graph or packaged-class inventory to identify the actual owning Okio coordinate and version. Then require an authoritative Okio advisory, release note, or fix commit that identifies an affected version and a later non-affected version before proposing a dependency change. If such support is later found, edit a directly declared Okio version only when it is direct; if transitive, propose upgrading the identified parent dependency rather than forcing an Okio version.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest is the JCA message-digest API; getInstance selects an implementation, update supplies input, digest completes and resets, and digest(byte[]) is a final update followed by completion.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5, SHA-256, SHA-384, and SHA-512 have documented output lengths of 128, 256, 384, and 512 bits respectively; standard algorithm-name and platform-support information is release-specific.
- [official](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-131Ar2.pdf) — SHA-2, including SHA-256, SHA-384, and SHA-512, is acceptable for hash-function applications.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The specification is for java.security.MessageDigest; it models getInstance, update, and digest event forms and requires `algorithm in {"SHA-256", "SHA-384", "SHA-512"};`.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Oracle documents provider-specific MessageDigest algorithm support for its SUN provider, including MD5 and SHA-2 algorithms.
