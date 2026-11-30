<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `buildSSLFactory`

**Project:** `com.zhangke.fread.debug_109000.apk`  
**Class:** `com.zhangke.framework.architect.http.GlobalOkHttpClient`  
**Specification:** `SSLContextSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_FALSE_POSITIVE`

## Interpretation

This finding is classified as a confirmed false positive, not an unresolved unknown, because the reviewed source matches a shape the rule's own verified specification documents as one it reports wrongly. The literal violation may well hold: that is what the documented shape predicts, and the reported code may be the recommended practice for its platform. No change is proposed: SSLContext.getInstance("TLS") followed by downstream SSLEngine, SSLSocket, or SSLParameters configuration that restricts enabled protocols to TLSv1.2 and TLSv1.3. The rule still rejects the factory argument because it is not one of its two exact literals.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `complete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of TLSV1.2,TLSV1.3,TLS but found SSL

## Confirmed cause

The javax.net.ssl.SSLContext call in buildSSLFactory uses the literal "SSL", which violates the verified SSLContextSpec constraint requiring the getInstance protocol argument to be exactly "TLSv1.2" or "TLSv1.3".

## Confirmed facts

- The reviewed source calls SSLContext.getInstance with the literal "SSL" and initializes the resulting sslContext with null KeyManager[] and SecureRandom arguments plus a one-element TrustManager array.
- The verified SSLContextSpec constrains the getInstance protocol argument to exactly "TLSv1.2" or "TLSv1.3", requires generated manager and randomness predicates for init, and forbids getDefault().
- The source assigns arrayOf("SSLv3") to protocols on the SSLParameters object obtained from sslContext.defaultSSLParameters.
- The OkHttp builder produced by createBuilder receives both the socket factory and trust manager from buildSSLFactory and configures a hostname-verifier lambda that always returns true.
- The SSLContext selector and the source-level parameter assignment do not establish the effective enabled protocols or the protocol negotiated by a particular connection.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the default SSLParameters object modified in buildSSLFactory governs the enabled protocols of sockets used by this OkHttp configuration.
- Which protocols are actually enabled and negotiated for each runtime connection.
- Whether the TrustManagerFactory-derived manager satisfies generatedTrustManagers[tm] under the detector's exact rule set and whether it validates all presented certificate chains correctly at runtime.
- Which Android versions, JSSE providers, security properties, and endpoint capabilities apply to deployments using this client.
- Why the reported detector presentation admits a different-looking set of values than the verified raw SSLContext CrySL rule.

## Predicate assessment

### `The SSLContext getInstance protocol argument is exactly one of "TLSv1.2" or "TLSv1.3".` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The reviewed source calls SSLContext.getInstance("SSL"). The verified SSLContextSpec accepts only the two stated exact strings.

### `The governed SSLContext initialization occurs after getInstance on the same sslContext value.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source assigns sslContext from SSLContext.getInstance("SSL") and subsequently calls sslContext.init(...). The preceding TrustManagerFactory.init call has a different receiver and is not the SSLContext Init event.

### `The KeyManager[] argument to sslContext.init satisfies generatedKeyManagers[km].` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The KeyManager[] argument is null. The specification states that null initialization arguments are API-valid but cannot directly satisfy its required non-null provenance predicates.

### `The TrustManager[] argument to sslContext.init satisfies generatedTrustManagers[tm].` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source obtains a TrustManager from TrustManagerFactory and passes it in a one-element array, but supplied evidence does not include the required predicate-producing TrustManagerFactory trace or establish this CrySL provenance predicate.

### `The SecureRandom argument to sslContext.init satisfies randomized[random].` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The SecureRandom argument is null. The specification states that null initialization arguments are API-valid but cannot directly satisfy its required non-null provenance predicates.

### `The SSLContext trace avoids SSLContext.getDefault().` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. No getDefault call appears in the supplied buildSSLFactory source, but the supplied scope does not establish absence from all relevant TLS traces or the repository.

### `The configured hostname-verifier result is contingent on the hostname and SSL session it receives.` — violated (the requirement does not hold)

Evidence IDs: SRC-001. The builder configures hostnameVerifier with a lambda whose parameters are unused and whose result is always true.

### `The SSLParameters object returned by sslContext.defaultSSLParameters is assigned a protocol array that excludes SSLv3.` — violated (the requirement does not hold)

Evidence IDs: SRC-001. The source assigns arrayOf("SSLv3") to sslContext.defaultSSLParameters.protocols.

### `The effective enabled protocols on connections created from the configured socket factory exclude legacy protocols.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-003. The source assigns SSLv3 to an SSLParameters object obtained from the context, but does not establish how OkHttp or a derived socket applies those parameters, nor provide the actual enabled-protocol list.

### `Each actual TLS handshake using this configuration negotiates an acceptable protocol version.` — unknown (the evidence does not decide)

Evidence IDs: SPEC-001, WEB-004. Neither source configuration nor an SSLContext selector establishes a negotiated session protocol. No handshake or SSLSession evidence is supplied.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The KeyManager[] argument to sslContext.init satisfies generatedKeyManagers[km].**
  The KeyManager[] argument is null. The specification states that null initialization arguments are API-valid but cannot directly satisfy its required non-null provenance predicates.

- **The SecureRandom argument to sslContext.init satisfies randomized[random].**
  The SecureRandom argument is null. The specification states that null initialization arguments are API-valid but cannot directly satisfy its required non-null provenance predicates.

- **The configured hostname-verifier result is contingent on the hostname and SSL session it receives.**
  The builder configures hostnameVerifier with a lambda whose parameters are unused and whose result is always true.

- **The SSLParameters object returned by sslContext.defaultSSLParameters is assigned a protocol array that excludes SSLv3.**
  The source assigns arrayOf("SSLv3") to sslContext.defaultSSLParameters.protocols.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not pin SSLContext to TLSv1.2 or TLSv1.3 merely to satisfy the CrySL literal whitelist: either choice excludes support for the other version. Retain protocol negotiation by changing the generic selector from "SSL" to "TLS" (the same context on the wire) and, only if authorized, constrain enabled protocols on the actual sockets to an allowlist that retains both TLSv1.2 and TLSv1.3. This forward-compatible strategy intentionally does not satisfy the rule's exact-selector predicate.

- The reviewed source calls SSLContext.getInstance with the literal "SSL" and initializes the resulting sslContext with null KeyManager[] and SecureRandom arguments plus a one-element TrustManager array.
- The verified SSLContextSpec constrains the getInstance protocol argument to exactly "TLSv1.2" or "TLSv1.3", requires generated manager and randomness predicates for init, and forbids getDefault().
- The SSLContext selector and the source-level parameter assignment do not establish the effective enabled protocols or the protocol negotiated by a particular connection.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-005

**Strategy:** Do not pin SSLContext to TLSv1.2 or TLSv1.3 merely to satisfy the CrySL literal whitelist: either choice excludes support for the other version. Retain protocol negotiation by changing the generic selector from "SSL" to "TLS" (the same context on the wire) and, only if authorized, constrain enabled protocols on the actual sockets to an allowlist that retains both TLSv1.2 and TLSv1.3. This forward-compatible strategy intentionally does not satisfy the rule's exact-selector predicate.

## External sources

- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/javax/net/ssl/SSLContext.html) — `SSLContext` is a secure-socket protocol context selected by `getInstance` and initialized with `init`; it supplies SSL factories and engines.
- [official](https://docs.oracle.com/en/java/javase/17/docs/specs/security/standard-names.html) — `SSL` and `TLS` are documented standard `SSLContext` algorithm names with potentially version-flexible support.
- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/javax/net/ssl/SSLParameters.html) — `SSLParameters.setProtocols(String[])` is the documented parameters API for enabled-protocol configuration.
- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/javax/net/ssl/SSLSession.html) — `SSLSession.getProtocol()` returns the protocol used for the session.
- [official](https://developer.android.com/about/versions/10/behavior-changes-all) — Android documents `TLSv1.2` selection or per-connection protocol configuration when TLS 1.3 must be disabled on Android 10 and later.
- [official](https://developer.android.com/reference/javax/net/ssl/SSLContext) — Android documents API-level availability for `TLS`, `TLSv1.2`, `TLSv1.3`, and `SSL` selectors.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SSLContext.crysl) — The raw rule scopes itself to `javax.net.ssl.SSLContext`, declares its events and requirements, and constrains `protocol` to exactly `TLSv1.2` or `TLSv1.3`.
