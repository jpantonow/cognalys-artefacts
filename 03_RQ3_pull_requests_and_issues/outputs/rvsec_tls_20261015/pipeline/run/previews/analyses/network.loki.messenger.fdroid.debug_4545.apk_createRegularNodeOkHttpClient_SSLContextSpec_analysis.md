<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `createRegularNodeOkHttpClient`

**Project:** `network.loki.messenger.fdroid.debug_4545.apk`  
**Class:** `org.thoughtcrime.securesms.api.http.HttpClientsKt`  
**Specification:** `SSLContextSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `confirmed`
- **Scope:** `incomplete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of TLSV1.2,TLSV1.3,TLS but found SSL

## Confirmed cause

The reported constraint is violated: the governed `javax.net.ssl.SSLContext.getInstance(String)` call uses the literal `"SSL"`, which is outside the verified rule's exact allowed set `{TLSv1.2, TLSv1.3}`. [CLM-001, CLM-002]

## Confirmed facts

- The reviewed getInstance call resolves to javax.net.ssl.SSLContext.getInstance(String) and requests the literal algorithm name "SSL".
- SSLContextSpec applies to javax.net.ssl.SSLContext and requires the getInstance protocol argument to be exactly "TLSv1.2" or "TLSv1.3".
- The configured client disables server certificate-chain validation and hostname verification in the reviewed method.
- The reviewed SSLContext usage violates the verified SSLContextSpec protocol-selector constraint independently of whether a later connection enables or negotiates a particular TLS version.
- The SSLContext selector argument is not equivalent to the effective enabled-protocol set or a connection's negotiated protocol.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether SECURE_RANDOM satisfies SSLContextSpec's randomized[random] provenance predicate.
- Whether the custom TrustManager[] satisfies SSLContextSpec's generatedTrustManagers[tm] provenance predicate.
- Which concrete JSSE/Conscrypt provider, platform version, and security properties govern this client at runtime.
- Which TLS protocols are effectively enabled on the connection objects created by the configured OkHttp client.
- Which TLS protocol is negotiated with actual peers, and whether those peers remain compatible with any protocol policy.
- Why the raw detector report's expected set includes TLS while the verified mutable CrySL source admits only TLSv1.2 and TLSv1.3.

## Predicate assessment

### `The SSLContext getInstance protocol argument is one of "TLSv1.2" or "TLSv1.3" as required by SSLContextSpec.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The governed call resolves to javax.net.ssl.SSLContext.getInstance and its literal first argument is "SSL", which is outside the verified rule's exact whitelist.

### `The reviewed SSLContext is initialized after it is obtained and before its socket factory is accessed.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SEQ-001. The method assigns the result of getInstance to sslContext, invokes sslContext.init, and later passes sslContext.socketFactory to OkHttp in source order. The call binding resolves init to javax.net.ssl.SSLContext.init(KeyManager[], TrustManager[], SecureRandom).

### `The KeyManager[] argument supplied to SSLContext.init satisfies the generatedKeyManagers provenance predicate required by SSLContextSpec.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The call supplies null as its KeyManager[] argument. The verified rule requires generatedKeyManagers[km] for Init; a null argument does not establish that provenance predicate.

### `The TrustManager[] argument supplied to SSLContext.init satisfies the generatedTrustManagers provenance predicate required by SSLContextSpec.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The method creates an anonymous X509TrustManager and wraps it in an array, but the supplied evidence contains no predicate-producing TrustManagerFactory trace or other evidence establishing generatedTrustManagers for that array.

### `The SecureRandom argument supplied to SSLContext.init satisfies the randomized provenance predicate required by SSLContextSpec.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The call passes imported SECURE_RANDOM, but its definition and provenance are not included in the evidence, so randomized[random] cannot be established.

### `The reviewed SSLContext trace avoids SSLContext.getDefault().` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The complete reviewed method creates its context with SSLContext.getInstance and contains no getDefault invocation.

### `The TrustManager used by the configured OkHttp client validates server certificate chains before accepting them.` — violated (the requirement does not hold)

Evidence IDs: SRC-001. The anonymous X509TrustManager implementation passed both to SSLContext.init and OkHttp's sslSocketFactory has an empty checkServerTrusted implementation, so it performs no server-certificate-chain validation in this source.

### `The hostname verifier configured on the OkHttp client accepts only hostnames that match the verified peer identity.` — violated (the requirement does not hold)

Evidence IDs: SRC-001. The configured hostnameVerifier lambda returns true for every hostname and session pair.

### `The connection objects derived from this SSLContext enable only the intended TLS protocol versions.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-003. The supplied source configures an SSLContext selector and socket factory but provides no enabled-protocol configuration on an SSLSocket, SSLEngine, or SSLParameters path. SSLContext selector names do not establish enabled protocols.

### `Connections made through the configured OkHttp client negotiate an intended TLS protocol version with their peers.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-002, WEB-003. No runtime handshake or SSLSession evidence is supplied. The requested SSLContext algorithm does not by itself establish the protocol enabled or negotiated for a connection.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The KeyManager[] argument supplied to SSLContext.init satisfies the generatedKeyManagers provenance predicate required by SSLContextSpec.**
  The call supplies null as its KeyManager[] argument. The verified rule requires generatedKeyManagers[km] for Init; a null argument does not establish that provenance predicate.

- **The TrustManager used by the configured OkHttp client validates server certificate chains before accepting them.**
  The anonymous X509TrustManager implementation passed both to SSLContext.init and OkHttp's sslSocketFactory has an empty checkServerTrusted implementation, so it performs no server-certificate-chain validation in this source.

- **The hostname verifier configured on the OkHttp client accepts only hostnames that match the verified peer identity.**
  The configured hostnameVerifier lambda returns true for every hostname and session pair.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Replace the noncompliant generic `SSL` context selector with an exact selector admitted by the verified rule, using `TLSv1.2` as the compatibility baseline unless endpoint validation establishes that `TLSv1.3` is the required choice. Keep the selector explicit and reassess it if the supported Regular Node endpoint policy changes.

- The reviewed getInstance call resolves to javax.net.ssl.SSLContext.getInstance(String) and requests the literal algorithm name "SSL".
- SSLContextSpec applies to javax.net.ssl.SSLContext and requires the getInstance protocol argument to be exactly "TLSv1.2" or "TLSv1.3".
- The reviewed SSLContext usage violates the verified SSLContextSpec protocol-selector constraint independently of whether a later connection enables or negotiates a particular TLS version.
- The SSLContext selector argument is not equivalent to the effective enabled-protocol set or a connection's negotiated protocol.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-004, CLM-005

**Strategy:** Replace the noncompliant generic `SSL` context selector with an exact selector admitted by the verified rule, using `TLSv1.2` as the compatibility baseline unless endpoint validation establishes that `TLSv1.3` is the required choice. Keep the selector explicit and reassess it if the supported Regular Node endpoint policy changes.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/SSLContext.html) — `SSLContext` is a secure-socket protocol context/factory; `getInstance` takes a protocol name; `getProtocol()` returns the creation protocol name; `init` accepts null arguments as provider defaults; Java-platform implementations must support TLSv1.2 and TLSv1.3.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — `SSL` and `TLS` are listed `SSLContext` algorithms; enabled-protocol names and the protocol returned by `SSLSession.getProtocol()` are separately defined concepts.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-secure-socket-extension-jsse-reference-guide.html) — Protocol enablement and peer-authentication configuration are separate from context construction; enabled protocol controls are on the relevant JSSE objects/parameters.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Enabled protocol versions depend on context algorithm/mode and provider configuration; disabled algorithms cannot be negotiated even if application configuration enables them.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SSLContext.crysl) — The rule is declared for `javax.net.ssl.SSLContext`, matches the quoted method shapes, requires `Get, Init, Engine?`, forbids `getDefault()`, and constrains `protocol` to `TLSv1.2` or `TLSv1.3`.
