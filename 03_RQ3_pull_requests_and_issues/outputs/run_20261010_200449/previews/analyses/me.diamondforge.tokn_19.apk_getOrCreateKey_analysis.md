<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `getOrCreateKey`

**Project:** `me.diamondforge.tokn_19.apk`  
**Class:** `me.diamondforge.tokn.security.KeystoreManager`  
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

The report matches the KeyStoreSpec documented false-positive shape: Android application code reads a secret key through KeyStore.getEntry(alias, null) and KeyStore.SecretKeyEntry.getSecretKey() rather than the rule's required GetEntry-to-GetKey read branch. The source literally leaves the raw automaton after GetEntry, but this is a rule-model limitation rather than a source defect requiring repair.

## Confirmed facts

- KeystoreManager declares a lazy java.security.KeyStore property that requests the locally defined "AndroidKeyStore" type and invokes load(null) before exposing the property value.
- getOrCreateKey conditionally generates an AES key through KeyGenerator and then reads KEY_ALIAS with keystore.getEntry(KEY_ALIAS, null), casting the result to KeyStore.SecretKeyEntry and returning secretKey.
- KeyStoreSpec governs java.security.KeyStore and requires the modeled protocol Get, Load, followed by repetitions of either optional GetEntry then GetKey or SetEntry then Store.
- The target method's getEntry-based secret-key read is a source-level instance of the specification's documented shape where getEntry and SecretKeyEntry.getSecretKey are used instead of the modeled getKey read event.
- The violated type whitelist and order protocol are static specification defects; they do not establish that AndroidKeyStore is insecure, that the provider is unavailable, or that any runtime operation failed.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the deployed Android runtime provides and successfully initializes the requested "AndroidKeyStore" provider for this application.
- Whether the requested alias exists and the getEntry result is a non-null KeyStore.SecretKeyEntry at runtime.
- Whether the detector tracks the lazy property's factory/load lifecycle and any later cross-method getKey call as one object trace.
- How the detector handles unmodeled KeyStore methods such as containsAlias and deleteEntry in the configuration that produced the report.

## Predicate assessment

### `The KeyStore factory type argument must be one of JCEKS, JKS, DKS, PKCS11, or PKCS12.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The factory argument flows from the local ANDROID_KEYSTORE constant, whose value is "AndroidKeyStore". That value is not one of the five values accepted by the specification's type constraint. This establishes a static-rule constraint defect only; it does not establish that the AndroidKeyStore provider is insecure or unsupported at runtime.

### `A modeled java.security.KeyStore trace must follow Get, Load, then zero or more read branches of optional GetEntry followed by GetKey or write branches of SetEntry followed by Store.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The lazy keystore property constructs java.security.KeyStore, invokes load(null) on the constructed object, and exposes that object as keystore. getOrCreateKey invokes keystore.getEntry(KEY_ALIAS, null), obtains SecretKeyEntry.secretKey, and returns; it does not invoke getKey before returning. Thus the target method's modeled entry-read sequence ends with GetEntry rather than the required GetEntry followed by GetKey branch.

### `A modeled Load invocation must occur after Get on the same KeyStore object before that object's modeled entry-access events.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The lazy property creates the KeyStore with KeyStore.getInstance(ANDROID_KEYSTORE), invokes load(null) inside apply on that newly created object, and stores that result as keystore. The target entry access is invoked on that keystore property, establishing the source-level Get-to-Load-to-entry-access object flow. This does not establish that load completed successfully at runtime.

### `The receiver of the modeled entry-read event must resolve to java.security.KeyStore.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The target imports java.security.KeyStore, declares the lazy keystore property as KeyStore, and invokes getEntry on that property. The supplied binding information also resolves keystore.getEntry to java.security.KeyStore.

### `The selected KeyStore provider must support the requested type and must initialize successfully for the application's deployed runtime.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-001, WEB-005. The source establishes only a request for the locally defined "AndroidKeyStore" type and a call to load(null). It does not establish deployed provider availability, normal load completion, entry existence, or successful SecretKeyEntry recovery.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The KeyStore factory type argument must be one of JCEKS, JKS, DKS, PKCS11, or PKCS12.**
  The factory argument flows from the local ANDROID_KEYSTORE constant, whose value is "AndroidKeyStore". That value is not one of the five values accepted by the specification's type constraint. This establishes a static-rule constraint defect only; it does not establish that the AndroidKeyStore provider is insecure or unsupported at runtime.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not alter the AndroidKeyStore read path to satisfy the current KeyStore CrySL automaton. Classify the report as the rule's documented Android getEntry(...)/SecretKeyEntry.getSecretKey() false-positive shape; any future rule maintenance should model that Android read idiom rather than require a getKey call.

- KeystoreManager declares a lazy java.security.KeyStore property that requests the locally defined "AndroidKeyStore" type and invokes load(null) before exposing the property value.
- getOrCreateKey conditionally generates an AES key through KeyGenerator and then reads KEY_ALIAS with keystore.getEntry(KEY_ALIAS, null), casting the result to KeyStore.SecretKeyEntry and returning secretKey.
- KeyStoreSpec governs java.security.KeyStore and requires the modeled protocol Get, Load, followed by repetitions of either optional GetEntry then GetKey or SetEntry then Store.
- The target method's getEntry-based secret-key read is a source-level instance of the specification's documented shape where getEntry and SecretKeyEntry.getSecretKey are used instead of the modeled getKey read event.
- The violated type whitelist and order protocol are static specification defects; they do not establish that AndroidKeyStore is insecure, that the provider is unavailable, or that any runtime operation failed.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C-001, C-002, C-003, C-004, C-005

**Strategy:** Do not alter the AndroidKeyStore read path to satisfy the current KeyStore CrySL automaton. Classify the report as the rule's documented Android getEntry(...)/SecretKeyEntry.getSecretKey() false-positive shape; any future rule maintenance should model that Android read idiom rather than require a getKey call.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/KeyStore.html) — KeyStore governs alias-addressed key and certificate entries; ordinary factory results require loading before access, while documented file-based factories return an already-loaded keystore.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/KeyStore.crysl) — The rule targets `java.security.KeyStore`, declares the listed event patterns, and evaluates `Get, Load, ((GetEntry?, GetKey) | (SetEntry, Store))*` with the stated constraints.
- [official](https://docs.oracle.com/en/java/javase/12/security/java-cryptography-architecture-jca-reference-guide.html) — Since JDK 9, PKCS12 is the default and recommended keystore type/format; JKS was the previous default and is proprietary.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/man/keytool.html) — `keytool -importkeystore` imports keystore entries and supports source/destination keystore type conversion.
- [official](https://developer.android.com/reference/java/security/KeyStore.html) — Android documents `"AndroidKeyStore"` as a KeyStore type used with `KeyStore.getInstance`, and identifies Android provider support.
- [official](https://developer.android.com/privacy-and-security/keystore) — Android Keystore is an Android platform provider/service with provider- and entry-specific characteristics.
- [official](https://developer.android.com/reference/kotlin/android/security/keystore/KeyProperties.html) — The official `KeyProperties` reference does not list `ANDROID_KEYSTORE` among its documented members.
- [primary](https://kotlinlang.org/docs/packages.html) — A member may be made available unqualified by a qualified member import; importing a class name does not itself identify an arbitrary unqualified member declaration.
