<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `buildSSLFactory`

**Project:** `com.zhangke.fread.debug_109000.apk`  
**Class:** `com.zhangke.framework.architect.http.GlobalOkHttpClient`  
**Specification:** `SSLContextSpec`  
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

expecting one of TLSV1.2,TLSV1.3,TLS but found SSL

## Confirmed cause

The governed SSLContext.getInstance call uses literal "SSL", which violates the reported protocol-selector constraint, and the jointly reported default SSLParameters assignment explicitly supplies SSLv3. The latter assignment is made on a default-parameters copy and therefore is not an effective endpoint-protocol control; endpoint filtering must instead occur on sockets created for the OkHttp client.

## Confirmed facts

- The reviewed method calls SSLContext.getInstance with the literal protocol selector "SSL".
- The runtime detector measurement recorded SSL as the value reaching the governed call in two clean-emulator runs.
- The source initializes the locally created SSLContext after obtaining it, passing null key managers, an array containing a TrustManagerFactory-produced X509TrustManager, and null SecureRandom.
- The reviewed source configures the SSLContext default SSLParameters protocol list to SSLv3.
- The socket factory and trust manager returned by buildSSLFactory are supplied to the OkHttp client builder.
- The OkHttp client builder configures a hostname verifier that accepts every hostname.
- The SSLContextSpec selector constraint and runtime TLS security properties are not equivalent: the specification checks a requested SSLContext protocol name, while enabled and negotiated protocols are configured and observed on derived endpoints.
- The supplied evidence does not establish the actual enabled protocol set or negotiated protocol for any connection created through this client.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which protocols are effectively enabled on sockets created from the configured OkHttp client.
- Which protocol is negotiated with each actual peer connection.
- Whether the TrustManagerFactory-derived trust manager satisfies the static generatedTrustManagers predicate.
- Which Android/JSSE provider and platform version map the SSL selector and default SSLParameters configuration to endpoint behavior.
- Whether certificate-chain validation succeeds appropriately for actual peers despite the accepting hostname verifier.

## Predicate assessment

### `The SSLContext protocol selector passed to the governed getInstance call is one of TLSv1.2 or TLSv1.3.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The reviewed method passes the literal "SSL" to SSLContext.getInstance. The verified SSLContextSpec constraint admits only TLSv1.2 or TLSv1.3, and the runtime measurement recorded SSL at the governed call.

### `The governed SSLContext getInstance event occurs before its init event on the local sslContext value.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source creates sslContext with SSLContext.getInstance("SSL") and subsequently invokes sslContext.init(...). This follows the Get → Init portion of the specified order.

### `The KeyManager[] argument supplied to SSLContext.init is generated key-manager material required by SSLContextSpec.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source supplies null as the KeyManager[] argument. The specification states that an API-valid null init argument does not satisfy its required generatedKeyManagers predicate.

### `The TrustManager[] argument supplied to SSLContext.init is established as generated trust-manager material required by SSLContextSpec.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source obtains an X509TrustManager from a TrustManagerFactory initialized with a null KeyStore and wraps it in an array, but the supplied evidence does not define or establish the CrySL generatedTrustManagers provenance predicate for that value.

### `The SecureRandom argument supplied to SSLContext.init is randomized material required by SSLContextSpec.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source supplies null as the SecureRandom argument. The specification distinguishes API-valid null initialization from satisfaction of its randomized[random] required predicate.

### `The context default SSLParameters protocol list excludes SSLv3.` — violated (the requirement does not hold)

Evidence IDs: SRC-001. The source assigns arrayOf("SSLv3") to sslContext.defaultSSLParameters.protocols, so the configured default SSLParameters protocol list contains SSLv3 rather than excluding it.

### `The OkHttp client created by createBuilder performs hostname verification.` — violated (the requirement does not hold)

Evidence IDs: SRC-001. The source configures hostnameVerifier with a lambda that ignores both inputs and returns true, so it does not verify the peer hostname.

### `The actual connections using this client exclude SSLv3, TLS 1.0, and TLS 1.1 from their enabled and negotiated protocol versions.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-002, WEB-008, WEB-009, WEB-010. The source-level SSLContext selector and default SSLParameters assignment do not establish the provider's effective socket protocol list or any handshake result. Enabled and negotiated protocols require endpoint and runtime evidence.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The KeyManager[] argument supplied to SSLContext.init is generated key-manager material required by SSLContextSpec.**
  The source supplies null as the KeyManager[] argument. The specification states that an API-valid null init argument does not satisfy its required generatedKeyManagers predicate.

- **The SecureRandom argument supplied to SSLContext.init is randomized material required by SSLContextSpec.**
  The source supplies null as the SecureRandom argument. The specification distinguishes API-valid null initialization from satisfaction of its randomized[random] required predicate.

- **The OkHttp client created by createBuilder performs hostname verification.**
  The source configures hostnameVerifier with a lambda that ignores both inputs and returns true, so it does not verify the peer hostname.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Replace only SSLContext.getInstance("SSL") with the negotiating "TLS" selector, preserving the existing trust-manager and hostname-verifier configuration. Remove the SSLv3 assignment made through defaultSSLParameters because that accessor returns a copy and changing the copy does not configure sockets. At the SSLSocketFactory boundary used by the OkHttp builder, preserve each socket's provider-enabled protocol set except remove SSLv3, TLSv1, and TLSv1.1; retain TLSv1.2, TLSv1.3, and any future provider-enabled protocol names, and fail closed if no protocol remains. This keeps protocol negotiation rather than pinning a closed TLS-version allowlist.

- The reviewed method calls SSLContext.getInstance with the literal protocol selector "SSL".
- The runtime detector measurement recorded SSL as the value reaching the governed call in two clean-emulator runs.
- The reviewed source configures the SSLContext default SSLParameters protocol list to SSLv3.
- The socket factory and trust manager returned by buildSSLFactory are supplied to the OkHttp client builder.
- The SSLContextSpec selector constraint and runtime TLS security properties are not equivalent: the specification checks a requested SSLContext protocol name, while enabled and negotiated protocols are configured and observed on derived endpoints.
- The supplied evidence does not establish the actual enabled protocol set or negotiated protocol for any connection created through this client.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLAIM-001, CLAIM-002, CLAIM-004, CLAIM-005, CLAIM-007, CLAIM-008

**Strategy:** Replace only SSLContext.getInstance("SSL") with the negotiating "TLS" selector, preserving the existing trust-manager and hostname-verifier configuration. Remove the SSLv3 assignment made through defaultSSLParameters because that accessor returns a copy and changing the copy does not configure sockets. At the SSLSocketFactory boundary used by the OkHttp builder, preserve each socket's provider-enabled protocol set except remove SSLv3, TLSv1, and TLSv1.1; retain TLSv1.2, TLSv1.3, and any future provider-enabled protocol names, and fail closed if no protocol remains. This keeps protocol negotiation rather than pinning a closed TLS-version allowlist.

## External sources

- [official](https://docs.oracle.com/en/java/javase/27/docs/api/java.base/javax/net/ssl/SSLContext.html) — SSLContext governs a secure-socket-protocol implementation and the protocol-name argument is a requested context protocol name, not a handshake result.
- [official](https://docs.oracle.com/en/java/javase/27/security/java-secure-socket-extension-jsse-reference-guide.html) — Enabled protocol settings and negotiated wire behavior are separate from the SSLContext getInstance algorithm name.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — SSL and TLS are documented standard SSLContext algorithm names and are broad algorithm identifiers rather than proof of a negotiated version.
- [official](https://docs.oracle.com/javase/7/docs/technotes/guides/security/enhancements-7.html) — Oracle documented TLS 1.2 support in SunJSSE beginning with Java SE 7.
- [official](https://docs.oracle.com/en/java/javase/24/migrate/security-updates.html) — Oracle documents TLS 1.3 as enabled by default in JDK 11.
- [official](https://www.oracle.com/java/technologies/javase/8u261-relnotes.html) — JDK 8u261 added TLS 1.3 support and documented default client-endpoint behavior for SSL and TLS contexts.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SSLContext.crysl) — The rule is scoped to javax.net.ssl.SSLContext and contains the exact event and constraint clauses quoted above.
- [official](https://www.rfc-editor.org/rfc/rfc7568.html) — SSLv3 MUST NOT be used and SSLv3 negotiation MUST NOT be permitted.
- [official](https://www.rfc-editor.org/rfc/rfc8996.html) — TLS 1.0 and TLS 1.1 MUST NOT be used and negotiation of those versions MUST NOT be permitted.
- [official](https://www.rfc-editor.org/rfc/rfc9325.html) — Implementations MUST support TLS 1.2 and MUST NOT negotiate SSLv3, TLS 1.0, or TLS 1.1.
- [official](https://docs.oracle.com/en/java/javase/12/docs/specs/security/standard-names.html) — `SSL` and `TLS` are `SSLContext` algorithm names that support some version of their respective protocol family and may support other SSL/TLS versions.
- [official](https://developer.android.com/reference/javax/net/ssl/SSLContext) — `SSLContext.getInstance(String)` requests an `SSLContext` implementation from an installed provider.
