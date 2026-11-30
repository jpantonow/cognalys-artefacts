<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `insertConscrypt`

**Project:** `xyz.zedler.patrick.grocy.debug_64.apk`  
**Class:** `xyz.zedler.patrick.grocy.util.NetUtil`  
**Specification:** `SSLContextSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `unknown`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

SSLContext.getDefault() is forbidden by the expert SSLContext.crysl

## Confirmed cause

The reported forbidden-call requirement is violated: insertConscrypt invokes javax.net.ssl.SSLContext.getDefault(), which SSLContextSpec expressly forbids. The same local trace then creates an SSLEngine without the rule-required compliant Get → Init lifecycle; it also lacks the required exact getInstance protocol constraint. [CLM-001, CLM-002; SRC-001, SPEC-001]

## Confirmed facts

- NetUtil.insertConscrypt inserts a Conscrypt provider and then calls SSLContext.getDefault().createSSLEngine().
- The reviewed SSLContext usage is governed by SSLContextSpec, whose compliance contract forbids SSLContext.getDefault() and requires the Get → Init → optional Engine lifecycle.
- MainActivity.onCreate constructs NetUtil and calls insertConscrypt().
- The runtime detector reported its SSLContext rule at NetUtil.java:87 in two supplied application runs.
- The supplied runtime explorers executed insertConscrypt but did not observe WebSocketClient or TLS execution.
- An SSLContext acquisition method alone does not establish the enabled or negotiated TLS protocol because those are configured and determined on derived connection objects and during the handshake.

## Unsupported hypotheses

None reported.

## Missing evidence

- Does WebSocketClient use SSLContext.getDefault(), the SSLEngine created in insertConscrypt(), another SSLContext, or a library-managed TLS configuration?
- Which JSSE/Conscrypt provider and platform configuration supplies the default SSLContext at runtime?
- Which protocols are enabled on the connection object actually used for WebSocketClient connections?
- What TLS protocol, cipher suite, server identity, and certificate-validation outcome are negotiated in real connections?
- What trust-manager and hostname-verification behavior does the external WebSocketClient transport use?

## Predicate assessment

### `The SSLContext trace avoids calling SSLContext.getDefault().` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The reviewed method directly calls SSLContext.getDefault() before creating its SSLEngine. SSLContextSpec explicitly forbids that resolved event.

### `The SSLContext trace acquires the context through SSLContext.getInstance with a requested protocol of exactly TLSv1.2 or TLSv1.3.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The reviewed trace instead obtains the context through SSLContext.getDefault(); it contains no SSLContext.getInstance call with either permitted protocol literal. The CrySL compliance contract requires the allowed Get event and its protocol constraint.

### `The SSLContext trace performs required initialization after context acquisition and before createSSLEngine().` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source chains createSSLEngine() directly from SSLContext.getDefault() and contains no SSLContext.init(...) call. SSLContextSpec requires Get followed by Init before the optional Engine event.

### `Connections served by the relevant TLS transport have enabled protocols that exclude deprecated protocol versions.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SUP-002. The reviewed method only reads and conditionally logs the enabled protocols of a locally created SSLEngine. It does not configure enabled protocols, and the supplied evidence does not establish whether that engine or the default context is used by WebSocketClient connections.

### `The actual TLS handshakes negotiate only acceptable protocol versions.` — unknown (the evidence does not decide)

Evidence IDs: SUP-001, SUP-002, WEB-002. No supplied handshake result identifies a negotiated protocol. The supplied runtime explorers report that TLS and WebSocketClient execution were not observed.

### `The TLS transport retains certificate validation and hostname verification.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SUP-001. The target source does not configure trust managers or hostname verification, and the WebSocketClient implementation/configuration is outside the supplied repository evidence. No runtime handshake or certificate-validation outcome is supplied.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The SSLContext trace avoids calling SSLContext.getDefault().**
  The reviewed method directly calls SSLContext.getDefault() before creating its SSLEngine. SSLContextSpec explicitly forbids that resolved event.

- **The SSLContext trace acquires the context through SSLContext.getInstance with a requested protocol of exactly TLSv1.2 or TLSv1.3.**
  The reviewed trace instead obtains the context through SSLContext.getDefault(); it contains no SSLContext.getInstance call with either permitted protocol literal. The CrySL compliance contract requires the allowed Get event and its protocol constraint.

- **The SSLContext trace performs required initialization after context acquisition and before createSSLEngine().**
  The source chains createSSLEngine() directly from SSLContext.getDefault() and contains no SSLContext.init(...) call. SSLContextSpec requires Get followed by Init before the optional Engine event.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Remove the isolated debug-only SSLContext.getDefault().createSSLEngine() trace and its dependent protocol/cipher logging from insertConscrypt, while retaining Conscrypt provider insertion. Do not replace it with a pinned TLSv1.2 context merely to retain the diagnostic: that would create an unrelated context and can unnecessarily exclude TLS 1.3. No transport protocol configuration is changed by this bounded edit.

- NetUtil.insertConscrypt inserts a Conscrypt provider and then calls SSLContext.getDefault().createSSLEngine().
- The reviewed SSLContext usage is governed by SSLContextSpec, whose compliance contract forbids SSLContext.getDefault() and requires the Get → Init → optional Engine lifecycle.
- The supplied runtime explorers executed insertConscrypt but did not observe WebSocketClient or TLS execution.
- An SSLContext acquisition method alone does not establish the enabled or negotiated TLS protocol because those are configured and determined on derived connection objects and during the handshake.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-005, CLM-006

**Strategy:** Remove the isolated debug-only SSLContext.getDefault().createSSLEngine() trace and its dependent protocol/cipher logging from insertConscrypt, while retaining Conscrypt provider insertion. Do not replace it with a pinned TLSv1.2 context merely to retain the diagnostic: that would create an unrelated context and can unnecessarily exclude TLS 1.3. No transport protocol configuration is changed by this bounded edit.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/SSLContext.html) — `getDefault()` returns an immediately usable default context; explicit contexts are acquired through `getInstance` and initialized with `init`; null `init` arguments have documented provider-default behavior.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-secure-socket-extension-jsse-reference-guide.html) — Enabled protocol and other connection parameters are configured on connection objects and through `SSLParameters`, separately from context acquisition.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — `TLS`, `TLSv1.2`, and `TLSv1.3` are `SSLContext` algorithm names; the `TLS` name supports some TLS version and may support other SSL/TLS versions.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SSLContext.crysl) — The rule declares `SPEC javax.net.ssl.SSLContext` and the forbidden clause `getDefault() => Get;`, with the separately declared `Get` protocol constraint and lifecycle requirements.
- [official](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/javax/net/ssl/SSLContext.html#getDefault()) — `SSLContext.getDefault()` is documented as a Java `SSLContext` API method.
