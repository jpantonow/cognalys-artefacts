<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `getCertificateFingerprint`

**Project:** `com.smartpack.packagemanager_79.apk`  
**Class:** `com.apk.axml.APKParser`  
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

The detector-associated MessageDigest factory algorithm is reported as MD5, which is outside the rendered and verified SHA-256/SHA-384/SHA-512 allow-list.

## Confirmed facts

- The app module declares implementation libs.axml, and the version catalog maps that alias to com.github.apk-editor:aXML with version expression 51db0eecad.
- The supplied repository dependency analysis records imports of com.apk.axml.APKParser in several application source files.
- The supplied target-method evidence does not contain the body, imports, or file path for getCertificateFingerprint.
- The cited current CrySL rule governs java.security.MessageDigest and constrains its factory algorithm argument to SHA-256, SHA-384, or SHA-512.

## Unsupported hypotheses

- The declared aXML coordinate is a likely candidate for the reported external class, but the supplied evidence does not establish exact artifact ownership of com.apk.axml.APKParser.

## Missing evidence

- Which resolved artifact and version supply com.apk.axml.APKParser?
- Does getCertificateFingerprint invoke java.security.MessageDigest.getInstance, and if so, which overload and algorithm expression does it use?
- Does the reported method conform to the applicable receiver-specific CrySL event sequence and range predicates?
- What bytes are digested, and where does the resulting value flow?
- Do persisted records, fingerprints, protocol fields, cache keys, or external comparisons depend on the existing digest output?
- Is there official release or migration documentation for the artifact that actually supplies APKParser?

## Predicate assessment

### `The reported factory call in com.apk.axml.APKParser.getCertificateFingerprint resolves to java.security.MessageDigest.getInstance.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-005. The supplied target-method record has no source path, imports, or method content, so it cannot establish the receiver type or factory overload.

### `The algorithm argument at the relevant java.security.MessageDigest factory call belongs to the applicable CrySL allow-list.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-005. The current primary CrySL source allows SHA-256, SHA-384, and SHA-512, but the target method body and its algorithm expression are not supplied.

### `The receiver-specific MessageDigest event sequence conforms to the CrySL protocol.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-005. No target-method body or resolved receiver-specific Get, Update, or Digest events are supplied.

### `The declared dependency artifact that supplies com.apk.axml.APKParser is identified.` — unknown (the evidence does not decide)

Evidence IDs: DEP-001, SUP-002, SUP-006. The repository declares com.github.apk-editor:aXML and repository analysis identifies it as a likely candidate, but the supplied material does not include resolved artifact metadata or dependency source establishing that this artifact supplies the reported class.

### `The digest value produced by getCertificateFingerprint has no persisted, transmitted, external-comparison, identity, or security-sensitive consumer.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The target method body and a consumer/format contract are not supplied, so the digest-result flow cannot be classified.

### `Compatibility requirements for existing values derived by getCertificateFingerprint are accounted for.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-001. A digest-algorithm change can alter output values and output width, while the supplied evidence contains no persisted-data, wire-format, fingerprint, or external-comparison contract for this method.

### `The application directly declares the aXML dependency through its version catalog.` — confirmed (the requirement holds)

Evidence IDs: SUP-002, SUP-006. app/build.gradle declares implementation libs.axml, and the version catalog maps that alias to com.github.apk-editor:aXML with version expression 51db0eecad.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not change the declared aXML candidate or substitute SHA-256 until the resolved artifact that owns APKParser, its source, and the digest-result contract are established. The conditional case policy permits SHA-256 only after its internal-recomputed-discriminator conditions are evidenced; it cannot authorize a change to an unknown fingerprint or externally consumed representation.

- The app module declares implementation libs.axml, and the version catalog maps that alias to com.github.apk-editor:aXML with version expression 51db0eecad.
- The supplied target-method evidence does not contain the body, imports, or file path for getCertificateFingerprint.
- The cited current CrySL rule governs java.security.MessageDigest and constrains its factory algorithm argument to SHA-256, SHA-384, or SHA-512.
- The declared aXML coordinate is a likely candidate for the reported external class, but the supplied evidence does not establish exact artifact ownership of com.apk.axml.APKParser.
- Whether the reported method invokes java.security.MessageDigest, selects any particular algorithm, or produces a digest whose value is externally compatible cannot be determined from the supplied target source.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-003, CLM-004, CLM-005, CLM-006

**Strategy:** Do not change the declared aXML candidate or substitute SHA-256 until the resolved artifact that owns APKParser, its source, and the digest-result contract are established. The conditional case policy permits SHA-256 only after its internal-recomputed-discriminator conditions are evidenced; it cannot authorize a change to an unknown fingerprint or externally consumed representation.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; `digest(byte[])` performs final input processing; completion resets the object; implementations are acquired via `getInstance`.
- [official](https://docs.oracle.com/javase/8/docs/technotes/guides/security/crypto/CryptoSpec.html) — Applications should use standard algorithm names rather than aliases because aliases need not be consistently implemented by providers; algorithm names are case-insensitive.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — `MD5` and SHA-family names are recognized `MessageDigest` standard names.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Java SE 8 requires support for MD5, SHA-1, and SHA-256.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule declares `SPEC java.security.MessageDigest`, factory and digest/update event shapes, and the literal SHA-256/SHA-384/SHA-512 allow-list with offset/length constraints.
- [official](https://www.rfc-editor.org/rfc/rfc6151.html) — MD5 is no longer acceptable where collision resistance is required; checksum and other use contexts require separate consideration.
