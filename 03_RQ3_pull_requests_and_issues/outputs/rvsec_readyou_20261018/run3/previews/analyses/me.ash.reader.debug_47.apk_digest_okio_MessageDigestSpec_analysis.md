<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `digest$okio`

**Project:** `me.ash.reader.debug_47.apk`  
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

The reported java.security.MessageDigest factory call is associated by the rendered detector diagnostic with MD5, which violates the MessageDigest rule's SHA-2 algorithm allow-list. The observed update-then-digest order is conforming and is not the reported cause.

## Confirmed facts

- The analysed APK contains okio.ByteString.digest$okio(String), and its disassembly directly invokes java.security.MessageDigest.getInstance(String), update(byte[], int, int), and digest().
- The supplied bytecode does not determine the origin or value of the argument passed to MessageDigest.getInstance(String).
- The verified CrySL source governs java.security.MessageDigest and requires its algorithm variable to be one of SHA-256, SHA-384, or SHA-512.
- The APK method computes its digest after one explicit update and returns a ByteString constructed from the digest output.
- The dependency graph identifies com.squareup.okio:okio:3.7.0 and com.squareup.okio:okio-jvm:3.7.0 as equally scored direct candidates for the external okio.ByteString class, without selecting one as the packaged class provider.
- No source caller of okio.ByteString.digest$okio(String) was found in the examined checkout.
- MD5 has a 128-bit digest output, whereas SHA-256, SHA-384, and SHA-512 have 256-, 384-, and 512-bit outputs, respectively.

## Unsupported hypotheses

None reported.

## Missing evidence

- What value or set of values can reach the String argument passed to MessageDigest.getInstance in digest$okio?
- Which of com.squareup.okio:okio and com.squareup.okio:okio-jvm supplied the packaged Lokio/ByteString class, and what single resolved version owns it?
- Does ByteString.size() always provide a positive value no greater than the length of ByteString.data at this call site?
- Do any callers outside the examined checkout invoke digest$okio(String), and what digest values do they request?
- Is the returned ByteString digest persisted, transmitted, used in a protocol or identity context, or otherwise subject to a cross-release value contract?
- Which Android runtime and security provider are deployed, and do they support any candidate governed algorithm?

## Predicate assessment

### `The factory algorithm argument satisfies the verified CrySL rule's allow-list of SHA-256, SHA-384, or SHA-512.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-004. The APK bytecode resolves the factory target to java.security.MessageDigest.getInstance(String), but the supplied traced window contains no producer for its argument. The verified primary CrySL source defines the three hyphenated SHA-2 names as the permitted values. The detector diagnostic is informational only and cannot establish that this argument is MD5.

### `The digest receiver's calls occur in the required structural order of factory acquisition, at least one update, and digest completion.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-004. The same MessageDigest receiver produced by getInstance is used for update(byte[], int, int), followed by digest(). This establishes the observed receiver-specific order, independently of unresolved algorithm and range predicates.

### `The update(byte[], offset, length) call satisfies the CrySL input-range predicates, including a nonnegative offset, positive length, and an input array large enough for offset plus length.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-004. The bytecode supplies offset 0 and obtains the length from ByteString.size(), but it does not establish that the byte array length is at least that size or that the computed size is positive. The relevant ByteString invariants are not supplied.

### `One declared artifact and resolved version are identified as the provider of the packaged okio.ByteString class.` — unknown (the evidence does not decide)

Evidence IDs: DEP-001, BYTE-001. The dependency graph contains both com.squareup.okio:okio:3.7.0 and com.squareup.okio:okio-jvm:3.7.0 as equally scored direct candidates for the external class. The supplied evidence does not establish which candidate supplied Lokio/ByteString;.

### `The digest result has no persistence, network, protocol, identity, or security consumer within the relevant consumer scope.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, SUP-001. The method returns a new ByteString built from the digest bytes, but the supplied checkout has no identified source callers and no complete consumer inventory for the packaged dependency method. The result's subsequent use is therefore not established.

### `A candidate governed algorithm is supported by the deployed Android runtime and configured security provider.` — unknown (the evidence does not decide)

Evidence IDs: WEB-001, WEB-003. No deployed runtime or provider configuration was supplied. Java documentation and historical Java SE requirements do not establish provider support for this APK's actual Android deployment.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not modify or force-pin either Okio candidate. First resolve which declared artifact supplies the packaged ByteString class and obtain an authoritative Okio advisory, release note, or fix commit showing that its resolved version is defective and a later version repairs this behavior. Only then could the declared direct provider be upgraded; the supplied evidence does not support selecting or constraining a transitive artifact.

- The analysed APK contains okio.ByteString.digest$okio(String), and its disassembly directly invokes java.security.MessageDigest.getInstance(String), update(byte[], int, int), and digest().
- The verified CrySL source governs java.security.MessageDigest and requires its algorithm variable to be one of SHA-256, SHA-384, or SHA-512.
- The dependency graph identifies com.squareup.okio:okio:3.7.0 and com.squareup.okio:okio-jvm:3.7.0 as equally scored direct candidates for the external okio.ByteString class, without selecting one as the packaged class provider.
- No source caller of okio.ByteString.digest$okio(String) was found in the examined checkout.
- MD5 has a 128-bit digest output, whereas SHA-256, SHA-384, and SHA-512 have 256-, 384-, and 512-bit outputs, respectively.
- The supplied evidence does not establish the purpose or external consumers of the digest result.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-003, CLM-005, CLM-006, CLM-007, CLM-009

**Strategy:** Do not modify or force-pin either Okio candidate. First resolve which declared artifact supplies the packaged ByteString class and obtain an authoritative Okio advisory, release note, or fix commit showing that its resolved version is defective and a later version repairs this behavior. Only then could the declared direct provider be upgraded; the supplied evidence does not support selecting or constraining a transitive artifact.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest is the API for digest computation; `getInstance` selects an implementation, `digest(byte[])` performs final input/update and completion, and completion resets the digest object.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5 is a recognized MessageDigest algorithm and produces 128 bits; SHA-256, SHA-384, and SHA-512 produce 256, 384, and 512 bits respectively.
- [official](https://docs.oracle.com/javase/7/docs/api/java/security/MessageDigest.html) — Java SE 7 required MD5, SHA-1, and SHA-256 support, while additional algorithm availability depended on implementation documentation.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is declared as `SPEC java.security.MessageDigest`; it models the listed getInstance, update, and digest event forms, requires `Get, (DWOU | (Update+, Digest))+`, and constrains `algorithm` to the three hyphenated SHA-2 names.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — NIST states SHA-2 algorithms may be used for applications employing secure hash algorithms and encourages SHA-256 at a minimum where interoperability is required.
- [official](https://csrc.nist.gov/pubs/sp/800/131/a/r2/final) — NIST SP 800-131A Rev. 2 provides general transition guidance rather than a Java MessageDigest stored-value migration procedure.
