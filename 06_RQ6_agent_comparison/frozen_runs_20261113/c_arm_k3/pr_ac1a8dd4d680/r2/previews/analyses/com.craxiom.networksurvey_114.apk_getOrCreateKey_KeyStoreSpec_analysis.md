<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `getOrCreateKey`

**Project:** `com.craxiom.networksurvey_114.apk`  
**Class:** `com.craxiom.networksurvey.util.CryptoManager`  
**Specification:** `KeyStoreSpec`  
**Decision:** `FIX_SUPPORTED`  
**Review status:** `FIX_SUPPORTED`

## Interpretation

The evidence supports generating a code correction.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `non_security`
- **Scope:** `complete`
- **Generation:** `supported`
- **Publication:** `eligible_after_validation`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the observed call sequence is not one KeyStoreSpec accepts

## Confirmed cause

The loaded KeyStore receives getEntry without a subsequent getKey on the same object, leaving the rule's read-branch sequence. The Android SecretKeyEntry read is a documented non-security mismatch, not an established vulnerability. The emulator report corroborates the sequence departure. [C1, C2, C3, SRC-001, SPEC-001, RUN-001]

## Confirmed facts

- The applicable CrySL protocol admits Get, Load, and then repetitions of optional GetEntry followed by GetKey or SetEntry followed by Store.
- The runtime measurement records the sequence leaving the admitted order at CryptoManager.kt:39 in three clean-emulator runs.
- The specification describes Android SecretKeyEntry retrieval without a subsequent getKey as a non-security order-rule mismatch; Android documentation also shows entry retrieval without that subsequent call.

## Unsupported hypotheses

None reported.

## Missing evidence

- The supplied source does not establish whether the requested entry exists or is a SecretKeyEntry on a particular invocation.
- The supplied evidence does not establish the deployed provider's runtime behavior, key security level, or the outcome of every load or key-generation attempt.

## Predicate assessment

### `The tracked KeyStore is obtained and loaded before getEntry is invoked.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The lazy initializer obtains a java.security.KeyStore and calls load(null) within apply on that object before assigning it to keyStore. Access to the lazy property precedes getEntry.

### `Each modeled getEntry is followed by getKey on the same KeyStore as required by the CrySL read branch.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001, WEB-005. The complete CryptoManager source reads the SecretKeyEntry and returns its secretKey, or calls createKey; it contains no getKey call. The runtime measurement also records an order departure at this call in three runs. The specification identifies this Android entry-read idiom as a non-security mismatch with its order rule.

### `The KeyStore factory type is one of JCEKS, JKS, DKS, PKCS11, or PKCS12.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The factory receives the constant AndroidKeyStore, outside the specification's whitelist. This is a separate constraint mismatch, not evidence that the Android provider is inherently insecure.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The KeyStore factory type is one of JCEKS, JKS, DKS, PKCS11, or PKCS12.**
  The factory receives the constant AndroidKeyStore, outside the specification's whitelist. This is a separate constraint mismatch, not evidence that the Android provider is inherently insecure.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Retain AndroidKeyStore, the existing alias, key-generation fallback, and ciphertext format. Read the existing secret key with getKey rather than getEntry.

- The applicable CrySL protocol admits Get, Load, and then repetitions of optional GetEntry followed by GetKey or SetEntry followed by Store.
- The runtime measurement records the sequence leaving the admitted order at CryptoManager.kt:39 in three clean-emulator runs.
- The specification describes Android SecretKeyEntry retrieval without a subsequent getKey as a non-security order-rule mismatch; Android documentation also shows entry retrieval without that subsequent call.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C1, C2, C3

**Strategy:** Retain AndroidKeyStore, the existing alias, key-generation fallback, and ciphertext format. Read the existing secret key with getKey rather than getEntry.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/KeyStore.html) — KeyStore must be loaded before access unless already loaded during instantiation; file-based factories return an already-loaded store.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/KeyStore.PasswordProtection.html) — PasswordProtection.destroy() clears its stored password; callers are responsible for clearing clones.
- [official](https://docs.oracle.com/en/java/javase/26/security/java-cryptography-architecture-jca-reference-guide.html) — Oracle recommends PKCS12 and describes migrating JKS and JCEKS stores.
- [official](https://docs.oracle.com/en/java/javase/24/docs/specs/man/keytool.html) — keytool -importkeystore supports importing entries between keystores.
- [official](https://developer.android.com/privacy-and-security/keystore) — Android documents loading AndroidKeyStore and retrieving an entry without a subsequent getKey call.
- [official](https://developer.android.com/reference/java/security/KeyStore) — The file-based getInstance overloads are documented from Android API level 33.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/KeyStore.crysl) — The source declares SPEC java.security.KeyStore and the quoted Get, Load, read-or-write ORDER clause.
- [official](https://kotlinlang.org/spec/kotlin-spec.html) — An unqualified name can refer to a declaration in scope, so the supplied type imports alone do not resolve ANDROID_KEYSTORE.
- [official](https://developer.android.com/codelabs/biometric-login) — The codelab declares an ANDROID_KEYSTORE property with the value "AndroidKeyStore".
