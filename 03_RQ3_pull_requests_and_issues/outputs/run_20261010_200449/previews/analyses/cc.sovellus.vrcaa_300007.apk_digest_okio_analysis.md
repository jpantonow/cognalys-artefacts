<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `digest$okio`

**Project:** `cc.sovellus.vrcaa_300007.apk`  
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

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA-1

## Confirmed cause

The detector reported the constraint predicate as violated: SHA-1 was associated with the algorithm argument of a governed MessageDigest.getInstance call in okio.ByteString.digest$okio. SHA-1 is outside the verified rule allow-list. This confirms the reported rule condition, while the concrete application artifact/version and call/consumer context remain unresolved.

## Confirmed facts

- The supplied CrySL specification is scoped to java.security.MessageDigest and requires the captured algorithm parameter of getInstance to be SHA-256, SHA-384, or SHA-512.
- The cached okio-jvm-3.6.0 ByteString.digest$okio(String) implementation invokes java.security.MessageDigest.getInstance(String), then update(byte[], int, int), then digest().
- In the examined cached ByteString implementation, the getInstance algorithm argument is supplied by the digest$okio String parameter rather than a literal embedded in the displayed method body.
- The supplied evidence does not establish the algorithm value passed to digest$okio by this application's callers.
- The repository declares okhttp version 5.3.2, but the only supplied cached metadata suggesting an Okio relationship was read from okhttp 4.12.0 and is explicitly not confirmed for the declared version.
- The resolved dependency graph and the correspondence of the cached Okio artifact to the deployed application are unresolved.
- The supplied evidence does not establish the purpose or downstream consumers of the digest returned by digest$okio.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which exact Okio artifact and version the application's relevant build variant resolves and packages.
- Which concrete String values application callers pass to ByteString.digest$okio.
- Whether the cached okio-jvm-3.6.0 ByteString class corresponds to the analyzed APK and reported source location.
- Whether ByteString.size() is always positive and within the backing data array length at the examined update call.
- How the returned ByteString digest is consumed, including any persistence, transmission, protocol, interoperability, identity, or security use.
- Which deployed runtime and provider set serve the MessageDigest.getInstance call.
- Which exact CrySL rule revision and detector alias/type-resolution behavior generated the report.

## Predicate assessment

### `The MessageDigestSpec governs calls on receivers of type java.security.MessageDigest.` — confirmed (the requirement holds)

Evidence IDs: WEB-005. The cited CrySL source declares the governed receiver type as java.security.MessageDigest.

### `The algorithm supplied to a governed MessageDigest.getInstance call belongs to the CrySL allow-list {SHA-256, SHA-384, SHA-512}.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-005. The CrySL rule defines this positive membership requirement. The cached ByteString bytecode passes the digest$okio method parameter to MessageDigest.getInstance, but no supplied caller or concrete parameter value establishes the value passed in the reviewed application.

### `A governed MessageDigest acquisition occurs before the MessageDigest update and digest operations in the examined digest$okio bytecode.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. The cached bytecode invokes MessageDigest.getInstance, stores its result, invokes update(byte[], int, int) on that stored receiver, and then invokes digest() on the same stored receiver.

### `The update(byte[], int, int) invocation satisfies the CrySL range and positive-length predicates.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-005. The bytecode supplies offset 0 and length ByteString.size(), but it does not establish that the backing data length is at least size() or that size() is greater than zero for every invocation.

### `The deployed application resolves okio.ByteString from com.squareup.okio:okio-jvm version 3.6.0.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, DEP-001. A cached okio-jvm-3.6.0 artifact contains the examined ByteString bytecode, but the evidence explicitly states that this version is not exact for the project and the resolved dependency graph is unavailable.

### `The digest output from the examined digest$okio implementation has no persisted, transmitted, protocol, identity, or security-sensitive consumer.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001. The supplied bytecode establishes only construction and return of a ByteString digest. It does not provide resolved callers or downstream consumer evidence.

### `The application runtime and selected provider support any governed replacement algorithm required by the CrySL allow-list.` — unknown (the evidence does not decide)

Evidence IDs: WEB-002, WEB-003. No deployed runtime, provider set, or resolved artifact/runtime configuration is supplied. The Java API sources do not establish availability for the unspecified Android/runtime environment.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Classify this as a finding reported in third-party Okio code, not as an application source edit. Do not propose an Okio upgrade, a forced transitive version, or a carrier upgrade until the relevant build variant resolves the owning Okio coordinate/version and an authoritative Okio advisory, changelog, or fix commit identifies that version as affected and a later version as fixed. If that evidence later supports remediation, edit the directly declared dependency version only when Okio is direct; if it is transitive, upgrade the resolved parent rather than constraining Okio independently.

- The supplied CrySL specification is scoped to java.security.MessageDigest and requires the captured algorithm parameter of getInstance to be SHA-256, SHA-384, or SHA-512.
- The cached okio-jvm-3.6.0 ByteString.digest$okio(String) implementation invokes java.security.MessageDigest.getInstance(String), then update(byte[], int, int), then digest().
- In the examined cached ByteString implementation, the getInstance algorithm argument is supplied by the digest$okio String parameter rather than a literal embedded in the displayed method body.
- The supplied evidence does not establish the algorithm value passed to digest$okio by this application's callers.
- The repository declares okhttp version 5.3.2, but the only supplied cached metadata suggesting an Okio relationship was read from okhttp 4.12.0 and is explicitly not confirmed for the declared version.
- The resolved dependency graph and the correspondence of the cached Okio artifact to the deployed application are unresolved.
- The supplied evidence does not establish the purpose or downstream consumers of the digest returned by digest$okio.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005, CLM-006, CLM-007

**Strategy:** Classify this as a finding reported in third-party Okio code, not as an application source edit. Do not propose an Okio upgrade, a forced transitive version, or a carrier upgrade until the relevant build variant resolves the owning Okio coordinate/version and an authoritative Okio advisory, changelog, or fix commit identifies that version as affected and a later version as fixed. If that evidence later supports remediation, edit the directly declared dependency version only when Okio is direct; if it is transitive, upgrade the resolved parent rather than constraining Okio independently.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — Primary official Java API documentation for the governed API.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Official Java security specification for names and portability requirements.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Official Oracle provider documentation.
- [official](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-131Ar2.pdf) — NIST guidance states the conditions under which SHA-1 is disallowed, legacy, or acceptable, and that SHA-2 is acceptable for all hash-function applications.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — Primary source for the quoted `MessageDigest` CrySL matching and constraint clauses.
