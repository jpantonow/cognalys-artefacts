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

tlsContext passes a newly constructed array containing the custom MtlsKeyManager, rather than an array produced by KeyManagerFactory, so the reported generatedKeyManagers predicate is not satisfied. [C1, C3, SRC-001, SPEC-001]

## Confirmed facts

- The reviewed code requests the generic "TLS" SSLContext and initializes it with newly constructed manager arrays and a null SecureRandom.
- The runtime measurement recorded "TLS" at the governed location in two app runs; this observation does not by itself establish the negotiated protocol or security impact.
- The custom key manager is designed to select a client-certificate alias by host and use credentials held in Android KeyChain.
- A gateway can demand an acceptable client certificate; the probe identifies such demands separately from failures to validate a server certificate.
- The supplied evidence does not establish that the generic TLS context negotiates a legacy protocol or that the custom key manager is itself defective.

## Unsupported hypotheses

None reported.

## Missing evidence

- What protocols are enabled on actual gateway sockets, and what protocol is negotiated in a gateway handshake?
- Which provider and platform configuration apply to those connections?
- Can a factory-produced key-manager array preserve the existing host-specific KeyChain credential selection? The prior repository request for this compatibility evidence was declined.
- What hostname-verification and certificate-validation behavior occurs on actual gateway connections?

## Predicate assessment

### `The SSLContext.getInstance protocol argument is TLSv1.2 or TLSv1.3.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source passes the literal "TLS", which is outside the CrySL whitelist. This does not establish which protocols a connection enables or negotiates.

### `SSLContext.getInstance is called before init on the same context.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The init call is inside apply on the context returned by getInstance. The requested protocol separately fails the Get event's literal constraint.

### `The KeyManager array passed to init satisfies generatedKeyManagers.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, CALL-001, CALL-002, SPEC-001. The caller constructs an MtlsKeyManager, and tlsContext creates a new array containing it; the array is not returned by a KeyManagerFactory.

### `The TrustManager array passed to init satisfies generatedTrustManagers.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, CALL-001, CALL-002, SPEC-001. A TrustManagerFactory supplies the selected manager, but tlsContext constructs a new array around that individual manager rather than passing the factory-returned array.

### `The SecureRandom argument passed to init satisfies randomized.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The argument is null, not an explicit randomized value. The documented API permits null and provider-default behavior, but the CrySL predicate is not satisfied by it.

### `The reviewed tlsContext method avoids SSLContext.getDefault().` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The complete method uses getInstance and init and contains no getDefault call.

### `Gateway TLS sockets exclude deprecated protocol versions from their effective enabled protocols.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SUP-001. The context's "TLS" name alone does not establish the effective socket configuration. The supplied runtime observations do not provide enabled-protocol lists.

### `Gateway TLS handshakes negotiate a nonlegacy protocol.` — unknown (the evidence does not decide)

Evidence IDs: SPEC-001, SUP-002. The supplied evidence has no negotiated protocol for a gateway handshake; the supplementary runtime trace says TLS was not executed in its listed explorations.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The SSLContext.getInstance protocol argument is TLSv1.2 or TLSv1.3.**
  The source passes the literal "TLS", which is outside the CrySL whitelist. This does not establish which protocols a connection enables or negotiates.

- **The KeyManager array passed to init satisfies generatedKeyManagers.**
  The caller constructs an MtlsKeyManager, and tlsContext creates a new array containing it; the array is not returned by a KeyManagerFactory.

- **The TrustManager array passed to init satisfies generatedTrustManagers.**
  A TrustManagerFactory supplies the selected manager, but tlsContext constructs a new array around that individual manager rather than passing the factory-returned array.

- **The SecureRandom argument passed to init satisfies randomized.**
  The argument is null, not an explicit randomized value. The documented API permits null and provider-default behavior, but the CrySL predicate is not satisfied by it.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Keep the negotiating "TLS" context rather than pinning a version. Effective socket protocols are not established by the context name alone.

- The reviewed code requests the generic "TLS" SSLContext and initializes it with newly constructed manager arrays and a null SecureRandom.
- The custom key manager is designed to select a client-certificate alias by host and use credentials held in Android KeyChain.
- A gateway can demand an acceptable client certificate; the probe identifies such demands separately from failures to validate a server certificate.
- The supplied evidence does not establish that the generic TLS context negotiates a legacy protocol or that the custom key manager is itself defective.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C3, C4, C5

**Strategy:** Keep the negotiating "TLS" context rather than pinning a version. Effective socket protocols are not established by the context name alone.

## External sources

- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SSLContext.crysl) — The rule declares SPEC javax.net.ssl.SSLContext, the three-argument init event, and generatedKeyManagers[km] among its required predicates.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/net/ssl/SSLContext.html) — SSLContext is a secure-socket protocol implementation; init accepts key managers, trust managers and randomness, including null arguments.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/net/ssl/KeyManagerFactory.html) — A KeyManagerFactory can be initialized with key material and provide a KeyManager array through getKeyManagers().
- [official](https://docs.oracle.com/en/java/javase/26/security/java-secure-socket-extension-jsse-reference-guide.html) — The guide describes a null key-manager array as resulting in an empty key manager and distinguishes it from the internal default context's default key manager.
- [official](https://docs.oracle.com/en/java/javase/11/security/java-secure-socket-extension-jsse-reference-guide.html) — TLS 1.3 is not directly compatible with earlier versions and differs in areas including cipher suites and certificate signature support.
- [official](https://docs.oracle.com/en/java/javase/11/docs/api/java.base/javax/net/ssl/SSLContext.html) — The Java SE 11 API's required SSLContext protocol list does not include TLSv1.3.
- [official](https://docs.oracle.com/en/java/javase/21/docs/specs/security/standard-names.html) — A version-specific SSLContext protocol name may support other TLS versions.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/net/ssl/SSLParameters.html) — SSLParameters documents endpoint-identification configuration.
