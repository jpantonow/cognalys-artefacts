<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `compute`

**Project:** `com.tk.quicksearch_65.apk`  
**Class:** `com.google.crypto.tink.subtle.PrfAesCmac`  
**Specification:** `CipherSpec`  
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

expecting a transformation admitted by CipherTransformationUtil (expert Cipher.crysl) but found AES/ECB/NoPadding

## Confirmed cause

No source-level cause for the reported constraint is confirmed: compute receives its javax.crypto.Cipher from PrfAesCmac.instance(), whose implementation and transformation argument are absent from the packet.

## Confirmed facts

- The supplied cached bytecode is for com.google.crypto.tink:tink-android:1.8.0 and contains com.google.crypto.tink.subtle.PrfAesCmac.compute(byte[], int).
- The displayed compute bytecode invokes javax.crypto.Cipher.init(int, java.security.Key) and javax.crypto.Cipher.doFinal(byte[]) on a local Cipher reference.
- The supplied CrySL specification is scoped to javax.crypto.Cipher and defines its modeled factory event through getInstance with one transformation argument or with transformation plus a second argument.
- The cited current CrySL AES transformation condition admits GCM, CTR, CTS, CFB, and OFB modes, not ECB.
- The concrete transformation used by the Cipher local in compute is not established by the supplied bytecode because the implementation of PrfAesCmac.instance() is absent.
- The repository declares androidx.security:security-crypto:1.1.0-alpha06 directly, while the supplied cached module metadata identifies tink-android:1.8.0 as its dependency.
- The reviewed build's resolved dependency graph is unavailable, so packaging or resolution of the cached Tink artifact by the reviewed application is not established.

## Unsupported hypotheses

None reported.

## Missing evidence

- Does PrfAesCmac.instance() call javax.crypto.Cipher.getInstance, and if so, what exact transformation and optional provider arguments does it use?
- Does the Cipher returned by instance() correspond to the same tracked object required by the applicable CrySL Get, Init, and DoFinal event sequence?
- What algorithm and provenance does keySpec have, and does the analyzer's active ruleset establish the required key-origin predicate?
- Which Tink artifact and version are resolved and packaged in the reviewed application variant?
- Which immutable rule revision, analyzer configuration, and source trace produced the reported constraint result?

## Predicate assessment

### `The reviewed dependency instance that contains com.google.crypto.tink.subtle.PrfAesCmac is mapped to a declared artifact and resolved version.` — unknown (the evidence does not decide)

Evidence IDs: DEP-001, SUP-002. The application directly declares androidx.security:security-crypto:1.1.0-alpha06, and cached module metadata for that artifact lists com.google.crypto.tink:tink-android:1.8.0. However, the Gradle dependency graph could not be resolved, so the supplied evidence does not establish that the reviewed build or APK resolved that Tink artifact and version.

### `CipherSpec governs resolved javax.crypto.Cipher operations.` — confirmed (the requirement holds)

Evidence IDs: WEB-004. The cited CrySL rule is scoped to SPEC javax.crypto.Cipher, rather than to PrfAesCmac or to a method named compute.

### `The Cipher object used by PrfAesCmac.compute is acquired through a modeled javax.crypto.Cipher.getInstance event before its initialization.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001. The supplied compute bytecode invokes PrfAesCmac.instance(), whose declared return type is javax.crypto.Cipher, but the body of instance() was not supplied. Therefore, the existence, transformation argument, provider argument, and result identity of any Cipher.getInstance call cannot be established.

### `The javax.crypto.Cipher local used for processing in PrfAesCmac.compute is initialized before each displayed doFinal invocation on normal paths that reach those invocations.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. The bytecode stores the result of instance() in local 3, invokes javax.crypto.Cipher.init(int, Key) on local 3, and subsequently invokes javax.crypto.Cipher.doFinal(byte[]) on the same local at offsets 150 and 173.

### `The transformation used to create the Cipher processed by PrfAesCmac.compute is admitted by the applicable CipherSpec AES transformation constraint.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-004. The current CrySL source allows AES only with GCM, CTR, CTS, CFB, or OFB modes, so AES/ECB/NoPadding would not meet that source-level mode condition. But the supplied bytecode does not include PrfAesCmac.instance(), and thus does not establish any transformation argument used by this Cipher object.

### `The key supplied to Cipher.init in PrfAesCmac.compute satisfies any applicable CipherSpec key-origin predicate.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001. The bytecode establishes that the initialization key is the keySpec field, typed as javax.crypto.SecretKey. Its construction, algorithm, provenance, and production of any CrySL generatedKey predicate are not supplied.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Classify without changing dependencies. The reported class is supplied by cached com.google.crypto.tink:tink-android:1.8.0, but neither the Cipher factory implementation nor reviewed-build resolution is established. A dependency upgrade is not supportable unless authoritative Tink advisory/changelog/fix-commit evidence identifies an affected version and a later fixed version; if such evidence exists, determine the resolved parent dependency rather than force a transitive Tink version.

- The supplied cached bytecode is for com.google.crypto.tink:tink-android:1.8.0 and contains com.google.crypto.tink.subtle.PrfAesCmac.compute(byte[], int).
- The supplied CrySL specification is scoped to javax.crypto.Cipher and defines its modeled factory event through getInstance with one transformation argument or with transformation plus a second argument.
- The cited current CrySL AES transformation condition admits GCM, CTR, CTS, CFB, and OFB modes, not ECB.
- The concrete transformation used by the Cipher local in compute is not established by the supplied bytecode because the implementation of PrfAesCmac.instance() is absent.
- The repository declares androidx.security:security-crypto:1.1.0-alpha06 directly, while the supplied cached module metadata identifies tink-android:1.8.0 as its dependency.
- The reviewed build's resolved dependency graph is unavailable, so packaging or resolution of the cached Tink artifact by the reviewed application is not established.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-003, CLM-004, CLM-005, CLM-006, CLM-007

**Strategy:** Classify without changing dependencies. The reported class is supplied by cached com.google.crypto.tink:tink-android:1.8.0, but neither the Cipher factory implementation nor reviewed-build resolution is established. A dependency upgrade is not supportable unless authoritative Tink advisory/changelog/fix-commit evidence identifies an affected version and a later fixed version; if such evidence exists, determine the resolved parent dependency rather than force a transitive Tink version.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Cipher.html) — Supports the API scope and lifecycle, complete-transformation guidance, block/NoPadding behavior, GCM parameter and authentication-tag semantics, and Java SE 25 transformation guarantees.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — Supports the ECB suitability guidance and the stated GCM requirements for IV uniqueness, explicit parameters, AAD ordering, and corresponding decryption inputs.
- [official](https://docs.oracle.com/javase/8/docs/api/javax/crypto/Cipher.html) — Supports that `AES/ECB/NoPadding` is listed as mandatory in Java SE 8 while `AES/GCM/NoPadding` is not listed there as mandatory.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Cipher.crysl) — Supports the verbatim `SPEC javax.crypto.Cipher`, `Get` declarations, event-order expression, and cited AES mode/padding conditions.
