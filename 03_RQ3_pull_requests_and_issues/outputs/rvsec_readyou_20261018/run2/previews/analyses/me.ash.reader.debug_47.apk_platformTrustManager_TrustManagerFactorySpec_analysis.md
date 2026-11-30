<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `platformTrustManager`

**Project:** `me.ash.reader.debug_47.apk`  
**Class:** `okhttp3.internal.platform.Platform`  
**Specification:** `TrustManagerFactorySpec`  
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

a null KeyStore given to TrustManagerFactory.init requests the platform default trust store, whose loading was not observed

## Confirmed cause

The same javax.net.ssl.TrustManagerFactory instance is acquired, initialized with a null KeyStore, and read for trust managers. Under the verified rule, Init(KeyStore) requires generatedKeyStore evidence; a null argument cannot provide that required KeyStore predicate. The normal lifecycle order itself is satisfied.

## Confirmed facts

- The analysed APK contains okhttp3.internal.platform.Platform.platformTrustManager(), and that method invokes TrustManagerFactory.getDefaultAlgorithm(), TrustManagerFactory.getInstance(String), init(KeyStore), and getTrustManagers().
- The observed TrustManagerFactory initialization argument is null.
- The null KeyStore argument used by the observed init(KeyStore) call is permitted by the documented Java TrustManagerFactory API.
- The algorithm argument at the observed getInstance call is produced by getDefaultAlgorithm(), rather than being a bytecode string literal.
- The repository directly declares com.squareup.okhttp3:okhttp with version expression 5.0.0-alpha.12 and uses the corresponding version-catalog alias in the app module.
- The supplied current CrySL source constrains the TrustManagerFactory algorithm to PKIX or SunX509 and declares generatedKeyStore and generatedManagerFactoryParameters requirements, but it does not establish the exact compiled rule artifact used by the reporting detector.

## Unsupported hypotheses

None reported.

## Missing evidence

- What exact algorithm string does TrustManagerFactory.getDefaultAlgorithm() return on the target runtime?
- Which provider services the observed TrustManagerFactory.getInstance call, and does it support the returned default algorithm?
- Does init((KeyStore) null) complete successfully with the target provider and platform configuration?
- What operational meaning does the detector assign to generatedKeyStore[keyStore] when init receives null?
- Which immutable CrySL rule artifact and analyzer version generated the report?
- Which exact resolved dependency artifact and version supplied okhttp3.internal.platform.Platform to the analysed APK?

## Predicate assessment

### `A javax.net.ssl.TrustManagerFactory factory acquisition occurs before initialization on the same factory instance.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-004. The bytecode stores the result of TrustManagerFactory.getInstance in v0 and invokes init(KeyStore) on v0 afterward.

### `The algorithm supplied to TrustManagerFactory.getInstance is either "PKIX" or "SunX509".` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-004. The algorithm argument flows from TrustManagerFactory.getDefaultAlgorithm(). The supplied evidence does not establish the string returned on the target runtime.

### `The KeyStore input to the observed TrustManagerFactory.init(KeyStore) call is permitted by the documented Java API.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-001. The bytecode passes null, and the Java API documentation identifies null as an allowed KeyStore argument to this overload.

### `The KeyStore input to init(KeyStore) has the generatedKeyStore evidence required by the supplied CrySL rule.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-004. The observed argument is null. The supplied rule source declares generatedKeyStore[keyStore] as a requirement, but does not define the producer semantics or operational association of that requirement with null initialization; the exact detector-bundled rule artifact is also not supplied.

### `getTrustManagers() occurs only after initialization of the same TrustManagerFactory instance.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-001, WEB-004. The bytecode invokes init(KeyStore) on v0 before invoking getTrustManagers() on v0.

### `The observed TrustManagerFactory lookup and initialization complete successfully on the target runtime.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-001. The bytecode establishes calls, but successful algorithm lookup and provider-specific initialization depend on the runtime provider, its configuration, and the value returned by getDefaultAlgorithm().

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Classify rather than upgrade: retain the documented platform-default trust-store initialization unless an authoritative OkHttp advisory, release note, or fix commit identifies a defective version and a later non-defective version. Before any dependency change, resolve the artifact that contributed the APK class; if it is the directly declared OkHttp coordinate, edit that declared version rather than forcing a transitive version. Do not replace init(null) with a generated or empty KeyStore merely to satisfy the rule, because that changes which trust anchors are used.

- The analysed APK contains okhttp3.internal.platform.Platform.platformTrustManager(), and that method invokes TrustManagerFactory.getDefaultAlgorithm(), TrustManagerFactory.getInstance(String), init(KeyStore), and getTrustManagers().
- The observed TrustManagerFactory initialization argument is null.
- The null KeyStore argument used by the observed init(KeyStore) call is permitted by the documented Java TrustManagerFactory API.
- The repository directly declares com.squareup.okhttp3:okhttp with version expression 5.0.0-alpha.12 and uses the corresponding version-catalog alias in the app module.
- The supplied evidence identifies com.squareup.okhttp3:okhttp as a likely carrier of the reported class, but does not establish the exact resolved artifact and version that packaged the class in the analysed APK.
- The supplied current CrySL source constrains the TrustManagerFactory algorithm to PKIX or SunX509 and declares generatedKeyStore and generatedManagerFactoryParameters requirements, but it does not establish the exact compiled rule artifact used by the reporting detector.

## Forward compatibility

**Status:** `unknown`

Claim IDs: C-001, C-002, C-003, C-006, C-007, C-008

**Strategy:** Classify rather than upgrade: retain the documented platform-default trust-store initialization unless an authoritative OkHttp advisory, release note, or fix commit identifies a defective version and a later non-defective version. Before any dependency change, resolve the artifact that contributed the APK class; if it is the directly declared OkHttp coordinate, edit that declared version rather than forcing a transitive version. Do not replace init(null) with a generated or empty KeyStore merely to satisfy the rule, because that changes which trust anchors are used.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/TrustManagerFactory.html) — `TrustManagerFactory` produces trust managers; `init(KeyStore)` accepts “the key store, or null”; initialization precedes `getTrustManagers()`; and `PKIX` is a required standard algorithm.
- [official](https://docs.oracle.com/en/java/javase/25/security/security-developer-guide.pdf) — For SunJSSE `PKIX` and `SunX509`, null initialization uses the documented trust-store property/file search behavior.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — SunJSSE describes `SunX509` as backward compatibility and says it should no longer be used; it documents `PKIX` support for `KeyStore` and `CertPathTrustManagerParameters`.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/TrustManagerFactory.crysl) — The rule is scoped by `SPEC javax.net.ssl.TrustManagerFactory`; it defines `getInstance`, `init`, and `getTrustManagers` event patterns and constrains `algorithm` to `PKIX` or `SunX509`.
