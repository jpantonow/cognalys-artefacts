<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `getPackageCertificateHashBytes`

**Project:** `org.glpi.inventory.agent_39469.apk`  
**Class:** `com.google.android.gms.common.util.AndroidUtilsLight`  
**Specification:** `MessageDigestSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `UNCONFIRMED_FINDING`

## Interpretation

No root cause was confirmed. This may be a false positive, but it can also mean that required runtime or source evidence is missing.

## Evidence status

- **Cause:** `unknown`
- **Detector violation:** `unknown`
- **Runtime security impact:** `unknown`
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA1

## Confirmed cause

No source-level cause is confirmed. The packet does not contain the reported third-party method implementation or bytecode, and it does not map the class to a resolved artifact/version; therefore the reported SHA-1 argument cannot be corroborated in the target code.

## Confirmed facts

- The cited CrySL specification governs java.security.MessageDigest and requires its bound algorithm value to be one of SHA-256, SHA-384, or SHA-512.
- The supplied target-method evidence contains an empty content field and therefore establishes no source-level MessageDigest call, algorithm argument, event sequence, or digest-output derivation for the reported method.
- The supplied top-level build file declares the com.google.gms:google-services Gradle classpath dependency at version 4.3.14.
- The supplied build files do not explicitly declare com.google.android.gms:play-services-basement; this does not determine whether that artifact is resolved transitively.
- SHA-1 and the SHA-2 algorithms have different digest output sizes, so compatibility with any stored or exchanged digest representation cannot be determined from the MessageDigest API alone.

## Unsupported hypotheses

- The static dependency analysis identifies com.google.gms:google-services:4.3.14 as a likely dependency candidate for the reported class, but records that the external class is not declared by an established owning artifact in the checkout.

## Missing evidence

- Which resolved dependency artifact and version contain com.google.android.gms.common.util.AndroidUtilsLight in the built application?
- Does getPackageCertificateHashBytes invoke java.security.MessageDigest.getInstance, and if so, what exact algorithm value can reach that call?
- What receiver-specific update and digest calls, if any, occur after acquisition, and do their order and range predicates conform to the governing rule?
- How is the returned digest value consumed, including any persistence, network, protocol, identity, security, cross-process, or cross-release use?
- Which exact CrySL archive and detector version produced the report, and how does that detector normalize SHA algorithm names?

## Predicate assessment

### `The reported method contains a factory call resolved to java.security.MessageDigest.getInstance in a modeled overload.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The supplied target-method evidence contains no source content, so it does not establish a receiver-resolved MessageDigest factory invocation.

### `The algorithm selected by any modeled MessageDigest factory call in the reported method belongs to the governing allow-list.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-005. The governing CrySL rule permits SHA-256, SHA-384, and SHA-512, but the target method body and its algorithm expression are unavailable. The detector report is informational only and cannot establish the source-level algorithm value.

### `The reported method's receiver-specific MessageDigest event sequence conforms to the required Get followed by a permitted digest-computation branch.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-005. No target implementation, bytecode, receiver binding, or event trace was supplied. Therefore neither a Get event nor any update/digest branch can be established for this method.

### `Any modeled offset-and-length MessageDigest calls in the reported method satisfy the rule's applicable buffer-range and positive-length predicates.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-005. The supplied target-method evidence has no body, so it does not establish whether these overloads occur or, if they occur, their argument values and buffer lengths.

### `The reported external class is mapped to one declared artifact and resolved version in the supplied project configuration.` — unknown (the evidence does not decide)

Evidence IDs: DEP-001, SUP-001, SUP-002, SUP-003. The supplied build files declare a Google Services Gradle plugin and several Firebase dependencies, but no resolved dependency graph or dependency bytecode identifies which artifact supplies com.google.android.gms.common.util.AndroidUtilsLight. The static-analysis candidate is heuristic rather than an established artifact mapping.

### `The reported method's digest result is confined to an internal, recomputed, same-process comparison and has no persisted, transmitted, protocol, identity, or security consumer.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, DEP-001. No method implementation or return-value consumer inventory was supplied for the external class, so the case authorization conditions cannot be evaluated.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Classify this as a report in an external Google Play services class, not an application-source defect, until the resolved dependency graph maps com.google.android.gms.common.util.AndroidUtilsLight to an owning artifact and version. Then require an authoritative advisory, project changelog, or upstream fix commit identifying that version as defective and a later version as fixed before proposing a dependency update. If the resolved dependency is direct, edit its declared version; if transitive, propose upgrading the resolved parent rather than forcing the transitive version. Do not select com.google.gms:google-services:4.3.14 as an upgrade target: it is only a heuristic candidate and has not been established as the owner.

- The cited CrySL specification governs java.security.MessageDigest and requires its bound algorithm value to be one of SHA-256, SHA-384, or SHA-512.
- The supplied target-method evidence contains an empty content field and therefore establishes no source-level MessageDigest call, algorithm argument, event sequence, or digest-output derivation for the reported method.
- The supplied build files do not explicitly declare com.google.android.gms:play-services-basement; this does not determine whether that artifact is resolved transitively.
- The static dependency analysis identifies com.google.gms:google-services:4.3.14 as a likely dependency candidate for the reported class, but records that the external class is not declared by an established owning artifact in the checkout.
- SHA-1 and the SHA-2 algorithms have different digest output sizes, so compatibility with any stored or exchanged digest representation cannot be determined from the MessageDigest API alone.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-004, CLM-005, CLM-006

**Strategy:** Classify this as a report in an external Google Play services class, not an application-source defect, until the resolved dependency graph maps com.google.android.gms.common.util.AndroidUtilsLight to an owning artifact and version. Then require an authoritative advisory, project changelog, or upstream fix commit identifying that version as defective and a later version as fixed before proposing a dependency update. If the resolved dependency is direct, edit its declared version; if transitive, propose upgrading the resolved parent rather than forcing the transitive version. Do not select com.google.gms:google-services:4.3.14 as an upgrade target: it is only a heuristic candidate and has not been established as the owner.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; `getInstance` acquires implementations; `update` and `digest` process input; `digest(byte[])` is final update plus completion; unavailable algorithms can cause `NoSuchAlgorithmException`; and `isEqual` has its documented content-independent timing property.
- [official](https://docs.oracle.com/en/java/javase/20/docs/specs/security/standard-names.html) — SHA-1, SHA-256, SHA-384, and SHA-512 are distinct MessageDigest algorithms with 160-, 256-, 384-, and 512-bit outputs; standard names are preferred over aliases.
- [official](https://developer.android.com/reference/java/security/MessageDigest?authuser=4) — Android documents SHA-256, SHA-384, and SHA-512 MessageDigest support from API level 1 onward.
- [official](https://csrc.nist.gov/news/2022/nist-transitioning-away-from-sha-1-for-all-apps) — NIST describes SHA-1 collision-resistance weakness and a transition away from SHA-1 for cryptographic protection in all applications by December 31, 2030.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is `SPEC java.security.MessageDigest`, declares the listed `getInstance`, `update`, and `digest` event forms, orders them as `Get, (DWOU | (Update+, Digest))+`, and requires `algorithm in {"SHA-256", "SHA-384", "SHA-512"}` plus the listed offset/length conditions.
