<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `getUnsafeOkHttpClient`

**Project:** `com.zfdang.zsmth_android.debug_1031.apk`  
**Class:** `com.zfdang.zsmth_android.newsmth.SMTHHelper`  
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

The reported constraint violation is caused by the governed javax.net.ssl.SSLContext.getInstance call using the literal "SSL", whereas the verified SSLContextSpec Get constraint permits only "TLSv1.2" or "TLSv1.3" (CLAIM-001, CLAIM-002).

## Confirmed facts

- getUnsafeOkHttpClient invokes javax.net.ssl.SSLContext.getInstance with the literal "SSL" and invokes init on the resulting sslContext.
- The verified SSLContextSpec accepts only "TLSv1.2" and "TLSv1.3" as the Get-event protocol values, requires Get followed by Init, requires the three init-argument provenance predicates, and forbids getDefault().
- The custom X509TrustManager used by the reviewed method has empty client- and server-certificate trust-check implementations, and the configured HostnameVerifier returns true for every input.
- The SSLContext algorithm-name selector is distinct from enabled protocols and from the protocol of a completed TLS session; therefore, the selector does not establish the negotiated wire protocol.
- The returned client is incorporated into SMTHHelper.mHttpClient and is classified as reaching network use.
- The SSLContextSpec detector contract is not runtime-equivalent to a determination of enabled or negotiated TLS versions or of sound certificate and hostname validation.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether trustAllCerts satisfies the CrySL generatedTrustManagers[tm] predicate.
- Whether the explicit SecureRandom construction satisfies the CrySL randomized[random] predicate.
- Which protocols the derived OkHttp/JSSE connection objects enable at runtime.
- Which TLS protocol is negotiated for actual connections.
- Which provider, platform security settings, and endpoint capabilities apply at runtime.
- Whether all runtime consumers of mHttpClient use the same TLS connection configuration path.

## Predicate assessment

### `The reviewed SSLContext trace initializes the SSLContext after obtaining it.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SEQ-001. The method assigns SSLContext.getInstance("SSL") to sslContext and then invokes sslContext.init(...) in source order.

### `The SSLContext getInstance protocol argument is exactly "TLSv1.2" or "TLSv1.3".` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, WEB-007. The bound javax.net.ssl.SSLContext call uses the literal "SSL", while the verified SSLContextSpec accepts only "TLSv1.2" and "TLSv1.3" for its Get event.

### `The KeyManager[] argument passed to SSLContext.init satisfies generatedKeyManagers[km].` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The init call passes null as its KeyManager[] argument. The specification states that API-valid null initialization does not satisfy its required manager provenance predicate.

### `The TrustManager[] argument passed to SSLContext.init satisfies generatedTrustManagers[tm].` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The method passes trustAllCerts, an array constructed around an anonymous X509TrustManager. The supplied evidence does not establish the CrySL generatedTrustManagers provenance predicate for that array.

### `The SecureRandom argument passed to SSLContext.init satisfies randomized[random].` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The method passes new java.security.SecureRandom(), but the supplied source and specification do not establish the CrySL randomized[random] provenance predicate.

### `The reviewed method's SSLContext trace contains no SSLContext.getDefault() call.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The complete supplied method body constructs its context with SSLContext.getInstance("SSL") and contains no getDefault invocation.

### `The TrustManager configured on the returned OkHttpClient validates server certificate chains.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, WEB-005. The X509TrustManager supplied to sslContext.init has an empty checkServerTrusted implementation, and that manager's socket factory and manager instance are supplied to the OkHttpClient builder.

### `The hostname verifier configured on the returned OkHttpClient accepts a host only when hostname verification succeeds.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, WEB-005. The configured HostnameVerifier implementation returns true unconditionally, and it is installed on the OkHttpClient builder.

### `The connection objects derived from this SSLContext enable only acceptable protocol versions.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-003. The supplied source configures neither SSLSocket.setEnabledProtocols nor SSLParameters.setProtocols on a derived connection object. The SSLContext selector alone does not establish enabled protocols.

### `Connections using the returned client negotiate only acceptable TLS protocol versions.` — unknown (the evidence does not decide)

Evidence IDs: SPEC-001, WEB-002, WEB-004. No enabled-protocol configuration, selected provider behavior, peer capability evidence, or completed handshake/session evidence is supplied. The SSLContext algorithm selector is not itself a negotiated-protocol guarantee.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The KeyManager[] argument passed to SSLContext.init satisfies generatedKeyManagers[km].**
  The init call passes null as its KeyManager[] argument. The specification states that API-valid null initialization does not satisfy its required manager provenance predicate.

- **The TrustManager configured on the returned OkHttpClient validates server certificate chains.**
  The X509TrustManager supplied to sslContext.init has an empty checkServerTrusted implementation, and that manager's socket factory and manager instance are supplied to the OkHttpClient builder.

- **The hostname verifier configured on the returned OkHttpClient accepts a host only when hostname verification succeeds.**
  The configured HostnameVerifier implementation returns true unconditionally, and it is installed on the OkHttpClient builder.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Replace the "SSL" SSLContext selector with "TLS" rather than pinning TLSv1.2 or TLSv1.3, preserving provider negotiation and TLS 1.3 availability. Restore certificate validation with a composite X509TrustManager that accepts chains trusted by either the platform-default trust store or the bundled ISRG Root X1 anchor; remove the unconditional HostnameVerifier and retain the client's default hostname verification.

- getUnsafeOkHttpClient invokes javax.net.ssl.SSLContext.getInstance with the literal "SSL" and invokes init on the resulting sslContext.
- The verified SSLContextSpec accepts only "TLSv1.2" and "TLSv1.3" as the Get-event protocol values, requires Get followed by Init, requires the three init-argument provenance predicates, and forbids getDefault().
- The custom X509TrustManager used by the reviewed method has empty client- and server-certificate trust-check implementations, and the configured HostnameVerifier returns true for every input.
- The returned client is incorporated into SMTHHelper.mHttpClient and is classified as reaching network use.
- The SSLContextSpec detector contract is not runtime-equivalent to a determination of enabled or negotiated TLS versions or of sound certificate and hostname validation.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLAIM-001, CLAIM-002, CLAIM-003, CLAIM-005, CLAIM-006

**Strategy:** Replace the "SSL" SSLContext selector with "TLS" rather than pinning TLSv1.2 or TLSv1.3, preserving provider negotiation and TLS 1.3 availability. Restore certificate validation with a composite X509TrustManager that accepts chains trusted by either the platform-default trust store or the bundled ISRG Root X1 anchor; remove the unconditional HostnameVerifier and retain the client's default hostname verification.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/SSLContext.html) — SSLContext API semantics, initialization semantics, and required Java-platform algorithms.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html#sslcontext-algorithms) — `SSL` is a documented algorithm name and selector names do not alone identify the wire protocol version.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/SSLSocket.html) — Enabled protocols are separate from the SSLContext algorithm selector.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/SSLSession.html) — The actual completed-session protocol is a distinct API value.
- [official](https://developer.android.com/privacy-and-security/security-ssl) — Do not weaken certificate or hostname validation; Android 10+ TLS 1.3 default behavior and TLSv1.2 selector behavior.
- [official](https://developer.android.com/reference/javax/net/ssl/SSLContext) — Android availability: TLS API 1+, SSL API 10+, TLSv1.2 API 16+, TLSv1.3 API 29+.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SSLContext.crysl) — Exact CrySL matching clause and predicate governing `javax.net.ssl.SSLContext`.
