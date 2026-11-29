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

tlsContext passes a newly constructed array containing the custom MtlsKeyManager, not an array produced by a KeyManagerFactory. Both resolved callers supply that manager. [SRC-001, CALL-001, CALL-002, SPEC-001]

## Confirmed facts

- The reviewed code creates a custom key manager that selects a client-certificate alias by handshake host and retrieves its private key and certificate chain through Android KeyChain.
- In two exploration runs, the governed call received the value TLS; the runtime measurement alone does not identify its source expression or security impact.
- The repository describes gateways that may demand a client certificate, but this does not establish that they require a non-factory-produced KeyManager array.
- A null randomness argument is permitted by the documented API but does not directly satisfy the rule's randomized predicate.

## Unsupported hypotheses

None reported.

## Missing evidence

- Does the applicable TrustManagerFactory rule establish generatedTrustManagers for an array newly constructed around a manager selected from its output?
- What protocols are enabled on the actual gateway sockets, and what protocol is negotiated during a handshake?
- Which provider, platform configuration, and gateway compatibility apply to actual connections?

## Predicate assessment

### `SSLContext.getInstance requests TLSv1.2 or TLSv1.3.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source requests the literal "TLS", which is outside the rule's exact whitelist. This does not establish that a legacy protocol is enabled or negotiated.

### `The SSLContext is obtained before init is invoked on that same context.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The init call is inside apply on the result of getInstance. This confirms the structural order, not satisfaction of the rule's protocol constraint.

### `The KeyManager array passed to init is produced by a KeyManagerFactory as required by generatedKeyManagers.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, CALL-001, CALL-002, SPEC-001, RUN-001. Both callers pass the directly constructed MtlsKeyManager, and tlsContext constructs a new array around it rather than passing an array returned by a KeyManagerFactory.

### `The TrustManager array passed to init satisfies generatedTrustManagers.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The individual manager is selected from an initialized TrustManagerFactory's managers, but tlsContext wraps it in a new array. The supplied rule evidence does not establish whether the producer predicate transfers to that array.

### `The SecureRandom argument passed to init satisfies randomized[random].` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The argument is null, which the specification says does not directly satisfy the CrySL provenance predicate. The documented API permits null and provider-default selection.

### `The reviewed tlsContext method avoids the forbidden SSLContext.getDefault call.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The complete method uses getInstance and init, with no getDefault call.

### `Connections using this context have legacy TLS protocols disabled.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SUP-001. The context's generic TLS selector does not determine the effective enabled protocols. The supplied runtime observation did not observe a TLS connection.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **SSLContext.getInstance requests TLSv1.2 or TLSv1.3.**
  The source requests the literal "TLS", which is outside the rule's exact whitelist. This does not establish that a legacy protocol is enabled or negotiated.

- **The KeyManager array passed to init is produced by a KeyManagerFactory as required by generatedKeyManagers.**
  Both callers pass the directly constructed MtlsKeyManager, and tlsContext constructs a new array around it rather than passing an array returned by a KeyManagerFactory.

- **The SecureRandom argument passed to init satisfies randomized[random].**
  The argument is null, which the specification says does not directly satisfy the CrySL provenance predicate. The documented API permits null and provider-default selection.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Retain the negotiating TLS context; do not pin a single TLS version merely to satisfy the rule.

- The reviewed code creates a custom key manager that selects a client-certificate alias by handshake host and retrieves its private key and certificate chain through Android KeyChain.
- The repository describes gateways that may demand a client certificate, but this does not establish that they require a non-factory-produced KeyManager array.
- A null randomness argument is permitted by the documented API but does not directly satisfy the rule's randomized predicate.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C3, C4

**Strategy:** Retain the negotiating TLS context; do not pin a single TLS version merely to satisfy the rule.

## External sources

- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SSLContext.crysl) — The rule declares SPEC javax.net.ssl.SSLContext, the three-argument init event, and generatedKeyManagers[km] among its required predicates.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/net/ssl/SSLContext.html) — SSLContext is a secure-socket protocol implementation; init accepts key managers, trust managers and randomness, including null arguments.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/net/ssl/KeyManagerFactory.html) — A KeyManagerFactory can be initialized with key material and provide a KeyManager array through getKeyManagers().
- [official](https://docs.oracle.com/en/java/javase/26/security/java-secure-socket-extension-jsse-reference-guide.html) — The guide describes a null key-manager array as resulting in an empty key manager and distinguishes it from the internal default context's default key manager.
- [official](https://docs.oracle.com/en/java/javase/11/security/java-secure-socket-extension-jsse-reference-guide.html) — TLS 1.3 is not directly compatible with earlier versions and differs in areas including cipher suites and certificate signature support.
- [official](https://docs.oracle.com/en/java/javase/11/docs/api/java.base/javax/net/ssl/SSLContext.html) — The Java SE 11 API's required SSLContext protocol list does not include TLSv1.3.
- [official](https://docs.oracle.com/en/java/javase/21/docs/specs/security/standard-names.html) — A version-specific SSLContext protocol name may support other TLS versions.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/net/ssl/SSLParameters.html) — SSLParameters documents endpoint-identification configuration.
- [official](https://www.rfc-editor.org/rfc/rfc9846.html#section-4.5.1) — TLS 1.3 specifies Certificate and CertificateVerify behavior for client certificate authentication.
- [official](https://developer.android.com/reference/javax/net/ssl/SSLContext#init(javax.net.ssl.KeyManager[],%20javax.net.ssl.TrustManager[],%20java.security.SecureRandom)) — The km parameter supplies authentication-key sources or may be null; the documentation does not state that a non-null array must come from a KeyManagerFactory.
