<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `hash`

**Project:** `com.ds.avare_404.apk`  
**Class:** `com.google.firebase.crashlytics.internal.common.CommonUtils`  
**Specification:** `MessageDigestSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_FINDING_NO_SAFE_FIX`

## Interpretation

The detector violation was confirmed, but the available evidence does not support a safe automatic code change. This is not classified as a false positive.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `unknown`
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA-1

## Confirmed cause

The detector's rendered constraint message identifies SHA-1 as the algorithm associated with a modeled java.security.MessageDigest acquisition; SHA-1 is outside the verified MessageDigest rule allow-list. The actual Firebase Crashlytics artifact/version and implementation that produced this event are not established by the supplied repository evidence.

## Confirmed facts

- No repository source content for the reported CommonUtils.hash target method was supplied.
- The cached com.google.firebase:firebase-crashlytics:20.1.1 bytecode contains CommonUtils.hash(byte[], String), which invokes java.security.MessageDigest.getInstance(String), update(byte[]), and digest().
- In the cached hash(byte[], String) implementation, the algorithm supplied to MessageDigest.getInstance is method-provided rather than a literal established within the displayed bytecode.
- The direct firebase-crashlytics declaration has no explicit version expression, while the supplied dependency graph resolution is unavailable.
- The reviewed CrySL MessageDigest specification is scoped to java.security.MessageDigest and permits only SHA-256, SHA-384, and SHA-512 in its documented algorithm condition.
- SHA-1, SHA-256, SHA-384, and SHA-512 have distinct documented digest lengths, so any consumer that assumes a SHA-1-sized representation requires application-specific compatibility evidence.
- SHA-256 is documented as a required MessageDigest algorithm in each of the reviewed Java SE 8 and Java SE 25 sources; this does not establish support by the application's actual runtime provider.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which resolved firebase-crashlytics version supplies CommonUtils in the application build.
- Whether the resolved CommonUtils.hash invocation binds to java.security.MessageDigest and has the same implementation as cached 20.1.1.
- What value reaches the algorithm String parameter at the relevant factory call.
- Whether the digest-derived return value has persisted, transmitted, protocol, identity, security, external-process, or cross-release consumers.
- Whether the application runtime/provider supports a candidate governed algorithm.
- Which exact CrySL revision and detector behavior produced the reported result.

## Predicate assessment

### `The reported CommonUtils.hash invocation resolves to java.security.MessageDigest.getInstance in the artifact version actually resolved by this application.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, BYTE-001, DEP-001. The repository target source is empty, and the available bytecode is for cached firebase-crashlytics 20.1.1 rather than an artifact version shown to be resolved by the application. That cached bytecode does contain the JCA factory call, but it cannot establish the call binding for the application's resolved artifact.

### `The algorithm argument supplied to the relevant MessageDigest.getInstance call belongs to the CrySL allow-list of SHA-256, SHA-384, or SHA-512.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-005. In the cached 20.1.1 bytecode, the factory argument is the hash(byte[], String) method's second parameter; no exact resolved artifact source or value-flow evidence establishes the parameter value. The CrySL allow-list itself is established, but conformance of the reported invocation is not.

### `The cached firebase-crashlytics 20.1.1 hash(byte[], String) implementation performs MessageDigest acquisition before update(byte[]) and digest() on its successful path.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. The cached bytecode invokes MessageDigest.getInstance(String), stores the returned MessageDigest, then invokes update(byte[]) and digest() on that stored receiver. This predicate is limited to the cached 20.1.1 artifact and does not establish behavior of the application's resolved version.

### `One declared artifact and its resolved version are established as the source of the reported CommonUtils class.` — unknown (the evidence does not decide)

Evidence IDs: DEP-001, BYTE-001. The application directly declares com.google.firebase:firebase-crashlytics without a version and declares a Firebase BoM, but the dependency graph is unavailable. The cached artifact is version 20.1.1 and explicitly is not shown to match the resolved application artifact.

### `The digest value produced by the reported implementation is used only as an internal, live-data-recomputed in-process discriminator and has no persistence, network, protocol, identity, or security sink.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, BYTE-001, DEP-001. No exact target source, resolved callers, or derived-value consumer inventory was supplied. The cached method returns a hexified digest, but the evidence does not establish its consumers or compatibility contracts.

### `SHA-256 is available from the MessageDigest provider in the application's actual deployed runtime.` — unknown (the evidence does not decide)

Evidence IDs: WEB-001, WEB-002. Official Java SE 8 and Java SE 25 documentation list SHA-256 as required for those reviewed Java SE releases, but no deployed Android/JDK runtime or provider configuration was supplied.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not modify the Firebase BoM, firebase-crashlytics declaration, or impose a transitive version constraint from this packet. First resolve the relevant runtime dependency graph to identify the firebase-crashlytics version that supplies CommonUtils, then require an authoritative Firebase advisory, release note, or fix commit identifying an affected version and a later fixed version. Only then can a direct dependency/BOM update be evaluated; the direct declaration is versionless and currently mediated by the unresolved graph.

- No repository source content for the reported CommonUtils.hash target method was supplied.
- The direct firebase-crashlytics declaration has no explicit version expression, while the supplied dependency graph resolution is unavailable.
- The exact artifact version containing the reported implementation in the application is unknown from the supplied evidence.
- The reviewed CrySL MessageDigest specification is scoped to java.security.MessageDigest and permits only SHA-256, SHA-384, and SHA-512 in its documented algorithm condition.
- SHA-1, SHA-256, SHA-384, and SHA-512 have distinct documented digest lengths, so any consumer that assumes a SHA-1-sized representation requires application-specific compatibility evidence.

## Forward compatibility

**Status:** `unknown`

Claim IDs: C-001, C-004, C-005, C-006, C-007

**Strategy:** Do not modify the Firebase BoM, firebase-crashlytics declaration, or impose a transitive version constraint from this packet. First resolve the relevant runtime dependency graph to identify the firebase-crashlytics version that supplies CommonUtils, then require an authoritative Firebase advisory, release note, or fix commit identifying an affected version and a later fixed version. Only then can a direct dependency/BOM update be evaluated; the direct declaration is versionless and currently mediated by the unresolved graph.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; applications acquire an implementation with `getInstance`, use `update`/`digest`, and digest completion resets state. The reviewed Java SE 25 documentation identifies SHA-1, SHA-256, and SHA-384 as required algorithms.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — The reviewed Java SE 8 documentation lists MD5, SHA-1, and SHA-256 among required `MessageDigest` algorithms.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — JCA standard names are case-insensitive; SHA-1, SHA-256, SHA-384, and SHA-512 have distinct documented digest lengths.
- [official](https://csrc.nist.gov/projects/hash-functions/nist-policy-on-hash-functions) — NIST recommends transition away from SHA-1 as soon as possible, permits SHA-2 for all applications using secure hash algorithms, identifies SHA-2/SHA-3 as alternatives, and encourages SHA-256 at minimum where interoperability is required.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The specification is scoped by `SPEC java.security.MessageDigest`; it declares the quoted `getInstance`, `update`, and `digest` events, the quoted order clause, and an algorithm allow-list containing only SHA-256, SHA-384, and SHA-512.
