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

The default path selects an application-defined X509TrustManager that accepts every server certificate and passes it to SSLContext.init; it also installs an accept-all hostname verifier. The detector observed the application-defined manager in two runs. [C1, C2; SRC-001, RUN-001]

## Confirmed facts

- The default trust-all branch disables both server-certificate checking in its custom manager and hostname checking in its verifier.
- The runtime measurement reports an application-defined trust-manager class in the init array in two runs.
- The custom manager has a CustomX509TrustManager lint suppression; the supplied intent reading records no explanatory comment.
- The account UI permits entry of a FreshRSS server URL and selection of a client certificate; that client certificate is not evidence of server-certificate trust requirements.
- The requested TLS context name alone does not establish the enabled or negotiated protocol version.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which protocol versions are enabled on actual sockets, and which version is negotiated on a connection?
- Which concrete endpoints receive traffic from the reviewed clients, and do any require trust outside the platform trust store?
- What trust-manager implementation and trust material does Platform.get().platformTrustManager() select on the relevant runtime?
- Does SSLContext initialization and socket-factory installation succeed on each relevant runtime and input combination?

## Predicate assessment

### `The SSLContext getInstance protocol argument is TLSv1.2 or TLSv1.3.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source passes the literal TLS. This violates the CrySL literal constraint but does not establish a legacy negotiated protocol.

### `SSLContext initialization follows getInstance on the same context.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SEQ-001, SPEC-001. The returned context is assigned to sslContext and then initialized. This establishes call order, not satisfaction of the protocol or argument predicates.

### `The KeyManager array supplied to init has the generatedKeyManagers provenance required by CrySL.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source constructs a new array containing either an application-defined key manager or null; it does not pass a factory-generated array.

### `The TrustManager array supplied to init has the generatedTrustManagers provenance required by CrySL.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. Both branches are wrapped in a newly constructed arrayOf(trustManager), rather than passing a factory-returned array. The default branch's manager is application-defined and accepts all certificate chains.

### `The SecureRandom argument supplied to init satisfies the CrySL randomized predicate.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, WEB-001. The argument is null, not an explicitly randomized value. Null is allowed by the Java API but does not satisfy this CrySL provenance predicate.

### `The reviewed method avoids SSLContext.getDefault().` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The complete reviewed method calls getInstance and init, not getDefault.

### `The default configured trust manager validates server certificate chains.` — violated (the requirement does not hold)

Evidence IDs: SRC-001. The default trustAllCerts value is true, selecting a manager whose checkServerTrusted returns without checking the chain.

### `The default configured hostname verifier checks the requested hostname.` — violated (the requirement does not hold)

Evidence IDs: SRC-001. The default trust-all branch installs a hostname verifier that returns true for every input.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The SSLContext getInstance protocol argument is TLSv1.2 or TLSv1.3.**
  The source passes the literal TLS. This violates the CrySL literal constraint but does not establish a legacy negotiated protocol.

- **The KeyManager array supplied to init has the generatedKeyManagers provenance required by CrySL.**
  The source constructs a new array containing either an application-defined key manager or null; it does not pass a factory-generated array.

- **The TrustManager array supplied to init has the generatedTrustManagers provenance required by CrySL.**
  Both branches are wrapped in a newly constructed arrayOf(trustManager), rather than passing a factory-returned array. The default branch's manager is application-defined and accepts all certificate chains.

- **The SecureRandom argument supplied to init satisfies the CrySL randomized predicate.**
  The argument is null, not an explicitly randomized value. Null is allowed by the Java API but does not satisfy this CrySL provenance predicate.

- **The default configured trust manager validates server certificate chains.**
  The default trustAllCerts value is true, selecting a manager whose checkServerTrusted returns without checking the chain.

- **The default configured hostname verifier checks the requested hostname.**
  The default trust-all branch installs a hostname verifier that returns true for every input.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Keep the negotiating TLS context where custom TLS setup is needed; do not pin a protocol version. Use OkHttp’s default hostname verification and platform trust on the default path.

- The default trust-all branch disables both server-certificate checking in its custom manager and hostname checking in its verifier.
- The runtime measurement reports an application-defined trust-manager class in the init array in two runs.
- The account UI permits entry of a FreshRSS server URL and selection of a client certificate; that client certificate is not evidence of server-certificate trust requirements.
- The requested TLS context name alone does not establish the enabled or negotiated protocol version.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C4, C5

**Strategy:** Keep the negotiating TLS context where custom TLS setup is needed; do not pin a protocol version. Use OkHttp’s default hostname verification and platform trust on the default path.

## External sources

- [official](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/javax/net/ssl/SSLContext.html) — The reported TrustManager[] is the second init argument, and null is an allowed value.
- [official](https://docs.oracle.com/en/java/javase/26/security/java-secure-socket-extension-jsse-reference-guide.html) — Factory-created and correctly implemented custom trust managers are documented alternatives; changing trust management can change trust decisions.
- [official](https://docs.oracle.com/en/java/javase/17/security/java-secure-socket-extension-jsse-reference-guide.html) — Certificate trust and peer identity checking are distinct concerns.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SSLContext.crysl) — The init event is scoped to SSLContext and uses typed parameters; the source requires generatedTrustManagers[tm] but does not state the reported class-origin test.
- [official](https://docs.oracle.com/en/java/javase/21/docs/specs/security/standard-names.html) — A version-named context may support protocol versions other than the named version.
- [official](https://docs.oracle.com/en/java/javase/26/security/java-cryptography-architecture-jca-reference-guide.html) — PKCS12 and keystore migration are documented separately, not as a prerequisite for changing trust managers.
- [official](https://www.oracle.com/java/technologies/javase/11-relnote-issues.html) — Oracle documents TLS 1.3 support in JDK 11.
- [official](https://docs.oracle.com/en/java/javase/26/security/security-developer-guide.pdf) — Trust managers can be obtained by implementing the relevant interfaces or through a factory.
