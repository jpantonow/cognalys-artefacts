<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `setEnabledProtocols`

**Project:** `ch.rmy.android.http_shortcuts_1104060001.apk`  
**Class:** `org.conscrypt.ConscryptEngineSocket`  
**Specification:** `SSLEngineSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `UNCONFIRMED_FINDING`

## Interpretation

No root cause was confirmed. This may be a false positive, but it can also mean that required runtime or source evidence is missing.

## Evidence status

- **Cause:** `unknown`
- **Detector violation:** `not_confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `complete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of TLSv1.2,TLSv1.3 but found TLSv1

## Confirmed cause

No source-level cause exists for the reported constraint violation: the rule observes a same-named setEnabledProtocols call under SPEC javax.net.ssl.SSLEngine, but the reviewed application statement is an SSLSocket setter invocation. This is a rule receiver-type overmatch, not an SSLEngine constraint violation.

## Confirmed facts

- `TLSEnabledSSLSocketFactory` delegates each shown `createSocket` overload to its wrapped `SSLSocketFactory` and passes the result to `withTLS(Socket)`.
- `withTLS` attempts an `SSLSocket` cast and, on success, assigns the literal array `TLSv1`, `TLSv1.1`, `TLSv1.2`, and `TLSv1.3` to that socket's enabled protocols.
- The supplied CrySL rule declares `SPEC javax.net.ssl.SSLEngine`, observes protocol and cipher-suite enablement events, requires both events in either order, and constrains the protocol-array elements to `TLSv1.2` and `TLSv1.3`.
- The reviewed source-level call is to the separate `SSLSocket` API rather than a call whose receiver resolves to `SSLEngine`.
- If the reviewed literal array were evaluated under the rule's stated protocol-array condition, its `TLSv1` and `TLSv1.1` elements would not satisfy that condition.

## Unsupported hypotheses

None reported.

## Missing evidence

- Does the reporting analyzer match an `SSLSocket` or `org.conscrypt.ConscryptEngineSocket` setter against the rule declared for `javax.net.ssl.SSLEngine`?
- Does the deployed provider support every literal protocol name, and does the setter return successfully?
- Does any caller configure cipher suites on the same runtime object, and can both configuration events occur on one feasible path in the required order?
- Does a relevant handshake begin and complete after this configuration, and which parameters are actually negotiated?
- Can later configuration replace the enabled protocols before the handshake of interest?

## Predicate assessment

### `The receiver of the reviewed protocol-setting call resolves to `javax.net.ssl.SSLEngine` or one of its subtypes.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, WEB-001, WEB-002, WEB-004. The call is made only after a Kotlin safe cast to `SSLSocket`, so its source-level receiver is `javax.net.ssl.SSLSocket`. The supplied rule explicitly governs `javax.net.ssl.SSLEngine`, which the external documentation distinguishes from `SSLSocket`.

### `The protocol array supplied by the reviewed `SSLSocket.enabledProtocols` setter contains only `TLSv1.2` and `TLSv1.3`.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, WEB-004. The exact inline array is `arrayOf("TLSv1", "TLSv1.1", "TLSv1.2", "TLSv1.3")`; therefore it contains values outside the stated two-name allowlist. This establishes the contents of this source-level socket setter argument, but does not establish that the SSLEngine rule governs the call.

### `The reviewed source file contains a `setEnabledCipherSuites` invocation paired with the protocol-setting configuration.` — violated (the requirement does not hold)

Evidence IDs: SRC-001. The complete supplied target source contains the protocol-setting `SSLSocket` call but no `setEnabledCipherSuites` invocation.

### `A feasible execution performs the two required configuration events on the same governed `SSLEngine` receiver in one of the rule's permitted orders.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-004. The rule requires both cipher-suite and protocol enablement events in either order. The reviewed call is statically an `SSLSocket` call and the target source contains no cipher-suite setter. Evidence outside this source would be needed to establish a governed same-receiver execution trace, and the supplied rule does not define analyzer receiver-matching semantics for this socket implementation.

### `The applicable configuration setter calls complete successfully before the initial handshake of interest.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-001. The supplied source establishes neither successful setter return nor a handshake initiation/completion event. API documentation makes both relevant to effective configuration, but runtime/provider and subsequent-use evidence is absent.

### `When the rule's conditional cipher-suite predicates apply, the enabled cipher-suite array satisfies the corresponding allowlist.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-004. No cipher-suite setter argument is present in the reviewed source. In addition, the supplied rule does not define its `elements(...)` handling for mixed protocol arrays beyond its written constraints.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The receiver of the reviewed protocol-setting call resolves to `javax.net.ssl.SSLEngine` or one of its subtypes.**
  The call is made only after a Kotlin safe cast to `SSLSocket`, so its source-level receiver is `javax.net.ssl.SSLSocket`. The supplied rule explicitly governs `javax.net.ssl.SSLEngine`, which the external documentation distinguishes from `SSLSocket`.

- **The reviewed source file contains a `setEnabledCipherSuites` invocation paired with the protocol-setting configuration.**
  The complete supplied target source contains the protocol-setting `SSLSocket` call but no `setEnabledCipherSuites` invocation.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not modify this socket configuration to satisfy the SSLEngine rule. Classify this finding as a receiver-type overmatch; any independent review of legacy TLS protocol enablement requires an SSLSocket-specific specification or project security policy.

- The supplied CrySL rule declares `SPEC javax.net.ssl.SSLEngine`, observes protocol and cipher-suite enablement events, requires both events in either order, and constrains the protocol-array elements to `TLSv1.2` and `TLSv1.3`.
- The reviewed source-level call is to the separate `SSLSocket` API rather than a call whose receiver resolves to `SSLEngine`.

## Forward compatibility

**Status:** `preserved`

Claim IDs: CLM-003, CLM-004

**Strategy:** Do not modify this socket configuration to satisfy the SSLEngine rule. Classify this finding as a receiver-type overmatch; any independent review of legacy TLS protocol enablement requires an SSLSocket-specific specification or project security policy.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/SSLEngine.html) — `SSLEngine` is a transport-independent SSL/TLS/DTLS engine; `setEnabledProtocols` configures enabled protocol versions; supported values can be queried; configuration must precede initial handshake-triggering operations; and enabled protocols need not be used in a session.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/SSLSocket.html) — `SSLSocket.setEnabledProtocols(String[])` configures protocol versions enabled on an SSL socket.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-secure-socket-extension-jsse-reference-guide.html) — JSSE documents protocol configuration surfaces, peer/cipher-suite interoperability considerations, and TLS 1.3 wire and behavioral compatibility considerations.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SSLEngine.crysl) — The rule declares `SPEC javax.net.ssl.SSLEngine`, observes `setEnabledCipherSuites(cipherSuites)` and `setEnabledProtocols(protocols)`, binds `String[]` arguments, requires the two events in either order, and constrains protocol elements to TLSv1.2 and TLSv1.3.
