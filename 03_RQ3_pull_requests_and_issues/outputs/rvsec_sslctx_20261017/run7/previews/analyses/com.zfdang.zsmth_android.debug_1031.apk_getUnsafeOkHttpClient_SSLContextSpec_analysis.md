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

The resolved SSLContext.getInstance call in getUnsafeOkHttpClient uses literal "SSL", violating the reported SSLContextSpec argument constraint requiring TLSv1.2 or TLSv1.3.

## Confirmed facts

- The reviewed getUnsafeOkHttpClient method invokes the resolved javax.net.ssl.SSLContext.getInstance method with the literal algorithm selector "SSL".
- The reviewed SSLContextSpec constrains the requested SSLContext selector literal and does not establish the enabled or negotiated protocol of a connection.
- The reviewed client configuration supplies a TrustManager that does not validate server certificate chains and a HostnameVerifier that accepts every hostname.
- The client returned by getUnsafeOkHttpClient reaches a classified network consumer.
- The SSLContext algorithm name "SSL" alone does not identify a single enabled or negotiated wire-protocol version.
- The detector contract represented by SSLContextSpec is not runtime-equivalent to a determination of enabled or negotiated TLS protocols.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which protocols are enabled on the actual connection objects derived from this client?
- Which protocol is negotiated during completed TLS handshakes?
- Does the locally constructed TrustManager[] meet the detector's generatedTrustManagers provenance predicate?
- Does the SecureRandom construction meet the detector's randomized provenance predicate?
- Which JSSE provider, Android platform version, security properties, and endpoint capabilities apply at runtime?

## Predicate assessment

### `The SSLContext getInstance protocol argument is one of TLSv1.2 or TLSv1.3 as required by SSLContextSpec.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The reviewed method invokes the resolved javax.net.ssl.SSLContext.getInstance with the literal "SSL". SSLContextSpec requires the first Get argument to be exactly "TLSv1.2" or "TLSv1.3".

### `The SSLContext Get event occurs before the Init event on the reviewed sslContext value.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SEQ-001. The source assigns SSLContext.getInstance("SSL") to sslContext and subsequently invokes sslContext.init(...). The observed method sequence is Get followed by Init.

### `The KeyManager[] argument supplied to SSLContext.init has the generatedKeyManagers provenance required by SSLContextSpec.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The reviewed call supplies null as its KeyManager[] argument. The specification states that API-valid null initialization cannot directly satisfy its required non-null manager provenance predicates.

### `The TrustManager[] argument supplied to SSLContext.init has the generatedTrustManagers provenance required by SSLContextSpec.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source supplies trustAllCerts, a locally constructed TrustManager array. The supplied evidence does not establish the specification's generatedTrustManagers provenance predicate for that array.

### `The SecureRandom argument supplied to SSLContext.init has the randomized provenance required by SSLContextSpec.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source passes new java.security.SecureRandom(), but the supplied evidence does not establish the CrySL randomized predicate-producing trace required by the specification.

### `The reviewed method's SSLContext trace avoids SSLContext.getDefault().` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The complete reviewed method constructs its context with SSLContext.getInstance("SSL") and contains no SSLContext.getDefault() invocation.

### `The TrustManager supplied to the reviewed SSLContext rejects server certificate chains that it does not trust.` — violated (the requirement does not hold)

Evidence IDs: SRC-001. The X509TrustManager implementation supplied in trustAllCerts has an empty checkServerTrusted method body, so it does not reject an untrusted server chain in that method.

### `The HostnameVerifier configured on the reviewed OkHttpClient verifies the requested host name against the TLS session.` — violated (the requirement does not hold)

Evidence IDs: SRC-001. The configured HostnameVerifier.verify implementation unconditionally returns true.

### `The enabled protocols on connections made by the reviewed client exclude deprecated SSL and TLS protocol versions.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-003. The reviewed source contains no enabled-protocol configuration, and the SSLContext selector does not establish a derived socket's enabled protocol list.

### `Connections made by the reviewed client negotiate only acceptable TLS protocol versions.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-004. No handshake evidence or completed-session protocol is supplied. The SSLContext algorithm selector is distinct from the protocol negotiated by an individual connection.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The KeyManager[] argument supplied to SSLContext.init has the generatedKeyManagers provenance required by SSLContextSpec.**
  The reviewed call supplies null as its KeyManager[] argument. The specification states that API-valid null initialization cannot directly satisfy its required non-null manager provenance predicates.

- **The TrustManager supplied to the reviewed SSLContext rejects server certificate chains that it does not trust.**
  The X509TrustManager implementation supplied in trustAllCerts has an empty checkServerTrusted method body, so it does not reject an untrusted server chain in that method.

- **The HostnameVerifier configured on the reviewed OkHttpClient verifies the requested host name against the TLS session.**
  The configured HostnameVerifier.verify implementation unconditionally returns true.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Replace the "SSL" selector with negotiating "TLS" rather than pinning TLSv1.2 or TLSv1.3; retain OkHttp 4.12.0's default protocol configuration and add no protocol filter. Restore certificate and hostname validation by using a composite X509TrustManager that accepts chains trusted by either the platform-default trust store or a KeyStore containing the pipeline-provided ISRG Root X1 resource, pass that same manager with the socket factory to OkHttp, and leave OkHttp's default hostname verifier in place. The supplied trust-anchor file is referenced but not edited. This preserves negotiation and permits future protocol support, but does not satisfy the CrySL rule's exact TLSv1.2/TLSv1.3 selector predicate.

- The reviewed getUnsafeOkHttpClient method invokes the resolved javax.net.ssl.SSLContext.getInstance method with the literal algorithm selector "SSL".
- The reviewed SSLContextSpec constrains the requested SSLContext selector literal and does not establish the enabled or negotiated protocol of a connection.
- The reviewed client configuration supplies a TrustManager that does not validate server certificate chains and a HostnameVerifier that accepts every hostname.
- The client returned by getUnsafeOkHttpClient reaches a classified network consumer.
- The SSLContext algorithm name "SSL" alone does not identify a single enabled or negotiated wire-protocol version.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: tls-claim-001, tls-claim-002, tls-claim-003, tls-claim-004, tls-claim-005

**Strategy:** Replace the "SSL" selector with negotiating "TLS" rather than pinning TLSv1.2 or TLSv1.3; retain OkHttp 4.12.0's default protocol configuration and add no protocol filter. Restore certificate and hostname validation by using a composite X509TrustManager that accepts chains trusted by either the platform-default trust store or a KeyStore containing the pipeline-provided ISRG Root X1 resource, pass that same manager with the socket factory to OkHttp, and leave OkHttp's default hostname verifier in place. The supplied trust-anchor file is referenced but not edited. This preserves negotiation and permits future protocol support, but does not satisfy the CrySL rule's exact TLSv1.2/TLSv1.3 selector predicate.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/SSLContext.html) — SSLContext API semantics, initialization semantics, and required Java-platform algorithms.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html#sslcontext-algorithms) — `SSL` is a documented algorithm name and selector names do not alone identify the wire protocol version.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/SSLSocket.html) — Enabled protocols are separate from the SSLContext algorithm selector.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/SSLSession.html) — The actual completed-session protocol is a distinct API value.
- [official](https://developer.android.com/privacy-and-security/security-ssl) — Do not weaken certificate or hostname validation; Android 10+ TLS 1.3 default behavior and TLSv1.2 selector behavior.
- [official](https://developer.android.com/reference/javax/net/ssl/SSLContext) — Android availability: TLS API 1+, SSL API 10+, TLSv1.2 API 16+, TLSv1.3 API 29+.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SSLContext.crysl) — Exact CrySL matching clause and predicate governing `javax.net.ssl.SSLContext`.
