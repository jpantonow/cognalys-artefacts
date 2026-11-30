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

The rendered finding's required-predicate condition is violated: createHttpClient passes arrayOf(unsecuredTrustManager) to SSLContext.init, and unsecuredTrustManager is a locally defined X509TrustManager with empty certificate-validation methods rather than a TrustManagerFactory-produced manager array required by generatedTrustManagers[tm].

## Confirmed facts

- HttpClientFactory.createHttpClient imports javax.net.ssl.SSLContext, calls SSLContext.getInstance("TLS"), and initializes the resulting local sslContext with null, an array containing unsecuredTrustManager, and a new SecureRandom.
- The verified SSLContextSpec requires a Get event whose requested protocol is exactly TLSv1.2 or TLSv1.3, followed by Init with generated key managers, generated trust managers, and randomized input; it also forbids getDefault().
- The custom X509TrustManager created by HttpClientFactory has empty checkClientTrusted and checkServerTrusted implementations and returns an empty accepted-issuer array.
- The insecure branch passes that custom manager to the SSLContext initialization and to the OkHttp builder, and configures a hostname verifier that always returns true.
- WebDavNetworkLayer selects HttpClientType.UNSECURE only when isIgnoreSslValidation and BuildConfig.DEBUG are both true, then supplies the created OkHttpClient to OkHttpSardine.
- SSLContextSpec compliance is not equivalent to proof of enabled or negotiated TLS protocol versions, certificate validation, or hostname verification.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the supplied detector version treats the TrustManager array or new SecureRandom value as satisfying the rule's provenance predicates.
- Whether the conditional insecure branch executes for a particular build variant, credentials instance, or runtime session.
- Which TLS protocols are enabled on the actual OkHttp-derived connection object.
- Which protocol, cipher suite, peer identity, and certificate-validation outcome are observed during an actual handshake.
- Whether any configuration outside the supplied source affects the HTTP stack's TLS behavior or hostname-verification behavior.

## Predicate assessment

### `The SSLContext getInstance protocol argument is exactly "TLSv1.2" or "TLSv1.3".` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The reviewed source imports javax.net.ssl.SSLContext and calls SSLContext.getInstance("TLS"). The verified SSLContextSpec allows only the two stated exact literals.

### `The reviewed SSLContext trace performs Get before Init on the same locally assigned sslContext value.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SEQ-001. The source assigns sslContext from SSLContext.getInstance("TLS") and then invokes sslContext.init(...) in the subsequent statement. The observed sequence also records Get followed by Init.

### `The KeyManager[] argument passed to SSLContext.init satisfies generatedKeyManagers[km].` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source passes null as the KeyManager[] argument. SSLContextSpec requires generatedKeyManagers[km], and its supplied specification context states that null initialization arguments do not satisfy its non-null provenance predicates.

### `The TrustManager[] argument passed to SSLContext.init satisfies generatedTrustManagers[tm].` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source passes an array containing a locally created X509TrustManager. The supplied rule requires generatedTrustManagers[tm], but does not define all predicate-producing traces or establish whether this array can satisfy that analysis predicate.

### `The SecureRandom argument passed to SSLContext.init satisfies randomized[random].` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source passes a newly constructed SecureRandom, but the supplied SSLContext rule identifies randomized[random] as a required analysis predicate without defining its predicate-producing traces.

### `The reviewed SSLContext trace avoids SSLContext.getDefault().` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The complete reviewed factory method constructs its context with SSLContext.getInstance("TLS") and contains no getDefault invocation. The specification forbids getDefault().

### `When the insecure configuration branch is selected, the installed X509TrustManager validates server certificates before trusting them.` — violated (the requirement does not hold)

Evidence IDs: SRC-001. The X509TrustManager returned by createUnsecuredTrustManager has an empty checkServerTrusted implementation, and that exact manager is passed both in the TrustManager array to SSLContext.init and to builder.sslSocketFactory.

### `When the insecure configuration branch is selected, the configured hostname verifier accepts only verified hostnames.` — violated (the requirement does not hold)

Evidence IDs: SRC-001. The branch configures builder.hostnameVerifier { _, _ -> true }, which returns true for every hostname and session argument.

### `The actual connection derived from this SSLContext enables only TLSv1.2 and TLSv1.3.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The SSLContext algorithm string is not a guarantee of enabled protocols, and the supplied source does not establish configuration on a derived SSLSocket, SSLEngine, or SSLParameters object.

### `The TLS connection negotiated by the HTTP stack uses only TLSv1.2 or TLSv1.3.` — unknown (the evidence does not decide)

Evidence IDs: SPEC-001. No handshake evidence, selected provider information, enabled-protocol configuration, or peer capability evidence is supplied. SSLContextSpec does not observe handshake negotiation.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The SSLContext getInstance protocol argument is exactly "TLSv1.2" or "TLSv1.3".**
  The reviewed source imports javax.net.ssl.SSLContext and calls SSLContext.getInstance("TLS"). The verified SSLContextSpec allows only the two stated exact literals.

- **The KeyManager[] argument passed to SSLContext.init satisfies generatedKeyManagers[km].**
  The source passes null as the KeyManager[] argument. SSLContextSpec requires generatedKeyManagers[km], and its supplied specification context states that null initialization arguments do not satisfy its non-null provenance predicates.

- **When the insecure configuration branch is selected, the installed X509TrustManager validates server certificates before trusting them.**
  The X509TrustManager returned by createUnsecuredTrustManager has an empty checkServerTrusted implementation, and that exact manager is passed both in the TrustManager array to SSLContext.init and to builder.sslSocketFactory.

- **When the insecure configuration branch is selected, the configured hostname verifier accepts only verified hostnames.**
  The branch configures builder.hostnameVerifier { _, _ -> true }, which returns true for every hostname and session argument.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Replace the locally defined trust-all manager path with non-null factory-produced key- and trust-manager arrays, remove the always-accept hostname verification behavior, and use a rule-whitelisted SSLContext requested-protocol literal. The reviewer must confirm the Android/API compatibility of the chosen literal and accept that the debug UNSECURE path will no longer accept invalid certificates or hostnames.

- HttpClientFactory.createHttpClient imports javax.net.ssl.SSLContext, calls SSLContext.getInstance("TLS"), and initializes the resulting local sslContext with null, an array containing unsecuredTrustManager, and a new SecureRandom.
- The verified SSLContextSpec requires a Get event whose requested protocol is exactly TLSv1.2 or TLSv1.3, followed by Init with generated key managers, generated trust managers, and randomized input; it also forbids getDefault().
- The custom X509TrustManager created by HttpClientFactory has empty checkClientTrusted and checkServerTrusted implementations and returns an empty accepted-issuer array.
- The insecure branch passes that custom manager to the SSLContext initialization and to the OkHttp builder, and configures a hostname verifier that always returns true.
- WebDavNetworkLayer selects HttpClientType.UNSECURE only when isIgnoreSslValidation and BuildConfig.DEBUG are both true, then supplies the created OkHttpClient to OkHttpSardine.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C-001, C-002, C-003, C-004, C-005

**Strategy:** Replace the locally defined trust-all manager path with non-null factory-produced key- and trust-manager arrays, remove the always-accept hostname verification behavior, and use a rule-whitelisted SSLContext requested-protocol literal. The reviewer must confirm the Android/API compatibility of the chosen literal and accept that the debug UNSECURE path will no longer accept invalid certificates or hostnames.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/net/ssl/SSLContext.html) — `SSLContext` is a secure-socket protocol context/factory, and `init` accepts trust-decision sources or null; null causes an installed-provider search for an appropriate highest-priority factory.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/net/ssl/TrustManagerFactory.html) — A `TrustManagerFactory` is initialized from a `KeyStore` or provider-specific parameters and yields managers through `getTrustManagers()`; `PKIX` is a required standard algorithm.
- [official](https://docs.oracle.com/en/java/javase/27/security/java-secure-socket-extension-jsse-reference-guide.html) — JSSE documents both factory-based and directly implemented trust managers, distinguishes trust from hostname verification, and describes protocol enablement separately from context construction.
- [official](https://developer.android.com/reference/javax/net/ssl/SSLContext) — Android documents generic `TLS` from API level 1, `TLSv1.2` from API level 16, and `TLSv1.3` from API level 29.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SSLContext.crysl) — The rule is scoped by `SPEC javax.net.ssl.SSLContext`, declares the quoted `getInstance`, `init`, and `createSSLEngine` patterns, requires the quoted protocol/provenance predicates, and includes `getDefault() => Get`.
