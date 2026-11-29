<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `tlsContext`

**Project:** `dev.herald.android.debug_1.apk`  
**Class:** `dev.hermeskotlin.core.gateway.ClientCerts_androidKt`  
**Specification:** `SSLContextSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_FINDING_NO_SAFE_FIX`

## Interpretation

The detector violation was confirmed, but the available evidence does not support a safe automatic code change. This is not classified as a false positive.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `complete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the KeyManager[] given to SSLContext.init was not observed coming from a KeyManagerFactory

## Confirmed cause

tlsContext passes a locally constructed array containing the application-defined MtlsKeyManager to SSLContext.init, rather than an array produced by a KeyManagerFactory. The manager performs host-dependent KeyChain credential selection. The reported provenance predicate is therefore violated (C1; SRC-001, CALL-001, CALL-002, SPEC-001).

## Confirmed facts

- The reported key-manager array is constructed locally around an application-defined manager, rather than returned as an array by a KeyManagerFactory.
- The API permits null init arguments, but the CrySL rule separately requires provenance predicates for all three arguments.
- The runtime measurement recorded TLS at the governed location in two app runs; the supplemental trace lists mtlsEngine and tlsContext among methods executed by both explorers.
- The source describes a new context and session cache after certificate changes, while connections already in use retain their certificate until closed.
- The gateway probe recognizes responses and handshake errors indicating that a server requests a client certificate.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which protocols are enabled on actual sockets, and which protocol is negotiated with a configured gateway?
- Which provider and platform configuration apply to the observed connections, and what are their trust and hostname-verification outcomes?
- Whether configured gateways and Android KeyChain credential selection require behavior unavailable from a factory-generated manager array remains unresolved; the repository found no matching deployment-compatibility file.
- The supplied evidence does not establish a runtime security impact from the provenance or literal-rule violations.

## Predicate assessment

### `SSLContext.getInstance is called before init on the same context.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The Kotlin apply block initializes the context returned by getInstance. This establishes call order, not compliance with the protocol and argument predicates.

### `The requested SSLContext protocol is TLSv1.2 or TLSv1.3.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source requests the literal TLS, which is outside the rule's two-name whitelist. This does not establish that a legacy protocol is enabled or negotiated.

### `The KeyManager array passed to init has the required generatedKeyManagers provenance.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, CALL-001, CALL-002, SPEC-001. Both callers pass an application-constructed MtlsKeyManager, and tlsContext wraps it in a new array rather than passing an array returned by a KeyManagerFactory.

### `The TrustManager array passed to init has the required generatedTrustManagers provenance.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The X509TrustManager is selected from an initialized TrustManagerFactory, but tlsContext constructs a new array containing it rather than passing the factory-returned array.

### `The SecureRandom argument passed to init satisfies the required randomized predicate.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The argument is null, so it does not directly satisfy the rule's randomized provenance predicate. Null is nevertheless permitted by the documented API and selects provider/default behavior.

### `The reviewed tlsContext method avoids SSLContext.getDefault().` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The complete method calls getInstance and init, not getDefault. This assessment is limited to that method.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The requested SSLContext protocol is TLSv1.2 or TLSv1.3.**
  The source requests the literal TLS, which is outside the rule's two-name whitelist. This does not establish that a legacy protocol is enabled or negotiated.

- **The KeyManager array passed to init has the required generatedKeyManagers provenance.**
  Both callers pass an application-constructed MtlsKeyManager, and tlsContext wraps it in a new array rather than passing an array returned by a KeyManagerFactory.

- **The TrustManager array passed to init has the required generatedTrustManagers provenance.**
  The X509TrustManager is selected from an initialized TrustManagerFactory, but tlsContext constructs a new array containing it rather than passing the factory-returned array.

- **The SecureRandom argument passed to init satisfies the required randomized predicate.**
  The argument is null, so it does not directly satisfy the rule's randomized provenance predicate. Null is nevertheless permitted by the documented API and selects provider/default behavior.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Retain the negotiating TLS context rather than pinning a single protocol version. Effective socket protocols are not established by the supplied evidence.

- The reported key-manager array is constructed locally around an application-defined manager, rather than returned as an array by a KeyManagerFactory.
- The API permits null init arguments, but the CrySL rule separately requires provenance predicates for all three arguments.
- The source describes a new context and session cache after certificate changes, while connections already in use retain their certificate until closed.
- The gateway probe recognizes responses and handshake errors indicating that a server requests a client certificate.

## Forward compatibility

**Status:** `unknown`

Claim IDs: C1, C2, C4, C5

**Strategy:** Retain the negotiating TLS context rather than pinning a single protocol version. Effective socket protocols are not established by the supplied evidence.

## External sources

- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SSLContext.crysl) — The rule declares SPEC javax.net.ssl.SSLContext, the three-argument init event, and generatedKeyManagers[km] among its required predicates.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/net/ssl/SSLContext.html) — SSLContext is a secure-socket protocol implementation; init accepts key managers, trust managers and randomness, including null arguments.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/net/ssl/KeyManagerFactory.html) — A KeyManagerFactory can be initialized with key material and provide a KeyManager array through getKeyManagers().
- [official](https://docs.oracle.com/en/java/javase/26/security/java-secure-socket-extension-jsse-reference-guide.html) — The guide describes a null key-manager array as resulting in an empty key manager and distinguishes it from the internal default context's default key manager.
- [official](https://docs.oracle.com/en/java/javase/11/security/java-secure-socket-extension-jsse-reference-guide.html) — TLS 1.3 is not directly compatible with earlier versions and differs in areas including cipher suites and certificate signature support.
- [official](https://docs.oracle.com/en/java/javase/11/docs/api/java.base/javax/net/ssl/SSLContext.html) — The Java SE 11 API's required SSLContext protocol list does not include TLSv1.3.
- [official](https://docs.oracle.com/en/java/javase/21/docs/specs/security/standard-names.html) — A version-specific SSLContext protocol name may support other TLS versions.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/net/ssl/SSLParameters.html) — SSLParameters documents endpoint-identification configuration.
- [official](https://www.rfc-editor.org/info/rfc9846/) — RFC 9846 does not prescribe the provenance of a Java KeyManager[] or require a KeyManagerFactory.
- [official](https://developer.android.com/reference/javax/net/ssl/SSLContext) — The km parameter supplies authentication keys or may be null; the documentation does not require a supplied array to originate from a factory.
