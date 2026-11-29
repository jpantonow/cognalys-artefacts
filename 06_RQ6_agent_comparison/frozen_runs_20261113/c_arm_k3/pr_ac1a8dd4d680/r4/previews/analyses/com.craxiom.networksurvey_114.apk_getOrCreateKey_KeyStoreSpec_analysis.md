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
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the observed call sequence is not one KeyStoreSpec accepts

## Confirmed cause

After loading the retained KeyStore, getOrCreateKey calls getEntry without the getKey required to complete the rule's read branch. The documented Android entry-reading idiom is a non-security violation of that order. The detector reported this sequence in three runs. [C1, C2, C3, C4]

## Confirmed facts

- The supplied KeyStoreSpec requires Get, Load, then repetitions of either optional GetEntry followed by GetKey, or SetEntry followed by Store.
- The reported source uses java.security.KeyStore and retrieves an entry before extracting a SecretKeyEntry's secretKey.
- The specification identifies Android reads through getEntry and SecretKeyEntry.secretKey without a subsequent getKey as a non-security order-violation shape.
- The runtime measurement records a sequence report at the getEntry location in three clean, read-only emulator runs; it does not establish the complete source-level trace or security impact.
- A separate NsAnalyticsCryptoManager has a similar key-retrieval implementation and a different key alias.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which KeyStore provider and entry state were present in the recorded runs, and did load and getEntry complete normally?
- Which detector version and configuration produced the recorded sequence reports?

## Predicate assessment

### `The KeyStore is loaded after its factory call and before getEntry is invoked on it.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The lazy initializer calls load(null) inside apply on the newly created KeyStore; getEntry accesses the resulting property. This establishes source order, not successful runtime completion.

### `Each modeled getEntry read is followed by getKey on the same KeyStore to complete the CrySL read branch.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The class reads the SecretKeyEntry and returns its secretKey or generates a key; it contains no getKey call. This violates the supplied CrySL order, but the specification identifies this Android entry-reading idiom as a non-security violation shape.

### `The KeyStore type argument is one of JCEKS, JKS, DKS, PKCS11, or PKCS12.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The factory receives the class constant AndroidKeyStore, which is outside the rule's stated whitelist. This separate rule constraint does not establish that the Android provider type is insecure.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The KeyStore type argument is one of JCEKS, JKS, DKS, PKCS11, or PKCS12.**
  The factory receives the class constant AndroidKeyStore, which is outside the rule's stated whitelist. This separate rule constraint does not establish that the Android provider type is insecure.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Retain AndroidKeyStore, the existing alias, key-generation behavior, and ciphertext format. Read the existing secret key through getKey rather than getEntry.

- The supplied KeyStoreSpec requires Get, Load, then repetitions of either optional GetEntry followed by GetKey, or SetEntry followed by Store.
- The reported source uses java.security.KeyStore and retrieves an entry before extracting a SecretKeyEntry's secretKey.
- The specification identifies Android reads through getEntry and SecretKeyEntry.secretKey without a subsequent getKey as a non-security order-violation shape.
- The runtime measurement records a sequence report at the getEntry location in three clean, read-only emulator runs; it does not establish the complete source-level trace or security impact.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C1, C2, C3, C4

**Strategy:** Retain AndroidKeyStore, the existing alias, key-generation behavior, and ciphertext format. Read the existing secret key through getKey rather than getEntry.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/KeyStore.html) — KeyStore must be loaded before access unless already loaded during instantiation; file-based factories return an already-loaded store.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/KeyStore.PasswordProtection.html) — PasswordProtection.destroy() clears its stored password; callers are responsible for clearing clones.
- [official](https://docs.oracle.com/en/java/javase/26/security/java-cryptography-architecture-jca-reference-guide.html) — Oracle recommends PKCS12 and describes migrating JKS and JCEKS stores.
- [official](https://docs.oracle.com/en/java/javase/24/docs/specs/man/keytool.html) — keytool -importkeystore supports importing entries between keystores.
- [official](https://developer.android.com/privacy-and-security/keystore) — Android documents loading AndroidKeyStore and retrieving an entry without a subsequent getKey call.
- [official](https://developer.android.com/reference/java/security/KeyStore) — The file-based getInstance overloads are documented from Android API level 33.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/KeyStore.crysl) — The source declares SPEC java.security.KeyStore and the quoted Get, Load, read-or-write ORDER clause.
- [official](https://kotlinlang.org/docs/packages.html) — Kotlin imports can name properties and other declarations separately.
- [primary](https://android.googlesource.com/platform/frameworks/support/+/f2e05c341382db64d127118a13451dcaa554b702/security/crypto/src/main/java/androidx/security/crypto/MasterKeys.java) — MasterKeys declares a private ANDROID_KEYSTORE constant with the value "AndroidKeyStore".
