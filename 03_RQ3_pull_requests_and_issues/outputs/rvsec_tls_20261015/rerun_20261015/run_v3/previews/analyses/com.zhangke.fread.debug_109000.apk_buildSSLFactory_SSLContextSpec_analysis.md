<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `buildSSLFactory`

**Project:** `com.zhangke.fread.debug_109000.apk`  
**Class:** `com.zhangke.framework.architect.http.GlobalOkHttpClient`  
**Specification:** `SSLContextSpec`  
**Decision:** `FIX_SUPPORTED`  
**Review status:** `FIX_SUPPORTED`

## Interpretation

The evidence supports generating a code correction.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `non_security`
- **Scope:** `complete`
- **Generation:** `supported`
- **Publication:** `eligible_after_validation`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of TLSV1.2,TLSV1.3,TLS but found SSL

## Confirmed cause

The reported SSLContext constraint is violated because buildSSLFactory calls SSLContext.getInstance with the literal "SSL" rather than an accepted selector. The jointly reported SSLParameters constraint is violated because the method assigns arrayOf("SSLv3") to sslContext.defaultSSLParameters.protocols; that assignment affects only a copy and should be removed. [TLS-CLAIM-001, TLS-CLAIM-002, TLS-CLAIM-004]

## Confirmed facts

- buildSSLFactory obtains an SSLContext with the literal selector "SSL", initializes it, obtains its socket factory, and returns that factory with the selected X509TrustManager.
- In two reported application runs, the runtime detector measured "SSL" as the value reaching the governed call at the reported source location.
- The source configures the OkHttp builder with the SSLSocketFactory and X509TrustManager returned from buildSSLFactory.
- The source assigns an SSLv3-only array to the protocols property of sslContext.defaultSSLParameters.
- The configured OkHttp hostname verifier returns true for every hostname and session argument pair.
- An SSLContext algorithm-name selector does not by itself establish the enabled protocol list or the protocol negotiated by a TLS session.
- The verified SSLContextSpec is a detector contract for javax.net.ssl.SSLContext and its protocol constraint is distinct from a runtime handshake-version guarantee.
- The reviewed method selects a TrustManagerFactory-provided X509TrustManager only after checking that the factory returned exactly one X509TrustManager.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether setting protocols on sslContext.defaultSSLParameters changes the effective enabled protocols of sockets created through sslContext.socketFactory in this application and provider.
- Whether any connection using GlobalOkHttpClient.client can negotiate SSLv3, TLS 1.0, or TLS 1.1.
- Which protocols are actually enabled by the OkHttp connection path after its own TLS configuration is applied.
- Which TLS protocol, cipher suite, peer identity, and certificate-validation outcome are observed in actual handshakes.
- Whether the TrustManagerFactory-produced manager satisfies SSLContextSpec's generatedTrustManagers provenance predicate.
- Why the runtime detector's reported expected set includes TLS while the verified CrySL source constraint lists only TLSv1.2 and TLSv1.3.
- Which provider, Android/platform version, disabled-algorithm settings, and trust-store state govern this client's TLS behavior.

## Predicate assessment

### `The governed SSLContext.getInstance call uses a protocol argument admitted by the verified SSLContextSpec protocol constraint.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The verified specification admits only "TLSv1.2" or "TLSv1.3" for the first getInstance argument. The reviewed source supplies "SSL", and the runtime detector measurement recorded "SSL" at the governed call.

### `The SSLContext Get event occurs before the SSLContext Init event on the sslContext value in buildSSLFactory.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source assigns sslContext from SSLContext.getInstance("SSL") and subsequently invokes sslContext.init(...). This order satisfies the Get-before-Init portion of the specification's event order for that context value.

### `The KeyManager argument passed to SSLContext.init satisfies the generatedKeyManagers predicate required by SSLContextSpec.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source passes null as the KeyManager argument. The specification states that an API-valid init call with null arguments does not satisfy its declared provenance predicates.

### `The TrustManager argument passed to SSLContext.init satisfies the generatedTrustManagers predicate required by SSLContextSpec.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source obtains an X509TrustManager from a TrustManagerFactory and wraps it in an array, but the supplied evidence does not establish the CrySL generatedTrustManagers provenance predicate for that array.

### `The SecureRandom argument passed to SSLContext.init satisfies the randomized predicate required by SSLContextSpec.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source passes null as the SecureRandom argument. The specification states that an API-valid init call with null arguments does not satisfy its declared provenance predicates.

### `The reviewed buildSSLFactory method avoids SSLContext.getDefault().` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The complete reviewed method source contains SSLContext.getInstance("SSL") and no SSLContext.getDefault() invocation. The specification declares getDefault() forbidden.

### `Connections using the returned socket factory have SSLv3 disabled.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-007. The source assigns arrayOf("SSLv3") to sslContext.defaultSSLParameters.protocols, but the supplied evidence does not establish the effective enabled-protocol list on sockets created from the returned factory or on an eventual connection. SSLv3 negotiation is prohibited by the cited external requirement.

### `Connections using the returned socket factory do not negotiate TLS 1.0 or TLS 1.1.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-008, WEB-009. No supplied evidence establishes the enabled protocol list or handshake result for connections created through this client. TLS 1.0 and TLS 1.1 negotiation are prohibited by the cited external requirement.

### `The configured hostname verifier requires the requested host name to match the peer identity.` — violated (the requirement does not hold)

Evidence IDs: SRC-001. The OkHttp builder configures hostnameVerifier with a lambda that returns true for both arguments, so this verifier accepts every hostname rather than requiring a match.

### `The TrustManager used by the configured client enforces sound certificate validation for its actual connections.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-001. The source passes a manager obtained from the default TrustManagerFactory into both SSLContext.init and OkHttp's sslSocketFactory configuration, but the supplied evidence does not establish the selected provider, trust-store contents, certificate-validation behavior, or actual connection behavior.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The KeyManager argument passed to SSLContext.init satisfies the generatedKeyManagers predicate required by SSLContextSpec.**
  The source passes null as the KeyManager argument. The specification states that an API-valid init call with null arguments does not satisfy its declared provenance predicates.

- **The SecureRandom argument passed to SSLContext.init satisfies the randomized predicate required by SSLContextSpec.**
  The source passes null as the SecureRandom argument. The specification states that an API-valid init call with null arguments does not satisfy its declared provenance predicates.

- **The configured hostname verifier requires the requested host name to match the peer identity.**
  The OkHttp builder configures hostnameVerifier with a lambda that returns true for both arguments, so this verifier accepts every hostname rather than requiring a match.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `True`

**Safe strategy:** In buildSSLFactory, replace the reported SSLContext selector "SSL" with the reporting detector-accepted negotiating selector "TLS". Remove the SSLv3 assignment to sslContext.defaultSSLParameters.protocols because it mutates only a returned SSLParameters copy and does not configure sockets. Preserve the existing trust-manager and hostname-verifier configuration; do not pin TLSv1.2/TLSv1.3 and do not add an enabled-protocol filter. The authorized policy establishes that, on Android, the SSL-to-TLS selector substitution uses the same provider context on the wire and preserves negotiation, while the OkHttp 4.12.0 client defaults exclude deprecated protocols.

- buildSSLFactory obtains an SSLContext with the literal selector "SSL", initializes it, obtains its socket factory, and returns that factory with the selected X509TrustManager.
- In two reported application runs, the runtime detector measured "SSL" as the value reaching the governed call at the reported source location.
- The source assigns an SSLv3-only array to the protocols property of sslContext.defaultSSLParameters.
- An SSLContext algorithm-name selector does not by itself establish the enabled protocol list or the protocol negotiated by a TLS session.
- The verified SSLContextSpec is a detector contract for javax.net.ssl.SSLContext and its protocol constraint is distinct from a runtime handshake-version guarantee.

## Forward compatibility

**Status:** `preserved`

Claim IDs: TLS-CLAIM-001, TLS-CLAIM-002, TLS-CLAIM-004, TLS-CLAIM-006, TLS-CLAIM-007

**Strategy:** In buildSSLFactory, replace the reported SSLContext selector "SSL" with the reporting detector-accepted negotiating selector "TLS". Remove the SSLv3 assignment to sslContext.defaultSSLParameters.protocols because it mutates only a returned SSLParameters copy and does not configure sockets. Preserve the existing trust-manager and hostname-verifier configuration; do not pin TLSv1.2/TLSv1.3 and do not add an enabled-protocol filter. The authorized policy establishes that, on Android, the SSL-to-TLS selector substitution uses the same provider context on the wire and preserves negotiation, while the OkHttp 4.12.0 client defaults exclude deprecated protocols.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/SSLContext.html) — `SSLContext` is a secure-socket-protocol implementation; its lifecycle includes `getInstance` and `init`; null manager/random parameters are permitted; Java SE 25 requires `TLSv1.2` and `TLSv1.3`.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — `SSL` and `TLS` are `SSLContext` algorithm names that may support other SSL/TLS versions; a context-name literal is not itself a record of the negotiated session protocol.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-secure-socket-extension-jsse-reference-guide.html) — Peer credentials should be checked before application data; endpoint identification is not automatic for raw `SSLSocket`/`SSLEngine`; protocol controls are separate from context creation.
- [official](https://docs.oracle.com/javase/8/docs/api/javax/net/ssl/SSLContext.html) — Java SE 8 required `TLSv1` support for `SSLContext`; its documentation predates TLS 1.3 support requirements.
- [official](https://docs.oracle.com/en/java/javase/11/docs/specs/security/standard-names.html) — JDK 11 lists `TLSv1.3` as a standard name while the cited implementation-requirements table does not require it.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SSLContext.crysl) — The rule is scoped by `SPEC javax.net.ssl.SSLContext` and constrains `protocol` with `protocol in {"TLSv1.2", "TLSv1.3"};`.
- [official](https://www.rfc-editor.org/rfc/rfc7568.html) — SSLv3 MUST NOT be used and SSLv3 negotiation MUST NOT be permitted.
- [official](https://www.rfc-editor.org/rfc/rfc8996.html) — TLS 1.0 and TLS 1.1 MUST NOT be used and negotiation of those versions MUST NOT be permitted.
- [official](https://www.rfc-editor.org/rfc/rfc9325.html) — Implementations MUST support TLS 1.2 and MUST NOT negotiate SSLv3, TLS 1.0, or TLS 1.1.
- [official](https://docs.oracle.com/en/java/javase/12/docs/specs/security/standard-names.html) — `SSL` and `TLS` are `SSLContext` algorithm names that support some version of their respective protocol family and may support other SSL/TLS versions.
- [official](https://developer.android.com/reference/javax/net/ssl/SSLContext) — `SSLContext.getInstance(String)` requests an `SSLContext` implementation from an installed provider.
