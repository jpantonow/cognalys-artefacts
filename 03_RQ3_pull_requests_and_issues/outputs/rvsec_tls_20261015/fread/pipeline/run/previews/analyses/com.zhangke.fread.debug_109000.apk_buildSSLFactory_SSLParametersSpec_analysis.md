<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `buildSSLFactory`

**Project:** `com.zhangke.fread.debug_109000.apk`  
**Class:** `com.zhangke.framework.architect.http.GlobalOkHttpClient`  
**Specification:** `SSLParametersSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `confirmed`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of TLSv1.2,TLSv1.3 but found SSLv3

## Confirmed cause

The reported constraint is violated because buildSSLFactory configures the TLS parameters with the protocol literal "SSLv3", while the verified SSLParameters CrySL SetProtocol predicate permits only "TLSv1.2" or "TLSv1.3". The rendered detector message corroborates that this configuration was matched as the governed protocol event.

## Confirmed facts

- buildSSLFactory creates an SSLContext with the algorithm string "SSL", initializes it, assigns arrayOf("SSLv3") to sslContext.defaultSSLParameters.protocols, retrieves sslContext.socketFactory, and returns that socket factory with an X509TrustManager.
- createBuilder calls buildSSLFactory and supplies the returned pair to OkHttpClient.Builder.sslSocketFactory.
- The supplied CrySL specification is scoped to javax.net.ssl.SSLParameters and defines events for its constructors, setCipherSuites(String[]), and setProtocols(String[]); its protocol constraint admits only TLSv1.2 and TLSv1.3 elements at the rule-bound protocols value.
- The supplied source establishes a Kotlin property assignment containing the SSLv3 literal, but does not by itself establish the applicable SSLParameters constructor/setter trace required by the CrySL specification.

## Unsupported hypotheses

- The returned SSL factory is configured into an OkHttp builder, but whether a resulting client is used for a live endpoint and handshake is not established by the supplied source-level flow evidence.

## Missing evidence

- Whether the property assignment resolves to javax.net.ssl.SSLParameters.setProtocols(String[]) and is observed as a SetProtocol event by the supplied CrySL specification.
- Which SSLParameters constructor, if any, created the object returned by sslContext.defaultSSLParameters, and whether the required order trace holds for that same object.
- Whether the SSLv3 literal is the protocols array bound to the specification's tracked event rather than only a source-level property-assignment value.
- Whether the returned SSLSocketFactory is used on a live connection, and, if so, the provider, runtime security policy, enabled settings, peer compatibility, handshake result, and negotiated session values.

## Predicate assessment

### `A constructor or mutator event governed by the javax.net.ssl.SSLParameters specification is established on the object configured in buildSSLFactory.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-007. The specification governs SSLParameters constructors and setCipherSuites/setProtocols calls. The supplied method text contains a Kotlin property assignment to sslContext.defaultSSLParameters.protocols, but no explicit SSLParameters constructor or setter invocation. The supplied cited evidence does not establish the compiled property-access binding, the receiver identity at the governed event, or the tracked object identity.

### `The established SSLParameters event sequence on each tracked object satisfies the specification's permitted order.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-007. The required order depends on the resolved SSLParameters constructor overload and subsequent setter calls on the same tracked object. Neither is established by the supplied target source evidence.

### `Every protocol-array element bound to an established tracked SSLParameters protocol event is TLSv1.2 or TLSv1.3.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-007. The source explicitly assigns arrayOf("SSLv3") to sslContext.defaultSSLParameters.protocols. However, the cited source evidence does not establish that this property assignment is a tracked SSLParameters setProtocols event or that its array is the rule-bound protocols argument. Therefore the specification constraint cannot be decided from the supplied evidence.

### `When the specification's TLSv1.2-only or TLSv1.3-only protocol condition holds for a tracked object, its bound cipher-suite array satisfies the corresponding conditional allowlist.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-007. No SSLParameters cipher-suite constructor argument or setCipherSuites argument is established in the supplied target method, and the required tracked protocol event is also unresolved.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Constrain the reported protocol configuration to the rule's permitted TLS protocol values while preserving the existing SSLContext, trust-manager, returned socket-factory, and OkHttp builder wiring. The deployed protocol floor must be reviewed against supported Android/provider versions and required peers before publication.

- buildSSLFactory creates an SSLContext with the algorithm string "SSL", initializes it, assigns arrayOf("SSLv3") to sslContext.defaultSSLParameters.protocols, retrieves sslContext.socketFactory, and returns that socket factory with an X509TrustManager.
- createBuilder calls buildSSLFactory and supplies the returned pair to OkHttpClient.Builder.sslSocketFactory.
- The supplied CrySL specification is scoped to javax.net.ssl.SSLParameters and defines events for its constructors, setCipherSuites(String[]), and setProtocols(String[]); its protocol constraint admits only TLSv1.2 and TLSv1.3 elements at the rule-bound protocols value.
- The supplied source establishes a Kotlin property assignment containing the SSLv3 literal, but does not by itself establish the applicable SSLParameters constructor/setter trace required by the CrySL specification.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004

**Strategy:** Constrain the reported protocol configuration to the rule's permitted TLS protocol values while preserving the existing SSLContext, trust-manager, returned socket-factory, and OkHttp builder wiring. The deployed protocol floor must be reviewed against supported Android/provider versions and required peers before publication.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/SSLParameters.html) — `SSLParameters` is a TLS parameter object; its reference does not define a persistence format or mandate the CrySL TLSv1.2/TLSv1.3 allowlist.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/SSLSocket.html) — Applying non-null protocol parameters to an `SSLSocket` sets enabled protocols, and unsupported enabled protocol names cause `IllegalArgumentException`.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/SSLContext.html) — `SSLContext.getSupportedSSLParameters()` is the documented API for obtaining supported cipher suites and protocols for that context.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-secure-socket-extension-jsse-reference-guide.html) — SSLv3 was disabled by default in SunJSSE from JDK 8u31, and protocol-version changes can have peer interoperability consequences.
- [official](https://developer.android.com/reference/javax/net/ssl/SSLParameters) — Android documents `SSLParameters` constructors and `setProtocols` from API level 9.
- [official](https://developer.android.com/reference/javax/net/ssl/SSLContext) — Android documents TLSv1.2 from API 16, TLSv1.3 from API 29, and SSLv3 for API levels 10–25 in its `SSLContext` reference.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SSLParameters.crysl) — The rule is scoped as `SPEC javax.net.ssl.SSLParameters`, names the constructor and setter events quoted above, and requires `elements(protocols) in {"TLSv1.2", "TLSv1.3"};`.
