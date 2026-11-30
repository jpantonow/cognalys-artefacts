<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `newSslSocketFactory`

**Project:** `com.idunnololz.summit.fdroid.debug_355.apk`  
**Class:** `okhttp3.internal.platform.Platform`  
**Specification:** `SSLContextSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_CAUSE_ONLY_NO_SAFE_FIX`

## Interpretation

Repository behavior and a root cause were confirmed, but the detector violation itself remains unconfirmed or unknown. No safe automatic code change is authorized.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `not_confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

a null KeyManager[] given to SSLContext.init requests the platform default key managers, which were not observed coming from a KeyManagerFactory

## Confirmed cause

The reported required-provenance condition is triggered by a documented provider-default SSLContext initialization: null KeyManager[] requests default key managers, and the rule's generatedKeyManagers predicate cannot be directly satisfied by that null argument. This matches the verified rule's known false-positive shape for documented null-argument initialization, not a repository defect requiring an OkHttp change.

## Confirmed facts

- The analyzed APK's Platform.newSslSocketFactory method invokes javax.net.ssl.SSLContext.init with null KeyManager[], a one-element TrustManager[] containing its X509TrustManager parameter, and null SecureRandom.
- The analyzed method retrieves and returns an SSLSocketFactory from the SSLContext after the init invocation.
- The supplied SSLContextSpec rule governs javax.net.ssl.SSLContext and requires a Get → Init → optional Engine trace, an allowed getInstance protocol literal, the three init-argument provenance predicates, and avoidance of getDefault().
- A null KeyManager[] is permitted by the documented SSLContext.init API, although this API permission does not establish satisfaction of the CrySL generatedKeyManagers predicate.
- The app build declares com.squareup.okhttp3:okhttp without an explicit version and declares okhttp-bom at version 5.5.0.
- The exact resolved okhttp artifact and version responsible for the shipped okhttp3.internal.platform.Platform bytecode are not established by the supplied evidence.
- Whether the observed initialization trace satisfies SSLContextSpec cannot be determined without the newSSLContext() implementation and predicate/detector semantics for the required provenance facts.

## Unsupported hypotheses

None reported.

## Missing evidence

- How Platform.newSSLContext() creates or obtains the SSLContext, including its getInstance protocol value and whether it invokes getDefault().
- Whether the null KeyManager[] satisfies, or necessarily fails, the detector's generatedKeyManagers[km] predicate.
- The provenance of the X509TrustManager parameter and whether its containing array satisfies generatedTrustManagers[tm].
- Whether null SecureRandom satisfies the detector's randomized[random] predicate.
- The exact compiled CrySL rule revision, rvsec version, and detector semantics used for the reported finding.
- The resolved okhttp artifact version in the analyzed APK and whether it corresponds exactly to the repository's okhttp BOM declaration.
- The JSSE provider and runtime behavior selected when null manager and random arguments are used.

## Predicate assessment

### `The SSLContext initialized in the shipped method is obtained through SSLContext.getInstance with protocol "TLSv1.2" or "TLSv1.3" before initialization.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001. The method invokes Platform.newSSLContext(), receives an SSLContext, and initializes it, but the supplied bytecode does not include newSSLContext(). The acquisition API and protocol argument are therefore not established.

### `The SSLContext initialization receives a KeyManager[] value satisfying generatedKeyManagers[km].` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-005. The bytecode passes a null first argument to SSLContext.init. The supplied CrySL source requires generatedKeyManagers[km], but does not define that predicate or establish whether null can satisfy it; the exact compiled rule and detector predicate semantics are unavailable.

### `The SSLContext initialization receives a TrustManager[] value satisfying generatedTrustManagers[tm].` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-005. The bytecode creates a one-element TrustManager[] containing the method's X509TrustManager parameter. Its provenance is not supplied, and the CrySL predicate semantics are not defined by the supplied rule source.

### `The SSLContext initialization receives a SecureRandom value satisfying randomized[random].` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-005. The bytecode passes null as the third init argument. The rule requires randomized[random], but the supplied rule source does not define that analysis predicate or establish whether provider-default random selection satisfies it.

### `The SSLContext trace avoids SSLContext.getDefault().` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-005. No getDefault invocation appears in the supplied newSslSocketFactory disassembly, but the context is created by the unavailable newSSLContext() callee. The complete trace is not available.

### `The SSLContext.init API permits the null KeyManager[] argument used by the shipped method.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-001. The shipped bytecode passes null for the KeyManager[] argument. The official SSLContext API documentation states that init permits a null KeyManager[] and selects provider/default behavior.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not upgrade, constrain, replace, or locally modify OkHttp for this finding. The observed null KeyManager[] and SecureRandom arguments are a documented provider-default initialization shape that the verified SSLContextSpec rule itself identifies as a false-positive shape; an upgrade would not be a supported remediation. The declared okhttp BOM is 5.5.0, but the packaged okhttp artifact/version is not established (CLM-005, CLM-006).

- The analyzed APK's Platform.newSslSocketFactory method invokes javax.net.ssl.SSLContext.init with null KeyManager[], a one-element TrustManager[] containing its X509TrustManager parameter, and null SecureRandom.
- The supplied SSLContextSpec rule governs javax.net.ssl.SSLContext and requires a Get → Init → optional Engine trace, an allowed getInstance protocol literal, the three init-argument provenance predicates, and avoidance of getDefault().
- A null KeyManager[] is permitted by the documented SSLContext.init API, although this API permission does not establish satisfaction of the CrySL generatedKeyManagers predicate.
- The exact resolved okhttp artifact and version responsible for the shipped okhttp3.internal.platform.Platform bytecode are not established by the supplied evidence.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-003, CLM-004, CLM-006

**Strategy:** Do not upgrade, constrain, replace, or locally modify OkHttp for this finding. The observed null KeyManager[] and SecureRandom arguments are a documented provider-default initialization shape that the verified SSLContextSpec rule itself identifies as a false-positive shape; an upgrade would not be a supported remediation. The declared okhttp BOM is 5.5.0, but the packaged okhttp artifact/version is not established (CLM-005, CLM-006).

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/SSLContext.html) — `SSLContext` is a secure-socket-protocol context/factory; `init` permits null manager arrays; and current Java-platform implementations must support TLSv1.2 and TLSv1.3.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-secure-socket-extension-jsse-reference-guide.html) — Key managers support local authentication; trust managers support remote authentication; explicitly configured managers may be factory-created or deliberately implemented; endpoint identity verification is required where applicable before sending application data with raw socket/engine use.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/KeyManagerFactory.html) — `KeyManagerFactory` creates key managers from key material and exposes them through `getKeyManagers()` after initialization.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/TrustManagerFactory.html) — `TrustManagerFactory` creates trust managers from trust material or provider-specific parameters.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SSLContext.crysl) — The rule is scoped by `SPEC javax.net.ssl.SSLContext`; matches declared `getInstance`, `init`, `createSSLEngine`, and forbidden `getDefault` patterns; requires TLSv1.2 or TLSv1.3 protocol literals and the three listed `REQUIRES` predicates.
