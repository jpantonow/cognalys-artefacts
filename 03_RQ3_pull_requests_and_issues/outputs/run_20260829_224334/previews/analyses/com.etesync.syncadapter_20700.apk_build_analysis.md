<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `build`

**Project:** `com.etesync.syncadapter_20700.apk`  
**Class:** `com.etesync.syncadapter.HttpClient$Builder`  
**Specification:** `SSLContextSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Reported finding

expecting one of {TLSv1.2, TLSv1.3} but found TLS.

## Confirmed cause

A source-level literal whitelist mismatch is confirmed: HttpClient.Builder.build creates an SSLContext with the generic algorithm literal "TLS", rather than either listed literal "TLSv1.2" or "TLSv1.3". This confirms the bounded detector predicate mismatch, but does not establish that legacy TLS is enabled or negotiated at runtime.

## Confirmed facts

- HttpClient.Builder.build invokes SSLContext.getInstance with the literal "TLS".
- The SSLContext obtained with "TLS" is initialized with either a one-element KeyManager array or null, a one-element X509TrustManager array, and a null SecureRandom argument.
- The initialized context's socketFactory property is passed with the selected trustManager to orig.sslSocketFactory, and hostnameVerifier is passed to orig.hostnameVerifier before orig.build constructs the returned HttpClient's OkHttpClient.
- The literal "TLS" is a documented Android SSLContext algorithm name; it is not by itself evidence of a particular negotiated TLS version.
- The supplied finding establishes a source-level whitelist mismatch: the reported literal is "TLS", rather than either "TLSv1.2" or "TLSv1.3".
- Resolved call sites construct HttpClient.Builder instances and invoke this build method in synchronization, UI, setup, and resource-download paths.
- The source assigns a hostname verifier to the OkHttp builder and supplies a selected X509TrustManager to sslSocketFactory, but the supplied evidence does not establish the runtime correctness or security properties of those components.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which scanner product, version, rule identifier, and official rule documentation produced the SSLContextSpec/UnsafeProtocol finding?
- What complete expression and dataflow did the detector evaluate beyond the reported "TLS" literal?
- Which Android API levels, TLS providers, and device configurations are relevant at runtime?
- What protocol versions are supported and enabled on concrete sockets or engines obtained from this configured OkHttp client?
- What protocol versions are negotiated by actual connections to relevant endpoints?
- Whether any endpoint permits or requires legacy protocols, and whether legacy-version runtime exposure exists.
- What runtime behavior is implemented by CustomCertManager, its hostnameVerifier result, and the selected trust manager.

## Predicate assessment

### `reported protocolLiteral ∈ {"TLSv1.2", "TLSv1.3"}` — violated

SSLContext.getInstance("TLS"). Evidence IDs: SRC-001. The target source passes the literal "TLS" to SSLContext.getInstance, which is neither listed literal.

### `SSLContext generic algorithm literal is observed` — confirmed

SSLContext.getInstance("TLS"). Evidence IDs: SRC-001, WEB-001. The source uses SSLContext.getInstance("TLS"), and Android documents TLS as an SSLContext algorithm name.

### `A trust manager is supplied to the configured OkHttp SSL socket factory` — confirmed

SSLContext.getInstance("TLS"). Evidence IDs: SRC-001. The selected trustManager is passed as the second argument to orig.sslSocketFactory.

### `A hostname verifier is configured on the OkHttp builder` — confirmed

SSLContext.getInstance("TLS"). Evidence IDs: SRC-001. The source invokes orig.hostnameVerifier(hostnameVerifier).

### `Effective enabled protocols exclude legacy SSL and TLSv1/TLSv1.0/TLSv1.1 names` — unknown

SSLContext.getInstance("TLS"). Evidence IDs: SRC-001, WEB-002. No concrete SSLSocket or SSLEngine enabled-protocol inspection or configuration is supplied.

### `TLSv1.2 remains enabled for relevant concrete connections` — unknown

SSLContext.getInstance("TLS"). Evidence IDs: SRC-001, WEB-002. No enabled-protocol evidence is supplied.

### `TLSv1.3 remains enabled for relevant concrete connections` — unknown

SSLContext.getInstance("TLS"). Evidence IDs: SRC-001, WEB-002. No enabled-protocol evidence is supplied.

### `A legacy TLS protocol was negotiated by an application connection` — unknown

SSLContext.getInstance("TLS"). Evidence IDs: SRC-001, WEB-003. No completed SSLSession or handshake observation is supplied.

### `Certificate validation or hostname verification is weakened` — unknown

SSLContext.getInstance("TLS"). Evidence IDs: SRC-001, WEB-005, WEB-006. The source configures a trust manager and hostname verifier, but their runtime behavior and validation semantics are not established by the supplied evidence.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Retain SSLContext("TLS") and begin with each provider-created socket's enabled-protocol set. Remove only explicit legacy SSL and TLSv1/TLSv1.0/TLSv1.1 names, retain recognized and unknown non-legacy future protocol names, never enable provider-disabled protocols, and fail closed if no acceptable protocol remains.

- HttpClient.Builder.build invokes SSLContext.getInstance with the literal "TLS".
- The initialized context's socketFactory property is passed with the selected trustManager to orig.sslSocketFactory, and hostnameVerifier is passed to orig.hostnameVerifier before orig.build constructs the returned HttpClient's OkHttpClient.
- The literal "TLS" is a documented Android SSLContext algorithm name; it is not by itself evidence of a particular negotiated TLS version.
- The supplied finding establishes a source-level whitelist mismatch: the reported literal is "TLS", rather than either "TLSv1.2" or "TLSv1.3".
- The source does not establish the effective enabled protocol set on concrete sockets or engines created for this client.
- The source does not establish that TLSv1, TLSv1.0, TLSv1.1, or any SSL variant can be negotiated by an application connection.
- The source does not establish a completed TLS handshake or the protocol negotiated by any connection.
- Resolved call sites construct HttpClient.Builder instances and invoke this build method in synchronization, UI, setup, and resource-download paths.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C3, C4, C5, C6, C7, C8, C9

**Strategy:** Retain SSLContext("TLS") and begin with each provider-created socket's enabled-protocol set. Remove only explicit legacy SSL and TLSv1/TLSv1.0/TLSv1.1 names, retain recognized and unknown non-legacy future protocol names, never enable provider-disabled protocols, and fail closed if no acceptable protocol remains.

## External sources

- [official](https://developer.android.com/reference/javax/net/ssl/SSLContext) — Android documents SSLContext.getInstance(String) as obtaining an SSLContext for the named protocol; its listed algorithm names include TLS (API level 1), TLSv1.2 (API level 16), and TLSv1.3 (API level 29). SSLContext.getProtocol() returns the protocol name supplied to getInstance().
- [official](https://developer.android.com/reference/javax/net/ssl/SSLSocket) — SSLSocket.getSupportedProtocols() returns protocol versions that could be enabled; getEnabledProtocols() returns protocol versions currently enabled; setEnabledProtocols(String[]) controls the enabled protocols.
- [official](https://developer.android.com/reference/javax/net/ssl/SSLSession) — SSLSession.getProtocol() returns the standard name of the protocol used for that session.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-secure-socket-extension-jsse-reference-guide.html) — The JSSE Reference Guide distinguishes an SSLContext's requested protocol from supported and enabled protocols of objects created from it, and documents setEnabledProtocols as the mechanism for restricting enabled protocol versions.
- [official](https://developer.android.com/reference/android/net/http/X509TrustManagerExtensions) — Android's trust-manager APIs concern verification of server certificate chains.
- [official](https://developer.android.com/reference/javax/net/ssl/HostnameVerifier) — HostnameVerifier.verify(String, SSLSession) determines whether a hostname is acceptable for a given SSL session.
