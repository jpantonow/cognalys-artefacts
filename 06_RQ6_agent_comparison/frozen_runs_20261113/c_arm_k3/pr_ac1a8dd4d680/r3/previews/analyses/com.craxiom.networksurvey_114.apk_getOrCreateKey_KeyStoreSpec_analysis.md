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

The loaded AndroidKeyStore is read with getEntry without the subsequent getKey required by the rule's read branch. This is the documented non-security Android entry-reading shape (C1, C2, C3). The AndroidKeyStore type also fails the separate rule whitelist, but is not the cause of the reported sequence violation.

## Confirmed facts

- The reported method reads an Android keystore entry as a SecretKeyEntry and otherwise creates an AES key.
- The runtime measurement records the sequence report at the getEntry site in three clean-emulator runs; it does not establish the security impact.
- The specified order is narrower than Android's documented entry-reading usage; this source matches the specification's non-security violation shape.
- CredentialSecureStorage uses the target CryptoManager to protect MQTT credentials and an OpenCelliD API key in private preferences.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether load and entry retrieval completed normally, and what entry was returned in any particular execution.
- Which detector release and configuration produced the runtime reports, and how it modeled Kotlin delegation.

## Predicate assessment

### `The keystore is obtained and loaded before its entry is read.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The lazy property obtains a java.security.KeyStore and calls load(null) inside apply before returning that same object for getEntry.

### `Each modeled getEntry is followed by getKey on the same keystore as required by the read branch.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, WEB-005. The source reads a SecretKeyEntry and its secretKey, or creates a key, without calling getKey. This violates the specified sequence, but the specification identifies this Android entry-reading idiom as a non-security violation shape.

### `The keystore type is one of the five types allowed by the CrySL rule.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The factory receives the local constant AndroidKeyStore, which is not in the rule's whitelist. The specification cautions that exclusion from the whitelist does not itself make this provider type insecure.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The keystore type is one of the five types allowed by the CrySL rule.**
  The factory receives the local constant AndroidKeyStore, which is not in the rule's whitelist. The specification cautions that exclusion from the whitelist does not itself make this provider type insecure.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Retain AndroidKeyStore, the existing alias and key, and the create-key fallback. Replace the entry read with a getKey read that preserves the non-secret-key fallback. Do not migrate the provider merely to satisfy the separate type whitelist.

- The reported method reads an Android keystore entry as a SecretKeyEntry and otherwise creates an AES key.
- The runtime measurement records the sequence report at the getEntry site in three clean-emulator runs; it does not establish the security impact.
- The specified order is narrower than Android's documented entry-reading usage; this source matches the specification's non-security violation shape.
- CredentialSecureStorage uses the target CryptoManager to protect MQTT credentials and an OpenCelliD API key in private preferences.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C1, C2, C3, C4

**Strategy:** Retain AndroidKeyStore, the existing alias and key, and the create-key fallback. Replace the entry read with a getKey read that preserves the non-secret-key fallback. Do not migrate the provider merely to satisfy the separate type whitelist.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/KeyStore.html) — KeyStore must be loaded before access unless already loaded during instantiation; file-based factories return an already-loaded store.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/KeyStore.PasswordProtection.html) — PasswordProtection.destroy() clears its stored password; callers are responsible for clearing clones.
- [official](https://docs.oracle.com/en/java/javase/26/security/java-cryptography-architecture-jca-reference-guide.html) — Oracle recommends PKCS12 and describes migrating JKS and JCEKS stores.
- [official](https://docs.oracle.com/en/java/javase/24/docs/specs/man/keytool.html) — keytool -importkeystore supports importing entries between keystores.
- [official](https://developer.android.com/privacy-and-security/keystore) — Android documents loading AndroidKeyStore and retrieving an entry without a subsequent getKey call.
- [official](https://developer.android.com/reference/java/security/KeyStore) — The file-based getInstance overloads are documented from Android API level 33.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/KeyStore.crysl) — The source declares SPEC java.security.KeyStore and the quoted Get, Load, read-or-write ORDER clause.
- [official](https://kotlinlang.org/docs/packages.html) — The import list alone does not establish the declaration of the unqualified identifier.
- [primary](https://android.googlesource.com/platform/frameworks/support/+/f2e05c341382db64d127118a13451dcaa554b702/security/crypto/src/main/java/androidx/security/crypto/MasterKeys.java) — AndroidX MasterKeys declares a private ANDROID_KEYSTORE constant with the value "AndroidKeyStore".
