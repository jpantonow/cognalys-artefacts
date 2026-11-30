<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `digest$okio`

**Project:** `com.zfdang.zsmth_android.debug_1031.apk`  
**Class:** `okio.ByteString`  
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

the observed call sequence is not one MessageDigestSpec accepts, after a creation the specification refused

## Confirmed cause

No source-level cause for the reported order violation is confirmed. The analyzed bytecode shows one java.security.MessageDigest receiver obtained by getInstance, updated, and completed by digest, but the algorithm and update-array predicates required by the modeled Get/Update events are unresolved.

## Confirmed facts

- The analyzed APK contains okio.ByteString.digest$okio(String), whose untruncated bytecode invokes java.security.MessageDigest.getInstance(String), update(byte[], int, int), and digest().
- The bytecode's visible MessageDigest calls have the supplied CrySL order shape Get followed by Update+ and Digest.
- The supplied repository target-source entry for digest$okio contains no source path, content, or imports.
- The exact algorithm value reaching MessageDigest.getInstance cannot be determined from the supplied bytecode trace.
- The supplied primary CrySL rule governs java.security.MessageDigest and includes the algorithm allow-list SHA-256, SHA-384, and SHA-512 plus selected update-range predicates.
- The dependency evidence presents com.squareup.okio:okio:3.6.0 and com.squareup.okio:okio-jvm:3.6.0 as ambiguous candidate owners of okio.ByteString.

## Unsupported hypotheses

- The analyzed APK's digest output is wrapped in a new ByteString before digest$okio returns, but the supplied evidence does not establish subsequent consumers or compatibility contracts for that returned value.

## Missing evidence

- Which of the ambiguous Okio artifacts, if either, owns the packaged okio.ByteString implementation and what exact version was packaged.
- What values can reach the digest$okio algorithm parameter at its callers and whether each value satisfies the supplied CrySL allow-list.
- Whether ByteString.size() is always positive and bounded by ByteString.data.length for the observed update overload.
- Whether the immutable CrySL revision and detector semantics used for the reported diagnostic match the supplied current primary rule source.
- Whether the reviewed repository configuration produced the analyzed APK.
- Whether the returned ByteString digest value has persisted, transmitted, cross-release, or external-consumer compatibility requirements.

## Predicate assessment

### `The visible MessageDigest call chain in the shipped digest$okio bytecode follows the supplied CrySL order branch of acquisition, one or more updates, and completion by digest on the same receiver.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-004. The untruncated method disassembly invokes MessageDigest.getInstance(String), stores its result in v0, invokes update(byte[], 0, size()) on v0, then invokes digest() on v0. This has the call ordering shape Get, Update+, Digest required by the supplied CrySL order expression.

### `The algorithm argument passed to the MessageDigest.getInstance(String) invocation is one of SHA-256, SHA-384, or SHA-512.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-004. The bytecode passes register v6 to getInstance, but the supplied bytecode explicitly records that the argument origin was not determined in the traced window. No source or caller/value-flow evidence establishes its possible values.

### `The update(byte[], 0, size()) invocation satisfies the supplied CrySL input-range and positive-length predicates.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-004. The offset literal is 0, but the supplied evidence does not establish the relationship between ByteString.data length and ByteString.size(), nor establish that size() is positive. Those facts are needed for length[data] >= 0 + size() and size() > 0.

### `The MessageDigest receiver used by the update and digest calls is a java.security.MessageDigest instance acquired in the visible method.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. The getInstance descriptor returns java.security.MessageDigest; its move-result is v0; both subsequent instance invocations use v0 and have java.security.MessageDigest method descriptors.

### `The reported external class is mapped to one declared dependency artifact and resolved version.` — unknown (the evidence does not decide)

Evidence IDs: DEP-001, BYTE-001. The dependency evidence identifies both com.squareup.okio:okio:3.6.0 and com.squareup.okio:okio-jvm:3.6.0 as equally scored direct candidates and marks ownership ambiguous. It does not settle which single coordinate supplied the ByteString class packaged in the analyzed APK.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not upgrade either ambiguous Okio coordinate or force a transitive version. First resolve which artifact and declared version packaged okio.ByteString, obtain the corresponding dependency declaration/source, and require an authoritative Okio advisory, changelog, or fix commit showing that version is defective and a later version fixes this specific behavior. Any subsequent digest-algorithm change must separately preserve consumers of the returned digest bytes.

- The analyzed APK contains okio.ByteString.digest$okio(String), whose untruncated bytecode invokes java.security.MessageDigest.getInstance(String), update(byte[], int, int), and digest().
- The bytecode's visible MessageDigest calls have the supplied CrySL order shape Get followed by Update+ and Digest.
- The supplied repository target-source entry for digest$okio contains no source path, content, or imports.
- The exact algorithm value reaching MessageDigest.getInstance cannot be determined from the supplied bytecode trace.
- The supplied primary CrySL rule governs java.security.MessageDigest and includes the algorithm allow-list SHA-256, SHA-384, and SHA-512 plus selected update-range predicates.
- The dependency evidence presents com.squareup.okio:okio:3.6.0 and com.squareup.okio:okio-jvm:3.6.0 as ambiguous candidate owners of okio.ByteString.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005, CLM-006

**Strategy:** Do not upgrade either ambiguous Okio coordinate or force a transitive version. First resolve which artifact and declared version packaged okio.ByteString, obtain the corresponding dependency declaration/source, and require an authoritative Okio advisory, changelog, or fix commit showing that version is defective and a later version fixes this specific behavior. Any subsequent digest-algorithm change must separately preserve consumers of the returned digest bytes.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — A digest instance is initialized, receives input through `update`, completes through `digest`, and `digest(byte[])` performs a final update followed by completion.
- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/security/MessageDigest.html) — Java SE 17 documentation includes required `MessageDigest` support statements, including SHA-1 and SHA-256.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — SHA-256, SHA-384, and SHA-512 are standard `MessageDigest` algorithm names with 256-, 384-, and 512-bit outputs respectively.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule governs `java.security.MessageDigest`, models `getInstance`, `update`, and `digest` events, requires `Get, (DWOU | (Update+, Digest))+`, and constrains the algorithm and selected array bounds.
