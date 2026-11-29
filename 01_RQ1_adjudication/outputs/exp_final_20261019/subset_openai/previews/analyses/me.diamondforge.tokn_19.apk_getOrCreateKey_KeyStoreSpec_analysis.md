<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `getOrCreateKey`

**Project:** `me.diamondforge.tokn_19.apk`  
**Class:** `me.diamondforge.tokn.security.KeystoreManager`  
**Specification:** `KeyStoreSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `non_security`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the observed call sequence is not one KeyStoreSpec accepts

## Confirmed cause

The reported order requirement is violated: the same resolved java.security.KeyStore instance is created with getInstance("AndroidKeyStore"), loaded with load(null), then read using getEntry(...), after which getOrCreateKey returns the SecretKeyEntry secretKey without the modeled getKey event required by the CrySL read branch (C-001, C-002, C-003, C-004). This is the rule's documented Android getEntry non-security violation shape, not a provider failure or key-exposure finding (C-006, C-007).

## Confirmed facts

- KeyStoreSpec governs java.security.KeyStore, and the target source uses java.security.KeyStore for both construction and the target getEntry invocation.
- The target lazy keystore initialization contains KeyStore.getInstance("AndroidKeyStore") followed by load(null) on the constructed KeyStore property.
- getOrCreateKey reads an entry through keystore.getEntry(KEY_ALIAS, null), obtains its SecretKeyEntry.secretKey, and returns that key.
- The target method's modeled KeyStore read sequence ends at GetEntry within that method rather than completing the CrySL read branch with GetKey.
- The source-selected AndroidKeyStore type is outside the verified CrySL type whitelist, independently of the reported order condition.
- Android documentation describes an AndroidKeyStore retrieval flow using getInstance("AndroidKeyStore"), load(null), and getEntry(alias, null), without requiring getKey after getEntry in that documented example.
- The static CrySL order mismatch does not establish that the KeyStore provider failed, that load failed, that getEntry returned an invalid value, or that key material was exposed.
- The supplied materials do not identify the detector release, configuration, or its handling of Kotlin delegation and interprocedural KeyStore object tracking.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the deployed Android/provider configuration supports AndroidKeyStore and whether load(null) completes successfully.
- Whether KEY_ALIAS exists at runtime and whether getEntry returns a non-null KeyStore.SecretKeyEntry.
- Whether a later getKey on the same KeyStore object occurs after a specific target getEntry invocation on a runtime trace.
- Which detector version and configuration issued the report, including its handling of Kotlin lazy delegation, unmodeled KeyStore calls, and interprocedural object tracking.
- Whether the observed static order/type rule mismatches have any runtime security impact; the supplied evidence does not establish such impact.

## Predicate assessment

### `The governed factory receiver and the target entry-read receiver resolve to java.security.KeyStore.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The target source explicitly imports java.security.KeyStore, declares the lazy property as KeyStore, constructs it with KeyStore.getInstance(...), and invokes keystore.getEntry(...). The verified specification governs java.security.KeyStore.

### `The KeyStore object used by getOrCreateKey is initialized by a Get event followed by a Load event before its target GetEntry event.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The lazy keystore property is initialized by KeyStore.getInstance(ANDROID_KEYSTORE).apply { load(null) }. getOrCreateKey subsequently accesses that same property for getEntry. The specification defines Get followed by Load as the required initialization prefix.

### `The type argument supplied to the modeled KeyStore.getInstance call is one of JCEKS, JKS, DKS, PKCS11, or PKCS12.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. ANDROID_KEYSTORE is declared in the target companion object as the literal "AndroidKeyStore". That literal is not among the verified CrySL rule's five permitted type strings.

### `Each target GetEntry event completes the modeled read branch by being followed by GetKey on the same KeyStore object.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, CALL-001, CALL-002, SPEC-001, RUN-001. getOrCreateKey invokes keystore.getEntry(KEY_ALIAS, null), extracts SecretKeyEntry.secretKey, and returns. No getKey invocation occurs after that getEntry within getOrCreateKey. Its resolved direct callers encrypt and decrypt proceed to Cipher operations after getOrCreateKey returns. The verified protocol permits GetEntry only as the optional event immediately before GetKey in its read branch. The runtime measurement also recorded the order report at the getEntry source location in all 99 measured runs.

### `The deployed runtime has a provider that supports the selected AndroidKeyStore type and successfully initializes it for this application.` — unknown (the evidence does not decide)

Evidence IDs: . The source selects the AndroidKeyStore literal and calls load(null), but the supplied source and runtime measurement do not establish provider availability or successful completion of load on deployed devices.

### `The target getEntry invocation returns a non-null KeyStore.SecretKeyEntry with a usable secretKey at runtime.` — unknown (the evidence does not decide)

Evidence IDs: . The source casts the getEntry result and accesses secretKey, but static invocation evidence and the supplied runtime order measurement do not establish the returned entry value, subtype, or normal completion.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The type argument supplied to the modeled KeyStore.getInstance call is one of JCEKS, JKS, DKS, PKCS11, or PKCS12.**
  ANDROID_KEYSTORE is declared in the target companion object as the literal "AndroidKeyStore". That literal is not among the verified CrySL rule's five permitted type strings.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `False`

**Safe strategy:** Preserve the AndroidKeyStore provider selection and required load(null) initialization. Replace the Android-specific getEntry(...)/SecretKeyEntry retrieval path with the equivalent direct KeyStore key-read form that satisfies the reported read-order predicate, while preserving the returned secret key consumed by Cipher initialization. Do not substitute a whitelisted desktop keystore type merely to satisfy the separate CrySL type constraint.

- KeyStoreSpec governs java.security.KeyStore, and the target source uses java.security.KeyStore for both construction and the target getEntry invocation.
- The target lazy keystore initialization contains KeyStore.getInstance("AndroidKeyStore") followed by load(null) on the constructed KeyStore property.
- getOrCreateKey reads an entry through keystore.getEntry(KEY_ALIAS, null), obtains its SecretKeyEntry.secretKey, and returns that key.
- The target method's modeled KeyStore read sequence ends at GetEntry within that method rather than completing the CrySL read branch with GetKey.
- The source-selected AndroidKeyStore type is outside the verified CrySL type whitelist, independently of the reported order condition.
- Android documentation describes an AndroidKeyStore retrieval flow using getInstance("AndroidKeyStore"), load(null), and getEntry(alias, null), without requiring getKey after getEntry in that documented example.
- The static CrySL order mismatch does not establish that the KeyStore provider failed, that load failed, that getEntry returned an invalid value, or that key material was exposed.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C-001, C-002, C-003, C-004, C-005, C-006, C-007

**Strategy:** Preserve the AndroidKeyStore provider selection and required load(null) initialization. Replace the Android-specific getEntry(...)/SecretKeyEntry retrieval path with the equivalent direct KeyStore key-read form that satisfies the reported read-order predicate, while preserving the returned secret key consumed by Cipher initialization. Do not substitute a whitelisted desktop keystore type merely to satisfy the separate CrySL type constraint.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/KeyStore.html) — `KeyStore` is provider-backed key/certificate storage; normally instantiated keystores must be loaded before access; persistence format is implementation-specific; PKCS12 is mandatory on Java platforms.
- [official](https://developer.android.com/privacy-and-security/keystore) — Android documents `KeyStore.getInstance("AndroidKeyStore")`, followed by `load(null)` and `getEntry(alias, null)`; Android Keystore begins at API level 18.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/KeyStore.crysl) — The rule declares `SPEC java.security.KeyStore`, models specific method arities, requires `Get, Load, ((GetEntry?, GetKey) | (SetEntry, Store))*`, and whitelists five keystore type strings.
