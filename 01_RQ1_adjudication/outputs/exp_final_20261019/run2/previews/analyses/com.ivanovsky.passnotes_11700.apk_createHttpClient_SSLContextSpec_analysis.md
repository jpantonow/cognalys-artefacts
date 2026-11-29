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
- **Runtime security impact:** `confirmed`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the TrustManager[] given to SSLContext.init holds a manager of a class the application defines and was not observed coming from a TrustManagerFactory

## Confirmed cause

The reported required-predicate violation is caused by the UNSECURE branch directly placing an application-defined no-op X509TrustManager into the TrustManager[] passed to SSLContext.init rather than a TrustManagerFactory-produced manager (CLM-001, CLM-004).

## Confirmed facts

- On the BuildConfig.DEBUG and HttpClientType.UNSECURE branch, createHttpClient creates a generic "TLS" SSLContext, initializes it with a directly implemented no-op X509TrustManager, supplies its socket factory to OkHttp, and configures a hostname verifier that returns true for every host.
- The direct caller selects HttpClientType.UNSECURE only when isIgnoreSslValidation is true and BuildConfig.DEBUG is true, and passes that type to HttpClientFactory.createHttpClient.
- ServerLoginViewModel makes the ignore-SSL-validation selection available only for USERNAME_PASSWORD login in a debug build and propagates its checked state into BasicCredentials.isIgnoreSslValidation.
- SSLContextSpec requires Get followed by Init, permits only "TLSv1.2" or "TLSv1.3" for its Get protocol argument, requires provenance predicates for all three Init arguments, and forbids getDefault().
- The supplied runtime measurement observed value "TLS" at the governed call location in three reported runs and observed an application-defined trust-manager class in the array passed at that site.
- The generic "TLS" argument to SSLContext.getInstance does not by itself establish the protocols enabled on a derived connection or the protocol negotiated in a handshake.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the supplied directly constructed trust-manager array satisfies the detector-specific generatedTrustManagers[tm] predicate.
- Whether SecureRandom() satisfies the detector-specific randomized[random] predicate.
- Which TLS protocols are enabled by the derived OkHttp sockets on the relevant Android provider and runtime.
- Whether the UNSECURE branch is selected in any particular deployment or session; selection depends on build configuration and the runtime checkbox state.
- Which TLS protocol is negotiated with a WebDAV endpoint and whether a handshake occurs on the examined client path.

## Predicate assessment

### `The SSLContext Get event uses a protocol argument exactly equal to "TLSv1.2" or "TLSv1.3".` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The reviewed source calls SSLContext.getInstance with the literal "TLS". SSLContextSpec permits only the two stated literal values for its Get event.

### `The SSLContext Init event follows the Get event on the reviewed sslContext value.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SEQ-001, SPEC-001. The source assigns sslContext from SSLContext.getInstance("TLS") and subsequently invokes sslContext.init(...) in the same conditional branch. The observed method sequence is Get followed by Init.

### `The key-manager argument supplied to SSLContext.init satisfies the generatedKeyManagers[km] predicate.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source supplies null as the key-manager argument. SSLContextSpec requires a generated key-manager value for this predicate and explicitly distinguishes API-valid null arguments from values satisfying its provenance predicates.

### `The trust-manager argument supplied to SSLContext.init satisfies the generatedTrustManagers[tm] predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-006. The source constructs an anonymous X509TrustManager directly and supplies it in arrayOf(unsecuredTrustManager). It does not show a TrustManagerFactory producing that array. However, the supplied specification does not define the evidence or analysis semantics that determine generatedTrustManagers[tm] for a directly implemented manager.

### `The SecureRandom argument supplied to SSLContext.init satisfies the randomized[random] predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source passes a newly constructed SecureRandom(), but the supplied SSLContextSpec identifies randomized[random] as a required provenance predicate without defining how that predicate is established for this construction.

### `The UNSECURE client branch validates server certificate chains through its configured X509TrustManager.` — violated (the requirement does not hold)

Evidence IDs: SRC-001. createUnsecuredTrustManager returns an X509TrustManager whose checkServerTrusted body is empty, and that manager is supplied to sslContext.init when BuildConfig.DEBUG and type == HttpClientType.UNSECURE.

### `The UNSECURE client branch verifies the requested host name.` — violated (the requirement does not hold)

Evidence IDs: SRC-001. In the same UNSECURE branch, the OkHttp builder is configured with hostnameVerifier { _, _ -> true }, which accepts every host name.

### `The reviewed createHttpClient method avoids the forbidden SSLContext.getDefault() call.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The complete supplied method source contains SSLContext.getInstance("TLS") and no SSLContext.getDefault() invocation. SSLContextSpec marks getDefault as forbidden.

### `Connections using the returned client have an evidenced enabled-protocol configuration that excludes deprecated TLS protocol versions.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source configures a generic SSLContext "TLS" and supplies its socket factory to OkHttp only on the UNSECURE branch. It contains no enabled-protocol configuration on a derived SSLSocket, SSLEngine, or SSLParameters object. The SSLContext protocol name alone does not establish enabled protocols.

### `Connections using the returned client have an evidenced negotiated TLS protocol version.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, RUN-001, SPEC-001. Neither the supplied source nor the runtime measurement supplies a TLS handshake result. SSLContextSpec does not observe handshake negotiation.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The SSLContext Get event uses a protocol argument exactly equal to "TLSv1.2" or "TLSv1.3".**
  The reviewed source calls SSLContext.getInstance with the literal "TLS". SSLContextSpec permits only the two stated literal values for its Get event.

- **The key-manager argument supplied to SSLContext.init satisfies the generatedKeyManagers[km] predicate.**
  The source supplies null as the key-manager argument. SSLContextSpec requires a generated key-manager value for this predicate and explicitly distinguishes API-valid null arguments from values satisfying its provenance predicates.

- **The UNSECURE client branch validates server certificate chains through its configured X509TrustManager.**
  createUnsecuredTrustManager returns an X509TrustManager whose checkServerTrusted body is empty, and that manager is supplied to sslContext.init when BuildConfig.DEBUG and type == HttpClientType.UNSECURE.

- **The UNSECURE client branch verifies the requested host name.**
  In the same UNSECURE branch, the OkHttp builder is configured with hostnameVerifier { _, _ -> true }, which accepts every host name.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Replace the application-defined no-op TrustManager supplied to SSLContext.init on the UNSECURE branch with a TrustManagerFactory-provided manager, as authorized for a manager that accepts every certificate chain. Retain the negotiating "TLS" SSLContext selector rather than pinning TLSv1.2 or TLSv1.3; any separately required enabled-protocol restriction belongs on derived sockets or parameters and must not disable TLS 1.3.

- On the BuildConfig.DEBUG and HttpClientType.UNSECURE branch, createHttpClient creates a generic "TLS" SSLContext, initializes it with a directly implemented no-op X509TrustManager, supplies its socket factory to OkHttp, and configures a hostname verifier that returns true for every host.
- The direct caller selects HttpClientType.UNSECURE only when isIgnoreSslValidation is true and BuildConfig.DEBUG is true, and passes that type to HttpClientFactory.createHttpClient.
- ServerLoginViewModel makes the ignore-SSL-validation selection available only for USERNAME_PASSWORD login in a debug build and propagates its checked state into BasicCredentials.isIgnoreSslValidation.
- SSLContextSpec requires Get followed by Init, permits only "TLSv1.2" or "TLSv1.3" for its Get protocol argument, requires provenance predicates for all three Init arguments, and forbids getDefault().
- The generic "TLS" argument to SSLContext.getInstance does not by itself establish the protocols enabled on a derived connection or the protocol negotiated in a handshake.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-006

**Strategy:** Replace the application-defined no-op TrustManager supplied to SSLContext.init on the UNSECURE branch with a TrustManagerFactory-provided manager, as authorized for a manager that accepts every certificate chain. Retain the negotiating "TLS" SSLContext selector rather than pinning TLSv1.2 or TLSv1.3; any separately required enabled-protocol restriction belongs on derived sockets or parameters and must not disable TLS 1.3.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/SSLContext.html) — SSLContext is a secure-socket-protocol context; `init` accepts key managers, trust managers, and randomness; null manager inputs select documented provider defaults; and a context protocol name is distinct from later protocol enablement and negotiation.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/TrustManager.html) — Trust managers may be created through a TrustManagerFactory or by implementing a TrustManager subtype.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/TrustManagerFactory.html) — TrustManagerFactory initializes trust-manager implementations from a KeyStore or ManagerFactoryParameters and returns them through `getTrustManagers()`; PKIX is a required algorithm in the cited Java SE 25 documentation.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-secure-socket-extension-jsse-reference-guide.html) — Direct, factory-created, and delegating trust-manager patterns are documented; X509ExtendedTrustManager is highly recommended; and endpoint identification can be performed during the TLS handshake.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/SSLParameters.html) — SSLParameters provides `setProtocols` for configuring the enabled protocol list.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SSLContext.crysl) — The rule is declared for `javax.net.ssl.SSLContext`, includes `getInstance`, `init`, `createSSLEngine`, and forbidden `getDefault` events, and requires `generatedTrustManagers[tm]` among its predicates.
