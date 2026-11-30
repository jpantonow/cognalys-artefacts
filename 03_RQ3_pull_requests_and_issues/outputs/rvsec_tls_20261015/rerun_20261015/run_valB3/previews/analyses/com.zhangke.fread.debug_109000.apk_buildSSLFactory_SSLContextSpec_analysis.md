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

The reported SSLContext call passes SSL, which the detector rejects; the joint SSLParameters finding passes SSLv3 to setProtocols, which its own rule rejects. The latter assignment affects only a returned copy [C1, C3, SRC-001].

## Confirmed facts

- The method requests SSLContext.getInstance("SSL"); "SSL" was also measured at the governed call in two application runs.
- The supplied CrySL rule admits only TLSv1.2 and TLSv1.3 as context protocol literals, while the runtime detector measurement lists generic TLS among its expected values.
- The method writes SSLv3 to the protocols property of the context's returned defaultSSLParameters object.
- The OkHttp builder installs a hostname verifier that returns true for every invocation; the method uses a trust manager obtained from the default-algorithm TrustManagerFactory.
- The method suppresses two trust-manager lint checks. The repository reading identifies no option or build flag gating the reported path.

## Unsupported hypotheses

None reported.

## Missing evidence

- Does the TrustManagerFactory producer rule recognize the newly constructed trust-manager array?
- What are the actual socket-enabled protocols and negotiated protocol for connections using this client?
- What effect, if any, does writing the returned defaultSSLParameters object's protocols have on the sockets used by this Android provider and client?
- Which compiled rule and detector implementation explain the reported acceptance of generic TLS, given the different supplied CrySL whitelist?
- Which endpoints are reached through these client consumers, and do any require behavior that conflicts with the relevant rule?

## Predicate assessment

### `SSLContext.getInstance uses a protocol admitted by the reported detector.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, RUN-001. The source passes "SSL", and the runtime measurement recorded that value in two runs. The measured expected values include TLS, TLSv1.2 and TLSv1.3.

### `SSLContext.getInstance uses exactly TLSv1.2 or TLSv1.3 as required by the supplied CrySL rule.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source passes "SSL". The verified rule's literal whitelist differs from the reported detector's expected values.

### `SSLContext initialization follows getInstance on the same context.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The context returned by getInstance is assigned to sslContext and then initialized. This establishes call order, not satisfaction of the protocol or argument predicates.

### `The key-manager argument satisfies generatedKeyManagers.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The method passes null, which does not directly satisfy the CrySL provenance predicate. The API permits null for provider-default selection.

### `The trust-manager array argument satisfies generatedTrustManagers.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. A trust manager obtained from a TrustManagerFactory is placed in a newly constructed array. The supplied evidence does not establish that this array satisfies the CrySL producer predicate.

### `The SecureRandom argument satisfies randomized.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The method passes null, which does not directly satisfy the CrySL provenance predicate. This does not establish that the provider's runtime randomness is insecure.

### `The reviewed SSLContext trace avoids SSLContext.getDefault().` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The complete reviewed method obtains its context with getInstance and contains no getDefault call.

### `The SSLParameters protocol values set by the method are limited to TLSv1.2 and TLSv1.3.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, WEB-008. The method assigns an array containing SSLv3 to the protocols property of the returned defaultSSLParameters object. This literal mismatch is the joint finding; it does not by itself establish that a connection enables or negotiates SSLv3.

### `Connections using this client do not negotiate SSLv3.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-008. The supplied citable evidence does not establish the actual socket protocol settings or a handshake result.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The key-manager argument satisfies generatedKeyManagers.**
  The method passes null, which does not directly satisfy the CrySL provenance predicate. The API permits null for provider-default selection.

- **The SecureRandom argument satisfies randomized.**
  The method passes null, which does not directly satisfy the CrySL provenance predicate. This does not establish that the provider's runtime randomness is insecure.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `True`

**Safe strategy:** Use the negotiating TLS context rather than pinning a version. On Android, SSL and TLS select the same provider context, so this selector change alone does not alter negotiated protocols. OkHttp 4.12.0 already excludes deprecated protocols by default; add no filter.

- The method requests SSLContext.getInstance("SSL"); "SSL" was also measured at the governed call in two application runs.
- The supplied CrySL rule admits only TLSv1.2 and TLSv1.3 as context protocol literals, while the runtime detector measurement lists generic TLS among its expected values.
- The method writes SSLv3 to the protocols property of the context's returned defaultSSLParameters object.
- The OkHttp builder installs a hostname verifier that returns true for every invocation; the method uses a trust manager obtained from the default-algorithm TrustManagerFactory.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C1, C2, C3, C4

**Strategy:** Use the negotiating TLS context rather than pinning a version. On Android, SSL and TLS select the same provider context, so this selector change alone does not alter negotiated protocols. OkHttp 4.12.0 already excludes deprecated protocols by default; add no filter.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/SSLContext.html) — SSLContext creates secure-socket factories and engines; null init arguments and getDefault() have documented API semantics.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html#sslcontext-algorithms) — SSL and TLS are standard names; version-specific context names may support other protocol versions.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-secure-socket-extension-jsse-reference-guide.html) — Enabled-protocol controls and TLS 1.3 migration considerations are separate from the requested context name.
- [official](https://www.oracle.com/java/technologies/javase/8u261-relnotes.html) — Oracle JDK 8u261 added TLS 1.3 and described relevant compatibility and configuration behavior.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SSLContext.crysl) — The quoted Get clause covers one- and two-argument getInstance forms and constrains protocol to TLSv1.2 or TLSv1.3.
- [primary](https://www.rfc-editor.org/rfc/rfc5246.html) — TLS 1.2 is specified by RFC 5246.
- [primary](https://www.rfc-editor.org/rfc/rfc8446.html) — TLS 1.3 is specified by RFC 8446.
- [primary](https://www.rfc-editor.org/rfc/rfc7568.html#section-3) — SSLv3 must not be used, and negotiation of SSLv3 from any TLS version must not be permitted.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html) — SSL and TLS are SSLContext algorithm names, and a version-named context may support other versions.
