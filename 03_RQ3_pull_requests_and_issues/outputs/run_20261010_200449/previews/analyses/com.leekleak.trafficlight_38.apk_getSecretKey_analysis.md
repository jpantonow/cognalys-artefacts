<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `getSecretKey`

**Project:** `com.leekleak.trafficlight_38.apk`  
**Class:** `com.leekleak.trafficlight.database.CryptoManager`  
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
- **Publication:** `eligible_after_validation`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the observed call sequence is not one KeyStoreSpec accepts

## Confirmed cause

The reported order condition is the documented false-positive shape: AndroidKeyStore is read through keyStore.getEntry(alias, null) followed by KeyStore.SecretKeyEntry.secretKey rather than keyStore.getKey(alias, password). The source contains no getKey call, which leaves the rule automaton, but this is the documented valid Android read idiom (CLM-003, CLM-005). Separately, the source literally violates the rule’s factory-type whitelist by supplying "AndroidKeyStore" (CLM-001, CLM-002, CLM-004).

## Confirmed facts

- CryptoManager initializes a java.security.KeyStore property using the literal type "AndroidKeyStore" and invokes load(null) during that property initialization.
- The KeyStoreSpec protocol is Get, Load, followed by repetitions of either the read branch GetEntry? then GetKey or the write branch SetEntry then Store; its factory-type whitelist excludes "AndroidKeyStore".
- getSecretKey reads keyStore.getEntry(alias, null), obtains a SecretKey through KeyStore.SecretKeyEntry.secretKey when possible, and does not invoke KeyStore.getKey in that method.
- The reviewed source has both a KeyStoreSpec factory-type constraint violation and a KeyStoreSpec read-branch order violation.
- The specification documents the source's AndroidKeyStore getEntry-to-SecretKeyEntry.secretKey read pattern as a known false-positive shape for this typestate rule.
- The resolved uses of getSecretKey supply KEY_ALIAS from encrypt and decrypt and HMAC_ALIAS from hashIdentifier.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the AndroidKeyStore provider is available and supports the selected type on every deployed device.
- Whether load(null) returns normally and whether a requested alias exists and yields a SecretKeyEntry at runtime.
- Which detector version and configuration generated the report, and whether it uses the supplied KeyStoreSpec revision and equivalent Kotlin/object-identity semantics.
- Whether any other active rules consume predicates that KeyStoreSpec could generate after compliant traces.

## Predicate assessment

### `The factory and entry-read receiver are instances of java.security.KeyStore governed by KeyStoreSpec.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. CryptoManager imports java.security.KeyStore, initializes keyStore with KeyStore.getInstance("AndroidKeyStore"), and invokes keyStore.getEntry(alias, null). KeyStoreSpec governs java.security.KeyStore receivers.

### `The KeyStore factory type argument is one of JCEKS, JKS, DKS, PKCS11, or PKCS12.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The only KeyStore factory invocation in the reviewed source supplies the literal "AndroidKeyStore", which is outside the five values required by the specification.

### `The KeyStore object is loaded after creation and before the getEntry access in getSecretKey.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The keyStore property is initialized by KeyStore.getInstance("AndroidKeyStore").apply { load(null) }, and getSecretKey later invokes getEntry on that property. This establishes the source-level Get-to-Load-to-GetEntry ordering for this object.

### `Each modeled GetEntry event in the read branch is immediately followed by a modeled GetKey event on the same KeyStore object.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, SEQ-001. On the cache-miss path, getSecretKey invokes keyStore.getEntry(alias, null), casts the returned entry to KeyStore.SecretKeyEntry, and reads its secretKey. The method contains no keyStore.getKey invocation. KeyStoreSpec permits GetEntry only as the optional event immediately preceding GetKey in its read branch.

### `The provider supports the selected AndroidKeyStore type and the load(null) invocation completes normally on deployed devices.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source establishes the requested type and the static load invocation, but it does not establish installed provider support or normal runtime completion.

### `The accessed alias exists and getEntry returns a recoverable KeyStore.SecretKeyEntry at runtime.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source performs a safe cast and falls back to createKey when the entry is absent or not a SecretKeyEntry, but source code cannot establish the runtime alias contents or returned entry subtype.

### `The detector configuration that produced the report uses rule semantics and Kotlin/object-identity handling equivalent to the supplied KeyStoreSpec.` — unknown (the evidence does not decide)

Evidence IDs: SPEC-001. The supplied specification is verified, but it does not identify the reporting detector version, configuration, or handling of Kotlin delegation and unresolved/interprocedural identity. Detector reproduction was not performed.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `False`

**Safe strategy:** No source change is appropriate. Retain the AndroidKeyStore getEntry(...)/SecretKeyEntry.secretKey read idiom; any future rule or analyzer update should recognize this documented AndroidKeyStore exception rather than requiring getKey(...).

- getSecretKey reads keyStore.getEntry(alias, null), obtains a SecretKey through KeyStore.SecretKeyEntry.secretKey when possible, and does not invoke KeyStore.getKey in that method.
- The reviewed source has both a KeyStoreSpec factory-type constraint violation and a KeyStoreSpec read-branch order violation.
- The specification documents the source's AndroidKeyStore getEntry-to-SecretKeyEntry.secretKey read pattern as a known false-positive shape for this typestate rule.

## Forward compatibility

**Status:** `preserved`

Claim IDs: CLM-003, CLM-005, CLM-004

**Strategy:** No source change is appropriate. Retain the AndroidKeyStore getEntry(...)/SecretKeyEntry.secretKey read idiom; any future rule or analyzer update should recognize this documented AndroidKeyStore exception rather than requiring getKey(...).

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/KeyStore.html) — KeyStore must normally be loaded before access; file-based getInstance overloads load it as part of instantiation; persistence is implementation dependent.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — Keystore types have distinct formats and are not generally compatible; PKCS12 is used for storage/transport; an Oracle-specific JKS-to-JCEKS conversion capability is documented.
- [official](https://developer.android.com/reference/java/security/KeyStore.html) — AndroidCAStore and AndroidKeyStore have documented API-level availability, alongside Android’s other listed keystore types.
- [official](https://developer.android.com/reference/android/security/keystore/KeyGenParameterSpec) — KeyGenParameterSpec is introduced in Android API level 23.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/KeyStore.crysl) — The rule declares `SPEC java.security.KeyStore`, enumerates the named event signatures, applies its ORDER expression, and constrains `type` and password variables.
- [official](https://kotlinlang.org/docs/packages.html) — The given imports do not by themselves resolve the lowercase function call `any<String>()`.
- [official](https://kotlinlang.org/api/latest/jvm/stdlib/kotlin/-any/) — `Any` is not evidence that `any<String>()` resolves to a particular function or String value.
