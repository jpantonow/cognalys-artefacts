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
- **Scope:** `not_applicable`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

a null KeyManager[] given to SSLContext.init requests the platform default key managers, which were not observed coming from a KeyManagerFactory

## Confirmed cause

The reported UnsatisfiedConstraint is the SSLContextSpec rule's documented known-false-positive shape: SSLContext.init is invoked with an API-permitted null KeyManager[] (and null SecureRandom), which requests provider defaults but cannot satisfy CrySL's generatedKeyManagers and randomized provenance requirements.

## Confirmed facts

- The supplied APK bytecode for Platform.newSslSocketFactory(X509TrustManager) invokes Platform.newSSLContext(), invokes javax.net.ssl.SSLContext.init on the returned context, and subsequently invokes getSocketFactory() on that context.
- The observed SSLContext.init invocation passes null for its KeyManager[] argument, a one-element TrustManager[] containing the method parameter for its TrustManager[] argument, and null for its SecureRandom argument.
- SSLContextSpec governs javax.net.ssl.SSLContext and requires an allowed getInstance protocol, Get followed by Init with optional Engine, the three init-argument provenance predicates, and avoidance of getDefault.
- The supplied Java API evidence permits null manager arrays in SSLContext.init, so the observed null KeyManager[] argument is not established as API-invalid by that evidence.
- The repository declares com.squareup.okhttp3:okhttp with version expression 5.0.0-alpha.12 and the app module declares implementation(libs.okhttp).
- The exact resolved artifact and version supplying the shipped okhttp3.internal.platform.Platform class are not established by the supplied dependency-resolution evidence.
- The supplied bytecode does not establish the implementation, protocol argument, or acquisition API used by Platform.newSSLContext().

## Unsupported hypotheses

None reported.

## Missing evidence

- Does Platform.newSSLContext() invoke SSLContext.getInstance, and if so, what exact protocol string does it receive?
- Does Platform.newSSLContext() invoke the rule-forbidden SSLContext.getDefault() API?
- What are the exact compiled-rule and detector meanings of generatedKeyManagers[km], generatedTrustManagers[tm], and randomized[random], including their treatment of null arguments?
- What produces the X509TrustManager parameter incorporated into the TrustManager[] argument?
- Which exact resolved OkHttp artifact and version supplied the shipped Platform class?
- Does the relevant runtime/provider configuration support and use the protocol and manager behavior required by the specification?

## Predicate assessment

### `The SSLContext used by the observed init call is obtained through an allowed SSLContext.getInstance call before initialization.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-005. The method invokes Platform.newSSLContext() and initializes that returned object, but the supplied bytecode does not contain the implementation of newSSLContext(). Therefore it does not establish whether that helper calls SSLContext.getInstance, which protocol it requests, or whether the acquisition precedes initialization as required by the rule.

### `The protocol argument of the SSLContext.getInstance call is exactly TLSv1.2 or TLSv1.3.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-005. The relevant context-acquisition helper is not supplied. The observed init invocation and its later socket-factory retrieval do not reveal a getInstance protocol argument.

### `The KeyManager[] argument supplied to the observed SSLContext.init call satisfies generatedKeyManagers[km].` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-001, WEB-005. The observed first init argument is a null constant. The supplied primary rule requires generatedKeyManagers[km], but does not define that predicate or its treatment of null. The supplied API evidence establishes that null manager arrays are API-permitted, not that null satisfies the CrySL provenance predicate.

### `The TrustManager[] argument supplied to the observed SSLContext.init call satisfies generatedTrustManagers[tm].` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-005. The method constructs a one-element TrustManager[] containing its X509TrustManager parameter. The source of that parameter and the meaning of generatedTrustManagers[tm] are not established by the supplied evidence.

### `The SecureRandom argument supplied to the observed SSLContext.init call satisfies randomized[random].` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-001, WEB-005. The observed third init argument is a null constant. The rule requires randomized[random], but the supplied rule source does not define the predicate or establish whether a null argument satisfies it. The API evidence only establishes that a null SecureRandom is API-permitted.

### `No SSLContext.getDefault call occurs on the relevant SSLContext trace.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-005. The supplied method bytecode contains no getDefault invocation, but the unprovided newSSLContext() implementation may determine how the context is acquired. Absence from this method alone does not establish absence from the relevant trace.

### `The observed SSLContext.init invocation has the SSLContext.init(KeyManager[], TrustManager[], SecureRandom) signature governed by the specification.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-005. The bytecode directly invokes javax.net.ssl.SSLContext.init with KeyManager[], TrustManager[], and SecureRandom parameter types. The primary specification defines an Init event with that signature for javax.net.ssl.SSLContext.

### `The Java SSLContext.init API permits null KeyManager[] and SecureRandom arguments.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-001. The observed invocation supplies null for the KeyManager[] and SecureRandom parameters. The cited official API reference states that init permits null manager arrays and selects default behavior for null arguments; this API allowance does not establish satisfaction of the separate CrySL provenance predicates.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Retain the existing provider-default-manager behavior rather than pinning or upgrading OkHttp based on this diagnostic. No protocol-selection change is supported because the relevant newSSLContext() implementation and its acquisition protocol are not in the packet; separately, no exact resolved artifact/version has been tied by an authority to a defect and later fix.

- The supplied APK bytecode for Platform.newSslSocketFactory(X509TrustManager) invokes Platform.newSSLContext(), invokes javax.net.ssl.SSLContext.init on the returned context, and subsequently invokes getSocketFactory() on that context.
- The observed SSLContext.init invocation passes null for its KeyManager[] argument, a one-element TrustManager[] containing the method parameter for its TrustManager[] argument, and null for its SecureRandom argument.
- SSLContextSpec governs javax.net.ssl.SSLContext and requires an allowed getInstance protocol, Get followed by Init with optional Engine, the three init-argument provenance predicates, and avoidance of getDefault.
- The supplied Java API evidence permits null manager arrays in SSLContext.init, so the observed null KeyManager[] argument is not established as API-invalid by that evidence.
- The repository declares com.squareup.okhttp3:okhttp with version expression 5.0.0-alpha.12 and the app module declares implementation(libs.okhttp).
- The exact resolved artifact and version supplying the shipped okhttp3.internal.platform.Platform class are not established by the supplied dependency-resolution evidence.

## Forward compatibility

**Status:** `preserved`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005, CLM-006

**Strategy:** Retain the existing provider-default-manager behavior rather than pinning or upgrading OkHttp based on this diagnostic. No protocol-selection change is supported because the relevant newSSLContext() implementation and its acquisition protocol are not in the packet; separately, no exact resolved artifact/version has been tied by an authority to a defect and later fix.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/SSLContext.html) — `SSLContext` is a secure-socket-protocol context/factory; `init` permits null manager arrays; and current Java-platform implementations must support TLSv1.2 and TLSv1.3.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-secure-socket-extension-jsse-reference-guide.html) — Key managers support local authentication; trust managers support remote authentication; explicitly configured managers may be factory-created or deliberately implemented; endpoint identity verification is required where applicable before sending application data with raw socket/engine use.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/KeyManagerFactory.html) — `KeyManagerFactory` creates key managers from key material and exposes them through `getKeyManagers()` after initialization.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/TrustManagerFactory.html) — `TrustManagerFactory` creates trust managers from trust material or provider-specific parameters.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SSLContext.crysl) — The rule is scoped by `SPEC javax.net.ssl.SSLContext`; matches declared `getInstance`, `init`, `createSSLEngine`, and forbidden `getDefault` patterns; requires TLSv1.2 or TLSv1.3 protocol literals and the three listed `REQUIRES` predicates.
