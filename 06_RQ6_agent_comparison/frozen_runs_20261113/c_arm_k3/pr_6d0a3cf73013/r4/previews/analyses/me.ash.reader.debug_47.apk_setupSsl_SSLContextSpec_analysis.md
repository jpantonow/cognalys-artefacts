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

On the default trust-all path, SSLContext.init receives an array containing an application-defined accept-all trust manager rather than a factory-generated trust-manager array (C1, C2; SRC-001, RUN-001, SPEC-001).

## Confirmed facts

- The default client configuration selects an accept-all certificate manager and an accept-all hostname verifier.
- The runtime measurement reports an application-defined trust-manager class at the governed call in two runs; it does not independently identify the source expression or impact.
- The custom trust-manager declaration suppresses CustomX509TrustManager lint; the supplied intent reading records no explanatory comment.
- The FreshRSS account UI accepts a server URL and a client certificate alias; the selected certificate is a client credential, not evidence that the server needs permissive trust.
- The API permits null initialization arguments, and an application-defined trust manager is not an API violation solely because it is application-defined.

## Unsupported hypotheses

None reported.

## Missing evidence

- What produces the platform trust manager on the trustAllCerts=false branch?
- What protocols are enabled and negotiated on actual connections, and which provider is used?
- Do any counterparts reached by this client require a trust mechanism outside the platform trust store?

## Predicate assessment

### `The SSLContext.getInstance protocol argument is TLSv1.2 or TLSv1.3.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source passes the literal TLS. This is a CrySL literal-constraint failure, not evidence of legacy protocol negotiation.

### `Initialization follows getInstance on the same SSLContext.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SEQ-001, SPEC-001. The returned context is initialized in the next statement on the normal path. This establishes structural order, not full CrySL trace compliance.

### `The init key-manager array has generatedKeyManagers provenance.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source constructs the array with arrayOf around an application-defined key manager or null, rather than supplying a factory-generated array.

### `The trust-manager array on the trustAllCerts branch has generatedTrustManagers provenance.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. That branch constructs an application-defined trust manager and places it in a new array; it is not a TrustManagerFactory-generated array.

### `The trust manager returned by Platform.get().platformTrustManager() has the required factory provenance.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The supplied source does not show the implementation or producer of the platform manager. The surrounding array is separately constructed with arrayOf.

### `The SecureRandom argument supplied to init has randomized provenance.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, WEB-001. The explicit argument is null, so it does not satisfy the CrySL randomized argument predicate. The documented API permits null and provider-selected behavior.

### `The reviewed method avoids SSLContext.getDefault().` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The complete method uses getInstance and contains no getDefault call.

### `On a successfully configured default TLS path, server certificates are checked for trust.` — violated (the requirement does not hold)

Evidence IDs: SRC-001. The default trustAllCerts value is true, and the selected manager's checkServerTrusted returns Unit without checking the chain.

### `On a successfully configured default TLS path, hostnames are verified against the peer.` — violated (the requirement does not hold)

Evidence IDs: SRC-001. The default trustAllCerts branch installs a hostname verifier that always returns true.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The SSLContext.getInstance protocol argument is TLSv1.2 or TLSv1.3.**
  The source passes the literal TLS. This is a CrySL literal-constraint failure, not evidence of legacy protocol negotiation.

- **The init key-manager array has generatedKeyManagers provenance.**
  The source constructs the array with arrayOf around an application-defined key manager or null, rather than supplying a factory-generated array.

- **The trust-manager array on the trustAllCerts branch has generatedTrustManagers provenance.**
  That branch constructs an application-defined trust manager and places it in a new array; it is not a TrustManagerFactory-generated array.

- **The SecureRandom argument supplied to init has randomized provenance.**
  The explicit argument is null, so it does not satisfy the CrySL randomized argument predicate. The documented API permits null and provider-selected behavior.

- **On a successfully configured default TLS path, server certificates are checked for trust.**
  The default trustAllCerts value is true, and the selected manager's checkServerTrusted returns Unit without checking the chain.

- **On a successfully configured default TLS path, hostnames are verified against the peer.**
  The default trustAllCerts branch installs a hostname verifier that always returns true.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Keep the negotiating TLS context and OkHttp’s protocol defaults; do not pin a protocol version.

- The default client configuration selects an accept-all certificate manager and an accept-all hostname verifier.
- The runtime measurement reports an application-defined trust-manager class at the governed call in two runs; it does not independently identify the source expression or impact.
- The FreshRSS account UI accepts a server URL and a client certificate alias; the selected certificate is a client credential, not evidence that the server needs permissive trust.
- The API permits null initialization arguments, and an application-defined trust manager is not an API violation solely because it is application-defined.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C4, C5

**Strategy:** Keep the negotiating TLS context and OkHttp’s protocol defaults; do not pin a protocol version.

## External sources

- [official](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/javax/net/ssl/SSLContext.html) — The reported TrustManager[] is the second init argument, and null is an allowed value.
- [official](https://docs.oracle.com/en/java/javase/26/security/java-secure-socket-extension-jsse-reference-guide.html) — Factory-created and correctly implemented custom trust managers are documented alternatives; changing trust management can change trust decisions.
- [official](https://docs.oracle.com/en/java/javase/17/security/java-secure-socket-extension-jsse-reference-guide.html) — Certificate trust and peer identity checking are distinct concerns.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SSLContext.crysl) — The init event is scoped to SSLContext and uses typed parameters; the source requires generatedTrustManagers[tm] but does not state the reported class-origin test.
- [official](https://docs.oracle.com/en/java/javase/21/docs/specs/security/standard-names.html) — A version-named context may support protocol versions other than the named version.
- [official](https://docs.oracle.com/en/java/javase/26/security/java-cryptography-architecture-jca-reference-guide.html) — PKCS12 and keystore migration are documented separately, not as a prerequisite for changing trust managers.
- [official](https://www.oracle.com/java/technologies/javase/11-relnote-issues.html) — Oracle documents TLS 1.3 support in JDK 11.
- [official](https://developer.android.com/reference/javax/net/ssl/SSLContext) — The trust managers provide peer-authentication trust decisions.
