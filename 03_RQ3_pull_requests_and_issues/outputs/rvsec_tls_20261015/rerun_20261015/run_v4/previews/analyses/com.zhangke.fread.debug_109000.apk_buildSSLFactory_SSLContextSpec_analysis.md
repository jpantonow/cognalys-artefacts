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

The reported SSLContext call passes literal "SSL", which violates the reported selector constraint; the joined SSLParameters finding is caused by the assigned protocol array containing only "SSLv3", which violates that rule's protocol-element constraint. The SSLv3 assignment is to a defaultSSLParameters copy and should be removed, not replaced with a protocol pin.

## Confirmed facts

- buildSSLFactory invokes SSLContext.getInstance with the literal "SSL", then invokes init on the resulting sslContext value.
- The runtime detector measured the value "SSL" reaching the governed call at GlobalOkHttpClient.kt:58 in two application runs.
- The supplied SSLContextSpec rule requires a Get selector of exactly "TLSv1.2" or "TLSv1.3" and requires generated key managers, generated trust managers, and randomized input for Init.
- The source configures an OkHttp hostname verifier that returns true for every input pair.
- The source obtains its X509TrustManager from a TrustManagerFactory initialized with a null KeyStore and passes that manager to both SSLContext.init and OkHttpClient.Builder.sslSocketFactory.
- The source assigns an array containing only "SSLv3" to the protocols property of the SSLParameters object retrieved through sslContext.defaultSSLParameters.
- The runtime detector's admitted-value text includes "TLS", while the supplied primary SSLContextSpec rule lists only "TLSv1.2" and "TLSv1.3" for its protocol constraint.
- Neither the SSLContext selector literal nor the supplied source establishes the protocol actually negotiated by a TLS connection.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which protocol names are enabled on the sockets or engines used by the configured OkHttp client?
- Which protocol, if any, is negotiated in actual TLS handshakes made through this client?
- Does mutation of the retrieved default SSLParameters object affect the effective protocol list of connections created through this socket factory?
- Which SSLContext provider and Android runtime policy handle the "SSL" selector?
- Does the platform-provided trust manager validate the certificate chains and identities used by this application's connections?
- Why does the runtime detector admit "TLS" while the supplied primary SSLContextSpec rule names only "TLSv1.2" and "TLSv1.3"?

## Predicate assessment

### `The SSLContext protocol selector is one of "TLSv1.2" or "TLSv1.3" as required by the supplied SSLContextSpec rule.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The reviewed method calls SSLContext.getInstance with the literal "SSL". The supplied rule constrains the selector to exactly "TLSv1.2" or "TLSv1.3"; the runtime measurement also recorded "SSL" at the governed call.

### `The SSLContext Init event occurs after the SSLContext Get event on the sslContext value.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The source assigns sslContext from SSLContext.getInstance("SSL") and subsequently invokes sslContext.init(...). The preceding TrustManagerFactory.init call is on a different receiver.

### `The KeyManager[] argument supplied to SSLContext.init satisfies the generatedKeyManagers predicate required by SSLContextSpec.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source supplies null as the KeyManager[] argument. The supplied rule requires generatedKeyManagers[km] for Init; a null argument does not provide generated key-manager material.

### `The SecureRandom argument supplied to SSLContext.init satisfies the randomized predicate required by SSLContextSpec.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source supplies null as the SecureRandom argument. The supplied rule requires randomized[random] for Init; a null argument does not provide randomized material.

### `The TrustManager[] argument supplied to SSLContext.init satisfies the generatedTrustManagers predicate required by SSLContextSpec.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source obtains a trust manager from TrustManagerFactory and places it in an array, but the supplied evidence does not establish the rule-specific generatedTrustManagers provenance predicate.

### `The SSLParameters protocols array assigned in buildSSLFactory excludes SSLv3.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, WEB-007. The source assigns arrayOf("SSLv3") to sslContext.defaultSSLParameters.protocols, so that assigned array does not exclude SSLv3.

### `The hostname verifier configured on the OkHttp builder performs hostname verification.` — violated (the requirement does not hold)

Evidence IDs: SRC-001. The source configures hostnameVerifier with a lambda that returns true for every hostname and session pair.

### `Effective TLS connections using this client prohibit negotiation of SSLv3, TLS 1.0, and TLS 1.1.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-002, WEB-003, WEB-007, WEB-008, WEB-009. The source assigns an SSLv3-only array to a retrieved SSLParameters object, but the evidence does not establish which protocols are enabled on the sockets or engines actually used by OkHttp, nor any handshake result. A context selector or SSLParameters assignment alone does not establish negotiated protocol versions.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The KeyManager[] argument supplied to SSLContext.init satisfies the generatedKeyManagers predicate required by SSLContextSpec.**
  The source supplies null as the KeyManager[] argument. The supplied rule requires generatedKeyManagers[km] for Init; a null argument does not provide generated key-manager material.

- **The SecureRandom argument supplied to SSLContext.init satisfies the randomized predicate required by SSLContextSpec.**
  The source supplies null as the SecureRandom argument. The supplied rule requires randomized[random] for Init; a null argument does not provide randomized material.

- **The hostname verifier configured on the OkHttp builder performs hostname verification.**
  The source configures hostnameVerifier with a lambda that returns true for every hostname and session pair.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `True`

**Safe strategy:** Use the negotiating "TLS" SSLContext selector rather than pinning TLSv1.2 or TLSv1.3. Remove the ineffective mutation of the copy returned by defaultSSLParameters; do not add a protocol filter, and do not alter trust-manager, certificate-validation, or hostname-verification behavior.

- buildSSLFactory invokes SSLContext.getInstance with the literal "SSL", then invokes init on the resulting sslContext value.
- The source assigns an array containing only "SSLv3" to the protocols property of the SSLParameters object retrieved through sslContext.defaultSSLParameters.
- The runtime detector's admitted-value text includes "TLS", while the supplied primary SSLContextSpec rule lists only "TLSv1.2" and "TLSv1.3" for its protocol constraint.

## Forward compatibility

**Status:** `preserved`

Claim IDs: CLAIM-001, CLAIM-006, CLAIM-007

**Strategy:** Use the negotiating "TLS" SSLContext selector rather than pinning TLSv1.2 or TLSv1.3. Remove the ineffective mutation of the copy returned by defaultSSLParameters; do not add a protocol filter, and do not alter trust-manager, certificate-validation, or hostname-verification behavior.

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
