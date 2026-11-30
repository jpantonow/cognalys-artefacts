<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `createHttpClient`

**Project:** `com.ivanovsky.passnotes_11700.apk`  
**Class:** `com.ivanovsky.passnotes.data.repository.file.webdav.HttpClientFactory`  
**Specification:** `SSLContextSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of {TLSv1.2, TLSv1.3} but found TLS.

## Confirmed cause

The DEBUG and UNSECURE branch invokes javax.net.ssl.SSLContext.getInstance("TLS"), which violates SSLContextSpec's reported constraint requiring the requested protocol argument to be exactly "TLSv1.2" or "TLSv1.3".

## Confirmed facts

- HttpClientFactory.createHttpClient imports javax.net.ssl.SSLContext and, in its DEBUG and UNSECURE branch, invokes SSLContext.getInstance with the literal argument "TLS" followed by init on the resulting sslContext.
- The supplied SSLContextSpec requires the first argument of a matching SSLContext.getInstance call to be exactly "TLSv1.2" or "TLSv1.3", requires Get before Init, requires provenance predicates for all three init arguments, and forbids getDefault().
- The target method passes sslContext.socketFactory and the custom unsecuredTrustManager to OkHttpClient.Builder.sslSocketFactory in the DEBUG and UNSECURE branch, then configures a hostname verifier that always returns true.
- The custom X509TrustManager returned by createUnsecuredTrustManager has empty checkClientTrusted and checkServerTrusted method bodies.
- WebDavNetworkLayer.setupClient selects HttpClientType.UNSECURE only when isIgnoreSslValidation and BuildConfig.DEBUG are both true; otherwise it selects HttpClientType.SECURE, and it passes that selection to HttpClientFactory.createHttpClient.
- An SSLContext factory algorithm name does not by itself establish the enabled protocols on a derived connection or the protocol negotiated in a TLS handshake.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the DEBUG and UNSECURE branch is reached in any deployed build or runtime session remains dependent on BuildConfig.DEBUG and the runtime isIgnoreSslValidation value.
- Which JSSE/Android provider, security properties, and default enabled protocol set apply to the actual deployment environment is not supplied.
- Whether OkHttp or another downstream component changes enabled protocols after receiving the socket factory is not established in the supplied scope.
- Which protocols are enabled on the actual derived connection and which protocol is negotiated with each endpoint are not supplied.
- The supplied evidence does not establish the CrySL generatedTrustManagers or randomized provenance predicates for the target init arguments.
- The supplied evidence does not establish the exact detector artifact and analyzer version that emitted the diagnostic, although the reviewed literal mismatch is directly decided by the supplied specification.

## Predicate assessment

### `The SSLContext.getInstance protocol argument is exactly "TLSv1.2" or "TLSv1.3".` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The reviewed call supplies the exact literal "TLS", while the supplied CrySL constraint permits only "TLSv1.2" and "TLSv1.3".

### `The SSLContext Init invocation follows the Get invocation on the reviewed sslContext value.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001, SEQ-001. The source assigns the result of getInstance("TLS") to sslContext and invokes sslContext.init on the next statement; this preserves the required Get-before-Init ordering.

### `The key-manager argument passed to SSLContext.init has the generatedKeyManagers provenance required by SSLContextSpec.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The reviewed init invocation passes null as its key-manager argument. The supplied specification states that an API-valid null initialization does not directly satisfy its required non-null manager provenance predicates.

### `The trust-manager argument passed to SSLContext.init has the generatedTrustManagers provenance required by SSLContextSpec.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source passes an array containing a locally constructed X509TrustManager, but it supplies no predicate-producing trace establishing generatedTrustManagers for that argument.

### `The SecureRandom argument passed to SSLContext.init has the randomized provenance required by SSLContextSpec.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source constructs SecureRandom(), but the supplied evidence does not establish the CrySL randomized provenance predicate.

### `No forbidden SSLContext.getDefault event occurs on the complete relevant SSLContext trace.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. No getDefault call appears in the reviewed target method, but absence in the examined method body does not establish its absence from every relevant trace.

### `The DEBUG and UNSECURE branch's trust manager performs certificate rejection checks and its hostname verifier accepts only acceptable hostnames.` — violated (the requirement does not hold)

Evidence IDs: SRC-001. The branch uses a trust manager whose client and server trust-check methods are empty and configures a hostname-verifier lambda that always returns true.

### `Connections derived from this SSLContext have an enabled protocol set excluding legacy SSL, TLSv1, TLSv1.0, and TLSv1.1 names.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-003. The reviewed source contains no derived SSLSocket, SSLEngine, or SSLParameters enabled-protocol configuration. Enabled protocols depend on the derived connection object and provider/runtime configuration.

### `The TLS handshake negotiated by connections using this client is TLSv1.2 or TLSv1.3.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-003. No handshake evidence, peer configuration, or negotiated-protocol record is supplied.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The key-manager argument passed to SSLContext.init has the generatedKeyManagers provenance required by SSLContextSpec.**
  The reviewed init invocation passes null as its key-manager argument. The supplied specification states that an API-valid null initialization does not directly satisfy its required non-null manager provenance predicates.

- **The DEBUG and UNSECURE branch's trust manager performs certificate rejection checks and its hostname verifier accepts only acceptable hostnames.**
  The branch uses a trust manager whose client and server trust-check methods are empty and configures a hostname-verifier lambda that always returns true.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Retain the provider-selected generic SSLContext("TLS") and filter only explicit legacy protocol names from the provider's enabled protocol set on each derived connection/socket. Do not construct a TLSv1.2/TLSv1.3 closed allowlist; retain unknown future TLS protocol names and fail closed on an empty acceptable set.

- HttpClientFactory.createHttpClient imports javax.net.ssl.SSLContext and, in its DEBUG and UNSECURE branch, invokes SSLContext.getInstance with the literal argument "TLS" followed by init on the resulting sslContext.
- The supplied SSLContextSpec requires the first argument of a matching SSLContext.getInstance call to be exactly "TLSv1.2" or "TLSv1.3", requires Get before Init, requires provenance predicates for all three init arguments, and forbids getDefault().
- An SSLContext factory algorithm name does not by itself establish the enabled protocols on a derived connection or the protocol negotiated in a TLS handshake.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-006

**Strategy:** Retain the provider-selected generic SSLContext("TLS") and filter only explicit legacy protocol names from the provider's enabled protocol set on each derived connection/socket. Do not construct a TLSv1.2/TLSv1.3 closed allowlist; retain unknown future TLS protocol names and fail closed on an empty acceptable set.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/SSLContext.html) — SSLContext is an engine class for secure socket protocols. It is initialized with key managers, trust managers, and a SecureRandom source, and it creates SSLSocketFactory, SSLServerSocketFactory, and SSLEngine objects. Its getProtocol() method returns the protocol name supplied to getInstance().
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html#sslcontext-algorithms) — TLS is a documented standard SSLContext algorithm name meaning support for some version of TLS and possibly other SSL/TLS versions. TLSv1.2 and TLSv1.3 are separately documented version-specific names, each of which may also support other SSL/TLS versions.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-secure-socket-extension-jsse-reference-guide.html) — An SSLContext implementation returned for a requested protocol can support other protocols; enabled protocols on the created SSLSocket, SSLServerSocket, or SSLEngine control the protocols enabled for a connection. The guide also documents TLS 1.3 compatibility differences and advises against protocol fallback unless it is necessary and understood.
- [official](https://docs.oracle.com/javase/8/docs/api/javax/net/ssl/SSLContext.html) — Java SE 8 required support for TLSv1 and directs readers to release documentation for other supported algorithms.
- [official](https://developer.android.com/about/versions/10/behavior-changes-all#tls-1.3) — Android documents TLS 1.3 as enabled by default for TLS connections on Android 10 and documents per-connection enabled-protocol control and TLS version negotiation.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SSLContext.crysl) — The rule declares `SPEC javax.net.ssl.SSLContext`; defines `getInstance(protocol)` and `getInstance(protocol, _)` as the Get event; and constrains `protocol in {"TLSv1.2", "TLSv1.3"}`. It also defines init and createSSLEngine events, requires predicates for the init arguments, orders `Get, Init, Engine?`, and forbids `getDefault() => Get`.
