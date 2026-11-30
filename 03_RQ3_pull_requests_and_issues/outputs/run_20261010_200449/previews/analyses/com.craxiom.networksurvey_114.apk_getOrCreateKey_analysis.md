<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `getOrCreateKey`

**Project:** `com.craxiom.networksurvey_114.apk`  
**Class:** `com.craxiom.networksurvey.util.CryptoManager`  
**Specification:** `KeyStoreSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_CAUSE_ONLY_NO_SAFE_FIX`

## Interpretation

Repository behavior and a root cause were confirmed, but the detector violation itself remains unconfirmed or unknown. No safe automatic code change is authorized.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `not_confirmed`
- **Runtime security impact:** `non_security`
- **Scope:** `complete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the observed call sequence is not one KeyStoreSpec accepts

## Confirmed cause

The reported order violation is the verified KeyStoreSpec known false-positive shape: Android application code reads an AndroidKeyStore secret key with getEntry(alias, null) and SecretKeyEntry.secretKey rather than the rule's required GetEntry-then-GetKey sequence. Separately, the source violates the rule's factory-type constraint because it passes AndroidKeyStore, which is also a verified Android-specific whitelist false-positive shape.

## Confirmed facts

- The reviewed source uses java.security.KeyStore: it imports that type, calls KeyStore.getInstance with one argument, and invokes getEntry through a KeyStore-typed keyStore property.
- KeyStoreSpec governs java.security.KeyStore and defines the accepted protocol as Get, Load, followed by zero or more read repetitions of optional GetEntry then GetKey or write repetitions of SetEntry then Store.
- The source-level KeyStore sequence reaches GetEntry after initialization but does not perform the required modeled GetKey successor in getOrCreateKey.
- The KeyStoreSpec factory-type constraint is not met because the source passes the literal AndroidKeyStore rather than one of the specification's five accepted type strings.
- The static source establishes invocations but does not establish that load or getEntry completed normally, that an alias exists, or that the resulting entry has the expected runtime value.
- The source does not establish hardware-backed storage, runtime provider support, or a general runtime security property merely from the AndroidKeyStore type string.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the AndroidKeyStore provider is present and accepts this initialization on every deployed device/runtime.
- Whether load(null) and getEntry complete normally at runtime, including alias existence and entry recoverability.
- Which detector version and configuration generated the original report and whether it uses the same KeyStoreSpec semantics represented by the verified specification.
- Whether the syntactically discovered encrypt/decrypt call expressions resolve to CryptoManager.getOrCreateKey or the same-named method in NsAnalyticsCryptoManager.

## Predicate assessment

### `The KeyStore interaction must follow the KeyStoreSpec protocol order.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source initializes keyStore with KeyStore.getInstance(...).apply { load(null) } and getOrCreateKey then invokes keyStore.getEntry(KEY_ALIAS, null). The protocol permits GetEntry only as the optional event immediately preceding GetKey in a read repetition. The method instead casts the returned Entry to KeyStore.SecretKeyEntry and reads secretKey; it contains no modeled KeyStore.getKey invocation before returning or creating a key. Thus the observed source-level interaction is not accepted by the specified order.

### `Each modeled GetEntry event in the KeyStoreSpec read branch must be immediately followed by a modeled GetKey event on the same tracked KeyStore object.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. getOrCreateKey invokes keyStore.getEntry(KEY_ALIAS, null), then uses the resulting SecretKeyEntry.secretKey or calls createKey(). No KeyStore.getKey invocation occurs in the complete supplied body of getOrCreateKey. The specification defines the read branch as GetEntry? followed by GetKey.

### `The type argument passed to a modeled KeyStore.getInstance call must be one of JCEKS, JKS, DKS, PKCS11, or PKCS12.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. ANDROID_KEYSTORE is declared in CryptoManager as the literal "AndroidKeyStore" and is passed to the resolved java.security.KeyStore.getInstance call. That literal is not one of the five values required by the specification.

### `The modeled GetEntry call must occur after Get and Load on the same keyStore object.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The keyStore property is initialized from KeyStore.getInstance(ANDROID_KEYSTORE).apply { load(null) }, and getOrCreateKey invokes getEntry through that keyStore property. The source therefore establishes the source-level Get, Load, and subsequent GetEntry sequence for this property.

### `The deployed runtime provider must support the requested AndroidKeyStore type.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-003. The source requests the AndroidKeyStore literal, and Android documentation identifies that type, but the supplied evidence does not establish the provider configuration or behavior on each deployed runtime.

### `The observed load invocation must complete normally and initialize the keystore at runtime.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source establishes an invocation of load(null), but static invocation evidence does not establish normal completion, provider acceptance, unlocking, or initialization success.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The type argument passed to a modeled KeyStore.getInstance call must be one of JCEKS, JKS, DKS, PKCS11, or PKCS12.**
  ANDROID_KEYSTORE is declared in CryptoManager as the literal "AndroidKeyStore" and is passed to the resolved java.security.KeyStore.getInstance call. That literal is not one of the five values required by the specification.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Retain the documented AndroidKeyStore read idiom and classify this KeyStoreSpec result as the rule's documented Android false-positive shape; do not alter the application solely to satisfy the generic Java KeyStore automaton or its factory-type whitelist.

- The reviewed source uses java.security.KeyStore: it imports that type, calls KeyStore.getInstance with one argument, and invokes getEntry through a KeyStore-typed keyStore property.
- The source-level KeyStore sequence reaches GetEntry after initialization but does not perform the required modeled GetKey successor in getOrCreateKey.
- The KeyStoreSpec factory-type constraint is not met because the source passes the literal AndroidKeyStore rather than one of the specification's five accepted type strings.

## Forward compatibility

**Status:** `preserved`

Claim IDs: CLM-001, CLM-003, CLM-004

**Strategy:** Retain the documented AndroidKeyStore read idiom and classify this KeyStoreSpec result as the rule's documented Android false-positive shape; do not alter the application solely to satisfy the generic Java KeyStore automaton or its factory-type whitelist.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/KeyStore.html) — Java `KeyStore` governs a provider-defined repository of keys and certificates; normally instantiated stores must be loaded before access, while specified file-based `getInstance` overloads return loaded stores.
- [official](https://docs.oracle.com/en/java/javase/27/security/java-cryptography-architecture-jca-reference-guide.html) — Oracle recommends PKCS12 in current JDKs and documents `keytool -importkeystore` for importing entries between keystores/types.
- [official](https://developer.android.com/privacy-and-security/keystore) — Android documents `KeyStore.getInstance("AndroidKeyStore")` followed by `load(null)`, and identifies Android Keystore availability from API level 18.
- [official](https://developer.android.com/reference/java/security/KeyStore) — Android API reference documents supported Android keystore types, including `AndroidKeyStore`, `AndroidCAStore`, BKS, and PKCS12.
- [official](https://developer.android.com/reference/android/security/keystore/KeyProperties) — Android's official `KeyProperties` reference does not document an `ANDROID_KEYSTORE` constant.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/KeyStore.crysl) — The rule is scoped as `SPEC java.security.KeyStore` and declares the specified event patterns, order expression, type whitelist, and password constraints.
