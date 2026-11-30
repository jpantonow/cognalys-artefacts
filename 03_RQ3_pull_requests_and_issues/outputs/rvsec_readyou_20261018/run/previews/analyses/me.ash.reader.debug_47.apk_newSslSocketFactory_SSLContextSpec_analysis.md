<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `newSslSocketFactory`

**Project:** `me.ash.reader.debug_47.apk`  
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

The reported KeyManager provenance condition is a documented SSLContextSpec false-positive shape: the SSLContext.init call receives a null KeyManager[] (and null SecureRandom), which the official API permits as provider-default initialization but which cannot satisfy the rule's required generatedKeyManagers provenance predicate.

## Confirmed facts

- The shipped newSslSocketFactory(X509TrustManager) bytecode creates an SSLContext through Platform.newSSLContext(), initializes it with null km, a single-element TrustManager[] containing the method parameter, and null random, then returns that context's SSLSocketFactory.
- The documented SSLContext API permits null KeyManager[] and TrustManager[] arguments to init and permits a null SecureRandom argument.
- SSLContextSpec is scoped to javax.net.ssl.SSLContext and requires the ordered Get, Init, optional Engine pattern, exact TLSv1.2 or TLSv1.3 protocol values, and its three declared init-argument predicates; getDefault is forbidden.
- The repository's direct okhttp declaration is com.squareup.okhttp3:okhttp at version 5.0.0-alpha.12, but available evidence does not establish that this exact artifact/version supplied the reported Platform class in the analyzed APK.

## Unsupported hypotheses

- The reported Platform class likely corresponds to the declared com.squareup.okhttp3:okhttp dependency.

## Missing evidence

- What SSLContext.getInstance protocol argument, if any, is used by Platform.newSSLContext()?
- Does the context returned by Platform.newSSLContext() have an allowed Get event preceding the observed Init event on the same trace?
- What are the exact semantics of generatedKeyManagers[km], generatedTrustManagers[tm], and randomized[random] in the compiled rule and rvsec implementation?
- What produces the X509TrustManager parameter that is placed in the TrustManager[] argument?
- Does the resolved APK dependency graph establish that the reported class came from com.squareup.okhttp3:okhttp version 5.0.0-alpha.12?
- What JSSE provider and platform-specific behavior applies to the documented null manager and SecureRandom arguments at runtime?

## Predicate assessment

### `The reviewed method invokes the three-argument javax.net.ssl.SSLContext.init(KeyManager[], TrustManager[], SecureRandom) overload.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. The shipped-method bytecode invokes SSLContext.init with three arguments.

### `The SSLContext used for the observed init call is obtained through an allowed SSLContext.getInstance call before that init call.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-005. The method obtains the context from Platform.newSSLContext(), but that callee's implementation or bytecode is not supplied. The reviewed method itself contains no getInstance invocation.

### `The protocol argument for the SSLContext context used by the observed init call is exactly TLSv1.2 or TLSv1.3.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-005. The protocol selection, if any, is inside the unavailable Platform.newSSLContext() implementation; no protocol argument is present in the reviewed method bytecode.

### `The KeyManager[] argument of the observed init call satisfies the CrySL generatedKeyManagers[km] predicate.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-005. The bytecode supplies null for km. The primary rule requires generatedKeyManagers[km], but the supplied rule evidence does not define that predicate's semantics; therefore null alone does not settle whether the analyzer-defined predicate holds.

### `The TrustManager[] argument of the observed init call satisfies the CrySL generatedTrustManagers[tm] predicate.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-005. The method creates a one-element TrustManager[] and stores its X509TrustManager parameter in that array. No producer trace for the parameter, and no definition of the CrySL generatedTrustManagers predicate, is supplied.

### `The SecureRandom argument of the observed init call satisfies the CrySL randomized[random] predicate.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-005. The bytecode supplies null for random. Although the primary rule requires randomized[random], the supplied rule evidence does not define the predicate's treatment of a null argument.

### `The observed SSLContext.init invocation is permitted by the documented SSLContext API with its null KeyManager[] and null SecureRandom arguments.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-001. The bytecode passes null for km and random. The official SSLContext API evidence states that init permits null manager arrays and selects default behavior for null SecureRandom.

### `The SSLContext trace that includes the observed init call avoids SSLContext.getDefault().` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-005. No getDefault call occurs in the examined method, but the unavailable newSSLContext() callee and any wider context trace are required to establish this trace-wide requirement.

### `The observed SSLContext context is initialized before getSocketFactory() is invoked on that context in the reviewed method's normal bytecode path.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. The result of newSSLContext() is initialized through v1 and then getSocketFactory() is invoked on the same v0 reference after the init invocation.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Make no dependency upgrade or source change for this finding. Retain the documented null-argument SSLContext initialization behavior; a future, independently scoped review may assess Platform.newSSLContext() and platform/provider TLS configuration, but that is not a remediation for this reported KeyManager provenance condition.

- The shipped newSslSocketFactory(X509TrustManager) bytecode creates an SSLContext through Platform.newSSLContext(), initializes it with null km, a single-element TrustManager[] containing the method parameter, and null random, then returns that context's SSLSocketFactory.
- The documented SSLContext API permits null KeyManager[] and TrustManager[] arguments to init and permits a null SecureRandom argument.
- SSLContextSpec is scoped to javax.net.ssl.SSLContext and requires the ordered Get, Init, optional Engine pattern, exact TLSv1.2 or TLSv1.3 protocol values, and its three declared init-argument predicates; getDefault is forbidden.
- The repository's direct okhttp declaration is com.squareup.okhttp3:okhttp at version 5.0.0-alpha.12, but available evidence does not establish that this exact artifact/version supplied the reported Platform class in the analyzed APK.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C-001, C-002, C-003, C-004

**Strategy:** Make no dependency upgrade or source change for this finding. Retain the documented null-argument SSLContext initialization behavior; a future, independently scoped review may assess Platform.newSSLContext() and platform/provider TLS configuration, but that is not a remediation for this reported KeyManager provenance condition.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/SSLContext.html) — `SSLContext` is a secure-socket-protocol context/factory; `init` permits null manager arrays; and current Java-platform implementations must support TLSv1.2 and TLSv1.3.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-secure-socket-extension-jsse-reference-guide.html) — Key managers support local authentication; trust managers support remote authentication; explicitly configured managers may be factory-created or deliberately implemented; endpoint identity verification is required where applicable before sending application data with raw socket/engine use.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/KeyManagerFactory.html) — `KeyManagerFactory` creates key managers from key material and exposes them through `getKeyManagers()` after initialization.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/TrustManagerFactory.html) — `TrustManagerFactory` creates trust managers from trust material or provider-specific parameters.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SSLContext.crysl) — The rule is scoped by `SPEC javax.net.ssl.SSLContext`; matches declared `getInstance`, `init`, `createSSLEngine`, and forbidden `getDefault` patterns; requires TLSv1.2 or TLSv1.3 protocol literals and the three listed `REQUIRES` predicates.
