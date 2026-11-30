<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `digest$okio`

**Project:** `com.idunnololz.summit.fdroid.debug_355.apk`  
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

No source-level cause for the reported order violation is confirmed. The supplied bytecode proves the structural `getInstance` → `update` → `digest` sequence, while the algorithm and rule-required Update predicates remain unresolved; the detector's immutable rule revision and event trace are unavailable [CLM-001, CLM-002, CLM-003].

## Confirmed facts

- The shipped digest$okio method invokes java.security.MessageDigest.getInstance(String), then invokes update(byte[], int, int) and digest() on the returned MessageDigest instance.
- The verified MessageDigestSpec source governs java.security.MessageDigest and specifies a Get followed by either digest(byte[]) or one or more update operations followed by a digest operation.
- The supplied bytecode establishes the structural factory-to-update-to-digest order but does not determine the factory algorithm argument.
- The repository dependency context identifies equally scored direct candidates com.squareup.okio:okio:3.18.1 and com.squareup.okio:okio-jvm:3.18.1 for the external okio.ByteString class, without binding the APK class to either candidate.
- No repository source caller of okio.ByteString.digest$okio was found in the examined checkout.
- The supplied target source content is empty, while the shipped APK bytecode supplies the reviewed implementation.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which algorithm values can reach the digest$okio String parameter at runtime.
- Whether ByteString.size() equals ByteString.data.length and whether size() can be zero for this invocation.
- Which of com.squareup.okio:okio or com.squareup.okio:okio-jvm supplied the shipped Lokio/ByteString; class.
- Whether the exact CrySL revision used by the detector matches the supplied moving-master rule source.
- Why the detector reported an invalid order despite the shipped bytecode's structural getInstance → update → digest sequence.
- Whether digest$okio results participate in persisted values, cache keys, protocol formats, or other compatibility-sensitive uses outside the examined repository scope.

## Predicate assessment

### `The factory result is used as the receiver of a MessageDigest.update(byte[], int, int) call before a MessageDigest.digest() call in digest$okio.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. The bytecode invokes MessageDigest.getInstance(String), stores its result in v0, invokes update on v0, and then invokes digest() on v0.

### `The computation satisfies the verified CrySL Get, (Update+, Digest) branch, including its event predicates and constraints.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-004. The structural factory-to-update-to-digest ordering is present, but the factory algorithm is an unresolved method parameter and the supplied evidence does not establish the update length or array-range predicates required by the verified rule.

### `The algorithm argument passed to MessageDigest.getInstance is one of SHA-256, SHA-384, or SHA-512.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-004. The argument is the digest$okio String parameter (v6), and no producing instruction or caller/value-flow evidence determines its value.

### `The update offset is non-negative.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-004. The update(byte[], int, int) invocation receives literal zero as its offset argument.

### `The update length is greater than zero.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-004. The length argument is returned by ByteString.size(). The supplied bytecode does not establish that value is positive for every invocation.

### `The ByteString.data array length is at least the update offset plus update length.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-004. The bytecode supplies ByteString.data, literal offset zero, and the result of ByteString.size(), but the supplied evidence does not establish the relationship between data length and size().

### `The MessageDigest calls in digest$okio are governed by the verified rule type java.security.MessageDigest.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-004. The bytecode resolves getInstance, update, and digest calls to java.security.MessageDigest, and the verified CrySL source governs that exact type.

### `The exact CrySL rule revision used by the reporting detector has the same requirements as the supplied verified rule source.` — unknown (the evidence does not decide)

Evidence IDs: WEB-004. The supplied rule source is a moving master-branch source, while no immutable detector rule archive, commit, or scanner event trace was supplied.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not pin, force, or upgrade either candidate dependency from this finding. First bind the shipped `okio.ByteString` class to its resolved owning artifact, then require an authority-backed affected/fixed-version statement or upstream fix. Only then can a direct declared dependency be updated; a transitive dependency would require upgrading its identified parent rather than constraining Okio independently.

- The shipped digest$okio method invokes java.security.MessageDigest.getInstance(String), then invokes update(byte[], int, int) and digest() on the returned MessageDigest instance.
- The verified MessageDigestSpec source governs java.security.MessageDigest and specifies a Get followed by either digest(byte[]) or one or more update operations followed by a digest operation.
- The supplied bytecode establishes the structural factory-to-update-to-digest order but does not determine the factory algorithm argument.
- The repository dependency context identifies equally scored direct candidates com.squareup.okio:okio:3.18.1 and com.squareup.okio:okio-jvm:3.18.1 for the external okio.ByteString class, without binding the APK class to either candidate.
- The supplied target source content is empty, while the shipped APK bytecode supplies the reviewed implementation.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-006

**Strategy:** Do not pin, force, or upgrade either candidate dependency from this finding. First bind the shipped `okio.ByteString` class to its resolved owning artifact, then require an authority-backed affected/fixed-version statement or upstream fix. Only then can a direct declared dependency be updated; a transitive dependency would require upgrading its identified parent rather than constraining Okio independently.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — A digest instance is initialized, receives input through `update`, completes through `digest`, and `digest(byte[])` performs a final update followed by completion.
- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/security/MessageDigest.html) — Java SE 17 documentation includes required `MessageDigest` support statements, including SHA-1 and SHA-256.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — SHA-256, SHA-384, and SHA-512 are standard `MessageDigest` algorithm names with 256-, 384-, and 512-bit outputs respectively.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule governs `java.security.MessageDigest`, models `getInstance`, `update`, and `digest` events, requires `Get, (DWOU | (Update+, Digest))+`, and constrains the algorithm and selected array bounds.
