<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `getOrCreateKey`

**Project:** `com.craxiom.networksurvey_114.apk`  
**Class:** `com.craxiom.networksurvey.util.CryptoManager`  
**Specification:** `KeyStoreSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `non_security`
- **Scope:** `incomplete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the observed call sequence is not one KeyStoreSpec accepts

## Confirmed cause

The reported order requirement is violated: after the same resolved KeyStore is obtained and loaded, getOrCreateKey invokes getEntry(KEY_ALIAS, null) and reads SecretKeyEntry.secretKey, but no subsequent KeyStore.getKey invocation occurs. This is the documented Android getEntry-based non-security sequence shape, not evidence of a security-property loss.

## Confirmed facts

- KeyStoreSpec governs java.security.KeyStore and defines the accepted order Get, Load, then repetitions of either optional GetEntry followed by GetKey or SetEntry followed by Store.
- CryptoManager defines keyStore as a lazy java.security.KeyStore initialized with getInstance("AndroidKeyStore") followed by load(null).
- CryptoManager.getOrCreateKey invokes keyStore.getEntry(KEY_ALIAS, null), safely casts the result to KeyStore.SecretKeyEntry, and returns its secretKey when available; it does not invoke KeyStore.getKey in that method.
- The reviewed getOrCreateKey trace is noncompliant with the KeyStoreSpec read-branch order because its observed GetEntry event has no following GetKey event.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether getInstance("AndroidKeyStore") selects an available provider on every deployed runtime.
- Whether load(null) completes normally before the entry access at runtime.
- Whether KEY_ALIAS exists and, if it exists, whether its entry is recoverable and has the SecretKeyEntry subtype.
- Whether each implicit getOrCreateKey call in the two same-name manager classes binds to its enclosing class's declaration under the supplied resolver.

## Predicate assessment

### `The tracked java.security.KeyStore use performs Get and Load before the observed getEntry call on the keyStore property.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The lazy keyStore property constructs a java.security.KeyStore, invokes load(null) in the apply block, and getOrCreateKey later invokes keyStore.getEntry(...). The specification requires Get and Load before a read-branch GetEntry.

### `Each GetEntry event in the read branch is immediately followed by a GetKey event on the tracked KeyStore object.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, SEQ-001. The specification's read branch is (GetEntry?, GetKey). getOrCreateKey invokes keyStore.getEntry(KEY_ALIAS, null), accesses SecretKeyEntry.secretKey from that result, and contains no KeyStore.getKey invocation. The reviewed-method sequence therefore does not satisfy the required GetEntry-to-GetKey continuation.

### `The type argument passed to the governed KeyStore.getInstance call is one of JCEKS, JKS, DKS, PKCS11, or PKCS12.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source passes the local constant ANDROID_KEYSTORE, defined as "AndroidKeyStore", to java.security.KeyStore.getInstance. "AndroidKeyStore" is not among the specification's five allowed type strings.

### `The deployed runtime has a provider that supports the requested AndroidKeyStore type and completes the load operation normally.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-006. The source invokes getInstance("AndroidKeyStore") and load(null), but source evidence does not establish deployed-provider availability or normal runtime completion.

### `The requested entry exists, is recoverable, and is a SecretKeyEntry at runtime.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source performs a safe cast from getEntry's result to KeyStore.SecretKeyEntry, but neither the source nor the specification establishes alias existence, successful entry recovery, or the runtime entry subtype.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The type argument passed to the governed KeyStore.getInstance call is one of JCEKS, JKS, DKS, PKCS11, or PKCS12.**
  The source passes the local constant ANDROID_KEYSTORE, defined as "AndroidKeyStore", to java.security.KeyStore.getInstance. "AndroidKeyStore" is not among the specification's five allowed type strings.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Preserve the AndroidKeyStore provider selection and its load(null) initialization, but use the KeyStore read operation that satisfies the modeled read branch and preserves the method's SecretKey-or-generation fallback contract. Do not replace or pin "AndroidKeyStore" to a desktop keystore type solely to satisfy the rule's obsolete five-type whitelist.

- KeyStoreSpec governs java.security.KeyStore and defines the accepted order Get, Load, then repetitions of either optional GetEntry followed by GetKey or SetEntry followed by Store.
- CryptoManager defines keyStore as a lazy java.security.KeyStore initialized with getInstance("AndroidKeyStore") followed by load(null).
- CryptoManager.getOrCreateKey invokes keyStore.getEntry(KEY_ALIAS, null), safely casts the result to KeyStore.SecretKeyEntry, and returns its secretKey when available; it does not invoke KeyStore.getKey in that method.
- The reviewed getOrCreateKey trace is noncompliant with the KeyStoreSpec read-branch order because its observed GetEntry event has no following GetKey event.
- The source and supplied runtime measurement do not establish successful provider selection, successful loading, alias existence, entry recoverability, or runtime entry subtype.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005

**Strategy:** Preserve the AndroidKeyStore provider selection and its load(null) initialization, but use the KeyStore read operation that satisfies the modeled read branch and preserves the method's SecretKey-or-generation fallback contract. Do not replace or pin "AndroidKeyStore" to a desktop keystore type solely to satisfy the rule's obsolete five-type whitelist.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/KeyStore.html) — Defines `KeyStore` as a storage facility for cryptographic keys and certificates; documents load/access requirements, method behavior and exceptions, and provider-dependent persistence.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html#keystore-types) — Describes JKS, JCEKS, DKS, PKCS11, and PKCS12 keystore type meanings.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/man/keytool.html) — States that differing keystore types are not compatible, identifies PKCS12 as the JDK 9+ default, and documents `keytool -importkeystore`.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/KeyStore.crysl) — Declares `SPEC java.security.KeyStore`, the event patterns, `ORDER` expression, type allowlist, and password constraints quoted in the findings.
- [official](https://developer.android.com/privacy-and-security/keystore?authuser=0000) — The Android Keystore `KeyStore` type is `"AndroidKeyStore"`.
- [official](https://developer.android.com/reference/java/security/KeyStore) — `KeyStore.getInstance(String type)` selects a keystore implementation for the supplied type and can throw `KeyStoreException` if no provider supports it.
- [official](https://developer.android.com/reference/android/security/keystore/KeyProperties) — The supplied imported `KeyProperties` type does not declare an `ANDROID_KEYSTORE` constant.
