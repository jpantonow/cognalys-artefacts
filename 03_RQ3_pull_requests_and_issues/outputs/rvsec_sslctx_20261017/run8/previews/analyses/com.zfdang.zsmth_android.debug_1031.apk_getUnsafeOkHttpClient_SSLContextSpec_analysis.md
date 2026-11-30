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

The reported constraint violation is caused by the resolved javax.net.ssl.SSLContext.getInstance call receiving the literal "SSL", while SSLContextSpec requires its Get event's protocol argument to satisfy its TLS-version literal constraint [CLM-001, CLM-005].

## Confirmed facts

- The reviewed getUnsafeOkHttpClient method invokes javax.net.ssl.SSLContext.getInstance("SSL").
- The reviewed method initializes that SSLContext with null key managers, trustAllCerts, and a newly constructed SecureRandom.
- The custom X509TrustManager used by the reviewed method has empty checkClientTrusted and checkServerTrusted implementations.
- The OkHttpClient returned by the reviewed method is configured with a HostnameVerifier whose verify method always returns true.
- SSLContextSpec applies to javax.net.ssl.SSLContext and requires the requested protocol literal to be TLSv1.2 or TLSv1.3, Get before Init, the three required init-argument predicates, and avoidance of getDefault().
- The SSLContext algorithm selector is not by itself evidence of the enabled protocol list or the protocol negotiated in a completed TLS session.
- The returned client is used to initialize SMTHHelper.mHttpClient and has a resolved network consumer.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which TLS versions are enabled on connection objects created from the configured SSLSocketFactory.
- Which TLS protocol versions are negotiated with the application's actual peers.
- Which provider, Android release, security properties, and disabled-algorithm settings apply at runtime.
- Whether SSLContextSpec's generatedTrustManagers and randomized predicates are established by analyzer-recognized provenance traces.
- Whether a deployed connection reaches the reviewed client on every relevant networking path.

## Predicate assessment

### `The reviewed SSLContext getInstance protocol argument is exactly "TLSv1.2" or "TLSv1.3", as required by SSLContextSpec.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The resolved javax.net.ssl.SSLContext call supplies the literal "SSL", which is outside the specification's exact allowed set.

### `The reviewed SSLContext trace performs Get before Init on the same sslContext value.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SEQ-001. The source assigns SSLContext.getInstance("SSL") to sslContext and subsequently invokes sslContext.init(...).

### `The reviewed SSLContext initialization supplies a KeyManager[] that satisfies SSLContextSpec's generatedKeyManagers predicate.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The init call supplies null as its KeyManager[] argument. The specification states that a null-argument initialization is API-valid but cannot directly satisfy its required non-null provenance predicates.

### `The reviewed SSLContext initialization supplies a TrustManager[] that satisfies SSLContextSpec's generatedTrustManagers predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source supplies trustAllCerts, but the supplied evidence does not establish a predicate-producing TrustManager generation trace recognized by SSLContextSpec.

### `The reviewed SSLContext initialization supplies a SecureRandom that satisfies SSLContextSpec's randomized predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source passes new java.security.SecureRandom(), but the supplied evidence does not establish the CrySL predicate-producing trace required for randomized[random].

### `The reviewed method's SSLContext trace avoids SSLContext.getDefault().` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The complete supplied target source shows getInstance("SSL") and init(...) in getUnsafeOkHttpClient and no SSLContext.getDefault() invocation in that method.

### `The TrustManager installed into the returned OkHttpClient validates server certificate chains.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, WEB-005. checkServerTrusted has an empty body, and this TrustManager is supplied to sslContext.init and then passed to OkHttpClient.Builder.sslSocketFactory.

### `The hostname verifier installed into the returned OkHttpClient validates the requested hostname against the TLS session.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, WEB-005. The configured HostnameVerifier.verify method unconditionally returns true.

### `Connections using the derived socket factory enable only non-deprecated TLS protocol versions.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-003. The SSLContext selector is distinct from enabled protocols, and the supplied source contains no enabled-protocol configuration for derived sockets or SSLParameters.

### `Connections using the derived socket factory negotiate only non-deprecated TLS protocol versions.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-004. No completed TLS handshake or SSLSession protocol evidence is supplied. The SSLContext algorithm argument alone does not establish the negotiated protocol.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The reviewed SSLContext initialization supplies a KeyManager[] that satisfies SSLContextSpec's generatedKeyManagers predicate.**
  The init call supplies null as its KeyManager[] argument. The specification states that a null-argument initialization is API-valid but cannot directly satisfy its required non-null provenance predicates.

- **The TrustManager installed into the returned OkHttpClient validates server certificate chains.**
  checkServerTrusted has an empty body, and this TrustManager is supplied to sslContext.init and then passed to OkHttpClient.Builder.sslSocketFactory.

- **The hostname verifier installed into the returned OkHttpClient validates the requested hostname against the TLS session.**
  The configured HostnameVerifier.verify method unconditionally returns true.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Use the policy-selected negotiating selector "TLS" rather than pinning TLSv1.2 or TLSv1.3, and preserve protocol negotiation without adding an enabled-protocol filter. Restore certificate validation with a composite X509TrustManager that accepts either the platform-default trust store or the provided ISRG Root X1 anchor; remove the accept-all HostnameVerifier so OkHttp uses normal hostname verification.

- The reviewed getUnsafeOkHttpClient method invokes javax.net.ssl.SSLContext.getInstance("SSL").
- The custom X509TrustManager used by the reviewed method has empty checkClientTrusted and checkServerTrusted implementations.
- The OkHttpClient returned by the reviewed method is configured with a HostnameVerifier whose verify method always returns true.
- SSLContextSpec applies to javax.net.ssl.SSLContext and requires the requested protocol literal to be TLSv1.2 or TLSv1.3, Get before Init, the three required init-argument predicates, and avoidance of getDefault().
- The SSLContext algorithm selector is not by itself evidence of the enabled protocol list or the protocol negotiated in a completed TLS session.
- The returned client is used to initialize SMTHHelper.mHttpClient and has a resolved network consumer.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-003, CLM-004, CLM-005, CLM-006, CLM-007

**Strategy:** Use the policy-selected negotiating selector "TLS" rather than pinning TLSv1.2 or TLSv1.3, and preserve protocol negotiation without adding an enabled-protocol filter. Restore certificate validation with a composite X509TrustManager that accepts either the platform-default trust store or the provided ISRG Root X1 anchor; remove the accept-all HostnameVerifier so OkHttp uses normal hostname verification.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/SSLContext.html) — SSLContext API semantics, initialization semantics, and required Java-platform algorithms.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html#sslcontext-algorithms) — `SSL` is a documented algorithm name and selector names do not alone identify the wire protocol version.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/SSLSocket.html) — Enabled protocols are separate from the SSLContext algorithm selector.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/SSLSession.html) — The actual completed-session protocol is a distinct API value.
- [official](https://developer.android.com/privacy-and-security/security-ssl) — Do not weaken certificate or hostname validation; Android 10+ TLS 1.3 default behavior and TLSv1.2 selector behavior.
- [official](https://developer.android.com/reference/javax/net/ssl/SSLContext) — Android availability: TLS API 1+, SSL API 10+, TLSv1.2 API 16+, TLSv1.3 API 29+.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SSLContext.crysl) — Exact CrySL matching clause and predicate governing `javax.net.ssl.SSLContext`.
