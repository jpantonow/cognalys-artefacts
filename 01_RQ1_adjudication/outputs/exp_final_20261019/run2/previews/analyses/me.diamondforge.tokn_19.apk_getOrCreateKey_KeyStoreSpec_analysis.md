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

The tracked java.security.KeyStore is created with getInstance("AndroidKeyStore"), loaded, and then read with getEntry(KEY_ALIAS, null), but the complete getOrCreateKey body does not invoke getKey on that KeyStore after getEntry. This violates the reported KeyStoreSpec read-branch order, which permits GetEntry only immediately before GetKey [CLM-002, CLM-003, CLM-004; SRC-001, SPEC-001].

## Confirmed facts

- The governed KeyStore receiver in KeystoreManager is java.security.KeyStore.
- The source constructs the governed KeyStore with the type value "AndroidKeyStore" and invokes load(null) on that constructed object.
- getOrCreateKey retrieves the alias through getEntry and returns SecretKeyEntry.secretKey rather than invoking KeyStore.getKey in that method.
- The source trace is noncompliant with the KeyStoreSpec GetEntry read-branch order because its modeled GetEntry is not followed by a modeled GetKey call.
- The source trace violates KeyStoreSpec's strict factory-type allowlist because "AndroidKeyStore" is not an allowed value.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the deployed Android runtime has a provider supporting the requested AndroidKeyStore type and these operations.
- Whether load(null) completed normally before any particular runtime getEntry call.
- Whether KEY_ALIAS exists at runtime, the returned entry is non-null and recoverable, and it is a SecretKeyEntry.
- Whether the reported detector used the same KeyStoreSpec revision represented by SPEC-001 and how it handled Kotlin lazy delegation or unmodeled calls such as containsAlias.

## Predicate assessment

### `The java.security.KeyStore object used by getOrCreateKey must be created by a modeled Get event and initialized by a modeled Load event before its modeled entry-read operations.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The keystore delegated property is initialized with KeyStore.getInstance(ANDROID_KEYSTORE).apply { load(null) }, and getOrCreateKey subsequently invokes keystore.getEntry(...). The imported KeyStore is java.security.KeyStore, and the specification requires Get followed by Load before the modeled read branches.

### `A modeled GetEntry operation must occur only in the KeyStoreSpec read branch that immediately continues with a modeled GetKey operation on the tracked KeyStore object.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. getOrCreateKey invokes keystore.getEntry(KEY_ALIAS, null) and obtains the secret key from the returned SecretKeyEntry. The complete supplied method body contains no keystore.getKey invocation after that GetEntry. KeyStoreSpec admits GetEntry only as the optional event immediately before GetKey in its read branch.

### `The KeyStore type argument supplied to the modeled getInstance(String) call must be one of JCEKS, JKS, DKS, PKCS11, or PKCS12.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source defines ANDROID_KEYSTORE as the literal "AndroidKeyStore" and passes it to KeyStore.getInstance. That value is not one of the five type strings required by KeyStoreSpec.

### `The selected KeyStore provider must support the requested AndroidKeyStore type and the load/getEntry operations must complete normally at runtime.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-001. The source invokes getInstance("AndroidKeyStore"), load(null), and getEntry, but source does not establish provider availability, successful initialization, alias existence, or normal returns. The specification identifies these as runtime facts requiring confirmation.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The KeyStore type argument supplied to the modeled getInstance(String) call must be one of JCEKS, JKS, DKS, PKCS11, or PKCS12.**
  The source defines ANDROID_KEYSTORE as the literal "AndroidKeyStore" and passes it to KeyStore.getInstance. That value is not one of the five type strings required by KeyStoreSpec.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `False`

**Safe strategy:** Preserve the AndroidKeyStore provider selection and the existing Get/Load initialization. Repair only the reported read-branch order by using the KeyStore retrieval form accepted by the specification while preserving the SecretKey supplied to the existing Cipher consumers. Do not replace "AndroidKeyStore" with a whitelist type merely to satisfy the rule's separate type constraint; AndroidKeyStore is the documented Android keystore type and the whitelist does not model that platform usage [WEB-005].

- The governed KeyStore receiver in KeystoreManager is java.security.KeyStore.
- The source constructs the governed KeyStore with the type value "AndroidKeyStore" and invokes load(null) on that constructed object.
- getOrCreateKey retrieves the alias through getEntry and returns SecretKeyEntry.secretKey rather than invoking KeyStore.getKey in that method.
- The source trace is noncompliant with the KeyStoreSpec GetEntry read-branch order because its modeled GetEntry is not followed by a modeled GetKey call.
- The source trace violates KeyStoreSpec's strict factory-type allowlist because "AndroidKeyStore" is not an allowed value.

## Forward compatibility

**Status:** `preserved`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005

**Strategy:** Preserve the AndroidKeyStore provider selection and the existing Get/Load initialization. Repair only the reported read-branch order by using the KeyStore retrieval form accepted by the specification while preserving the SecretKey supplied to the existing Cipher consumers. Do not replace "AndroidKeyStore" with a whitelist type merely to satisfy the rule's separate type constraint; AndroidKeyStore is the documented Android keystore type and the whitelist does not model that platform usage [WEB-005].

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/KeyStore.html) — Defines `KeyStore` as a storage facility for cryptographic keys and certificates; documents load/access requirements, method behavior and exceptions, and provider-dependent persistence.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html#keystore-types) — Describes JKS, JCEKS, DKS, PKCS11, and PKCS12 keystore type meanings.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/man/keytool.html) — States that differing keystore types are not compatible, identifies PKCS12 as the JDK 9+ default, and documents `keytool -importkeystore`.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/KeyStore.crysl) — Declares `SPEC java.security.KeyStore`, the event patterns, `ORDER` expression, type allowlist, and password constraints quoted in the findings.
- [official](https://developer.android.com/privacy-and-security/keystore) — The Android Keystore `KeyStore` type is `"AndroidKeyStore"`, and the documentation shows `KeyStore.getInstance("AndroidKeyStore")`.
- [primary](https://android.googlesource.com/platform/frameworks/base/+/master/keystore/java/android/security/keystore/KeyProperties.java) — `android.security.keystore.KeyProperties` does not declare an `ANDROID_KEYSTORE` member.
