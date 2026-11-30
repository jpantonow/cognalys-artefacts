<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `setEnabledProtocols`

**Project:** `de.danoeh.antennapod.debug_3120395.apk`  
**Class:** `org.conscrypt.ConscryptEngineSocket`  
**Specification:** `SSLEngineSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `UNCONFIRMED_FINDING`

## Interpretation

No root cause was confirmed. This may be a false positive, but it can also mean that required runtime or source evidence is missing.

## Evidence status

- **Cause:** `unknown`
- **Detector violation:** `unknown`
- **Runtime security impact:** `not_established`
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the observed call sequence is not one SSLEngineSpec accepts

## Confirmed cause

No source-level cause for the reported InvalidSequenceOfMethodCalls order violation is confirmed. BYTE-001 shows only a forwarding protocol setter; the required SSLEngine-governed receiver, paired cipher-suite setter, and nonpermitted call order are unestablished.

## Confirmed facts

- The analyzed APK contains a public final ConscryptEngineSocket.setEnabledProtocols(String[]) method whose supplied bytecode delegates to ConscryptEngine.setEnabledProtocols(String[]).
- The supplied SSLEngineSpec declares javax.net.ssl.SSLEngine as its governed type and declares setEnabledCipherSuites(String[]) and setEnabledProtocols(String[]) as its two configuration events.
- SSLEngineSpec permits exactly the event orders EnableCipher followed by EnableProtocol, or EnableProtocol followed by EnableCipher.
- The supplied SSLEngineSpec requires the protocol-array elements to be within TLSv1.2 and TLSv1.3 and applies conditional cipher-suite allowlists for TLSv1.2 and TLSv1.3 protocol values.
- Official SSLEngine documentation requires direct setter inputs to be non-null and supported by the engine for successful calls, and recommends configuration before handshake-triggering operations.
- The supplied repository call-site inventory lists two calls named setEnabledProtocols in AntennaPodSslSocketFactory: one receiver resolves to javax.net.ssl.SSLSocket and the other receiver remains unresolved.

## Unsupported hypotheses

- The dependency context identifies org.conscrypt:conscrypt-android:2.5.3 as a likely transitive dependency candidate for the reported org.conscrypt class, but does not establish class-to-artifact ownership.

## Missing evidence

- Whether org.conscrypt.ConscryptEngine is a javax.net.ssl.SSLEngine subtype and whether the reporting detector applies SSLEngineSpec to that type or to forwarding socket methods.
- Whether a cipher-suite enablement call occurs on the same engine instance as the delegated protocol-enablement call.
- Whether both rule events execute on one feasible path in either permitted order.
- What String[] protocol and cipher-suite values are passed at runtime, and whether they satisfy the rule constraints.
- Whether the relevant direct setters succeed with values supported by the active Conscrypt provider.
- Whether later configuration replaces these values before a handshake, and whether a handshake begins or completes.
- Which exact resolved artifact supplies the reported ConscryptEngineSocket class.

## Predicate assessment

### `The governed receiver receives one cipher-suite enablement event and one protocol enablement event in either permitted rule order.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-003. The supplied bytecode establishes only a delegated call named setEnabledProtocols on a ConscryptEngine field. It does not establish a cipher-suite enablement call, receiver identity across both calls, or their executable order.

### `The receiver of the delegated protocol-enablement call resolves to javax.net.ssl.SSLEngine or to a subtype matched by the SSLEngineSpec rule.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-003. The bytecode identifies the receiver as org.conscrypt.ConscryptEngine. The supplied rule governs javax.net.ssl.SSLEngine, while no supplied type-hierarchy evidence establishes whether ConscryptEngine is a governed subtype or how the detector matches subtypes, wrappers, or delegation.

### `The runtime protocol array passed to the governed protocol-enablement event contains only TLSv1.2 and/or TLSv1.3 as required by SSLEngineSpec.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-003. The bytecode passes the method's String[] parameter to ConscryptEngine.setEnabledProtocols, but supplies no array contents or runtime value flow.

### `When the protocol-array condition selects a conditional cipher-suite allowlist, the runtime cipher-suite array contains only values from that applicable allowlist.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-003. No cipher-suite enablement invocation or cipher-suite array value is supplied for the reported receiver or delegated engine.

### `The relevant direct enablement setters return successfully with non-null values supported by the active engine.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-001. The documented API requires non-null supported values for successful direct setter calls. The supplied bytecode contains no return-status, array-content, provider-support, or exception-path evidence.

### `The configuration relevant to the handshake of interest occurs before handshake initiation and is not superseded before that handshake.` — unknown (the evidence does not decide)

Evidence IDs: WEB-001. No handshake event, later configuration, or execution trace is supplied. The SSLEngine documentation states that configuration should occur before the initial handshake-triggering operation.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not change application code or upgrade/override a dependency from this finding. First establish the class-owning resolved artifact and version, then obtain an authoritative Conscrypt advisory, changelog, or fix commit identifying an affected version and fixed release. If a supported dependency fix exists, upgrade the declared direct dependency or its parent dependency if it is transitive; do not force a transitive Conscrypt version independently.

- The analyzed APK contains a public final ConscryptEngineSocket.setEnabledProtocols(String[]) method whose supplied bytecode delegates to ConscryptEngine.setEnabledProtocols(String[]).
- The supplied SSLEngineSpec declares javax.net.ssl.SSLEngine as its governed type and declares setEnabledCipherSuites(String[]) and setEnabledProtocols(String[]) as its two configuration events.
- SSLEngineSpec permits exactly the event orders EnableCipher followed by EnableProtocol, or EnableProtocol followed by EnableCipher.
- The dependency context identifies org.conscrypt:conscrypt-android:2.5.3 as a likely transitive dependency candidate for the reported org.conscrypt class, but does not establish class-to-artifact ownership.
- The supplied evidence does not establish that the reported delegated method is governed by SSLEngineSpec or that the rule-defined order requirement is violated in the analyzed APK.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-006, CLM-008

**Strategy:** Do not change application code or upgrade/override a dependency from this finding. First establish the class-owning resolved artifact and version, then obtain an authoritative Conscrypt advisory, changelog, or fix commit identifying an affected version and fixed release. If a supported dependency fix exists, upgrade the declared direct dependency or its parent dependency if it is transitive; do not force a transitive Conscrypt version independently.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/net/ssl/SSLEngine.html) — `SSLEngine` is transport-independent; configuration should occur before handshake-triggering operations; setters reject null or unsupported values; and enabled values are not necessarily negotiated.
- [official](https://docs.oracle.com/javase/8/docs/technotes/guides/security/jsse/JSSERefGuide.html) — TLS 1.3 has compatibility differences from earlier TLS versions, including its cipher suites, and applications that hardcode suites may require changes.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SSLEngine.crysl) — The declared specification is `javax.net.ssl.SSLEngine`, with `setEnabledCipherSuites(cipherSuites)` and `setEnabledProtocols(protocols)` events and the stated two-event order and constraints.
