<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `setupSsl`

**Project:** `me.ash.reader.debug_47.apk`  
**Class:** `me.ash.reader.infrastructure.di.OkHttpClientModuleKt`  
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

The default trustAllCerts branch constructs an application-defined X509TrustManager, wraps it in the array passed to SSLContext.init, and accepts server certificates without checking them; it also installs an always-true hostname verifier (C1; SRC-001).

## Confirmed facts

- The default true branch creates an application-defined trust manager that accepts server certificate chains without validation and installs an always-true hostname verifier.
- A runtime measurement reported an application-defined trust-manager class in the init array in two runs. The measurement alone does not identify its producing source expression or establish handshake impact.
- The custom trust-manager statement suppresses the CustomX509TrustManager lint check. The supplied intent reading records no explanatory comment.
- The rule's literal protocol constraint and the versions enabled or negotiated for a connection are distinct.
- The application has a user-editable FreshRSS server URL and a client-certificate selector, but those facts alone do not show that the server requires accepting untrusted server certificates.

## Unsupported hypotheses

None reported.

## Missing evidence

- What provenance does OkHttp's platformTrustManager provide, and how does the applicable producer rule treat the new array wrapping it?
- Which protocols are enabled on the actual connection sockets, and which protocol is negotiated?
- Which configured account-server paths reach ProviderAPI, and do any counterparts require trust outside the platform store?
- Which exact compiled CrySL rule artifact was used by the reporting detector?

## Predicate assessment

### `The SSLContext is initialized after getInstance on the same context.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SEQ-001, SPEC-001. The method obtains the context and then calls init on that object. This establishes the call order, independently of the argument requirements.

### `The getInstance protocol argument is TLSv1.2 or TLSv1.3.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source passes the literal TLS. The rule's constraint concerns this requested string, not the protocol negotiated by a connection.

### `The key-manager array supplied to init satisfies generatedKeyManagers.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The method constructs a fresh array containing either null or its own anonymous X509KeyManager, rather than a factory-generated key-manager array.

### `The trust-manager array supplied on the trustAllCerts branch satisfies generatedTrustManagers.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. That branch constructs an anonymous X509TrustManager and wraps it in a fresh array; neither is obtained from a TrustManagerFactory.

### `The trust-manager array supplied on the platform-manager branch satisfies generatedTrustManagers.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The manager comes from OkHttp's Platform.get().platformTrustManager(), but its implementation and the rule's treatment of the newly constructed array are not supplied.

### `The SecureRandom argument supplied to init satisfies randomized.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, WEB-001. The argument is null, not a supplied randomized object. The documented API permits null and provider-selected behavior, but that does not satisfy the CrySL provenance requirement.

### `The reviewed method avoids SSLContext.getDefault().` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The complete method uses getInstance and contains no getDefault call.

### `The default client validates server certificate chains and hostnames.` — violated (the requirement does not hold)

Evidence IDs: SRC-001. The default trustAllCerts value is true. On that branch, checkServerTrusted returns without checking and the hostname verifier always returns true; successful setup installs the resulting socket factory and manager.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The getInstance protocol argument is TLSv1.2 or TLSv1.3.**
  The source passes the literal TLS. The rule's constraint concerns this requested string, not the protocol negotiated by a connection.

- **The key-manager array supplied to init satisfies generatedKeyManagers.**
  The method constructs a fresh array containing either null or its own anonymous X509KeyManager, rather than a factory-generated key-manager array.

- **The trust-manager array supplied on the trustAllCerts branch satisfies generatedTrustManagers.**
  That branch constructs an anonymous X509TrustManager and wraps it in a fresh array; neither is obtained from a TrustManagerFactory.

- **The SecureRandom argument supplied to init satisfies randomized.**
  The argument is null, not a supplied randomized object. The documented API permits null and provider-selected behavior, but that does not satisfy the CrySL provenance requirement.

- **The default client validates server certificate chains and hostnames.**
  The default trustAllCerts value is true. On that branch, checkServerTrusted returns without checking and the hostname verifier always returns true; successful setup installs the resulting socket factory and manager.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Keep TLS negotiation rather than pinning a protocol version. Use OkHttp's default TLS configuration when no client certificate is needed; preserve client-certificate support on the validating path.

- The default true branch creates an application-defined trust manager that accepts server certificate chains without validation and installs an always-true hostname verifier.
- A runtime measurement reported an application-defined trust-manager class in the init array in two runs. The measurement alone does not identify its producing source expression or establish handshake impact.
- The application has a user-editable FreshRSS server URL and a client-certificate selector, but those facts alone do not show that the server requires accepting untrusted server certificates.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C5

**Strategy:** Keep TLS negotiation rather than pinning a protocol version. Use OkHttp's default TLS configuration when no client certificate is needed; preserve client-certificate support on the validating path.

## External sources

- [official](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/javax/net/ssl/SSLContext.html) — The reported TrustManager[] is the second init argument, and null is an allowed value.
- [official](https://docs.oracle.com/en/java/javase/26/security/java-secure-socket-extension-jsse-reference-guide.html) — Factory-created and correctly implemented custom trust managers are documented alternatives; changing trust management can change trust decisions.
- [official](https://docs.oracle.com/en/java/javase/17/security/java-secure-socket-extension-jsse-reference-guide.html) — Certificate trust and peer identity checking are distinct concerns.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SSLContext.crysl) — The init event is scoped to SSLContext and uses typed parameters; the source requires generatedTrustManagers[tm] but does not state the reported class-origin test.
- [official](https://docs.oracle.com/en/java/javase/21/docs/specs/security/standard-names.html) — A version-named context may support protocol versions other than the named version.
- [official](https://docs.oracle.com/en/java/javase/26/security/java-cryptography-architecture-jca-reference-guide.html) — PKCS12 and keystore migration are documented separately, not as a prerequisite for changing trust managers.
- [official](https://www.oracle.com/java/technologies/javase/11-relnote-issues.html) — Oracle documents TLS 1.3 support in JDK 11.
- [official](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/javax/net/ssl/TrustManagerFactory.html) — Oracle provides Java SE 21 documentation for TrustManagerFactory.
