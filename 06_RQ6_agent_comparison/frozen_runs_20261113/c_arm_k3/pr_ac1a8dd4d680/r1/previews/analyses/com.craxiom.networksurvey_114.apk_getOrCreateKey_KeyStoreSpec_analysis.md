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

The loaded java.security.KeyStore is read with getEntry, but the tracked object is never subsequently read with getKey. The reported rule requires GetKey to complete that read branch (C1, C2, C3, C5; SRC-001, SPEC-001, RUN-001).

## Confirmed facts

- The source uses java.security.KeyStore, and the getEntry receiver is the class's KeyStore property.
- The rule specifies Get, Load, followed by repetitions of either GetEntry optionally followed by the required GetKey, or SetEntry followed by Store.
- The runtime measurement records the sequence report at the getEntry location in three application runs; it does not establish the call's return value or security impact.
- Android documentation describes loading AndroidKeyStore and retrieving an entry without a subsequent getKey call.
- The reported read matches the specification's documented non-security Android entry-read shape.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the provider supports the requested type and the keystore operations complete successfully on a particular device.
- Whether the requested alias exists and resolves to a recoverable SecretKeyEntry in a particular execution.
- Which detector release and configuration produced the report, and how it models Kotlin delegation and exception paths.

## Predicate assessment

### `The KeyStore is obtained and loaded before its entry is read.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The lazy initializer creates the java.security.KeyStore and calls load(null) within apply before returning the same object used by getEntry. This establishes source order, not that initialization succeeded on every attempted use.

### `Each modeled getEntry read is followed by getKey on the same KeyStore to complete the CrySL read branch.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, WEB-005. The method reads a SecretKeyEntry and returns its secretKey, or creates a key; the complete target class has no getKey call. This does not complete the specified read branch. The specification identifies this Android entry-read idiom as a non-security violation shape; the evidence does not establish a functional or security impact from the order.

### `The KeyStore factory type is one of the five values in the CrySL whitelist.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The factory receives the locally declared value AndroidKeyStore, which is not among JCEKS, JKS, DKS, PKCS11, and PKCS12. This separate rule constraint is not the reported order finding and does not establish that AndroidKeyStore is insecure.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The KeyStore factory type is one of the five values in the CrySL whitelist.**
  The factory receives the locally declared value AndroidKeyStore, which is not among JCEKS, JKS, DKS, PKCS11, and PKCS12. This separate rule constraint is not the reported order finding and does not establish that AndroidKeyStore is insecure.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Retain AndroidKeyStore, the existing alias, and the encrypted credential format. Read the existing secret key with getKey and preserve the existing key-creation behavior when no suitable key exists.

- The source uses java.security.KeyStore, and the getEntry receiver is the class's KeyStore property.
- The rule specifies Get, Load, followed by repetitions of either GetEntry optionally followed by the required GetKey, or SetEntry followed by Store.
- The runtime measurement records the sequence report at the getEntry location in three application runs; it does not establish the call's return value or security impact.
- Android documentation describes loading AndroidKeyStore and retrieving an entry without a subsequent getKey call.
- The reported read matches the specification's documented non-security Android entry-read shape.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C1, C2, C3, C4, C5

**Strategy:** Retain AndroidKeyStore, the existing alias, and the encrypted credential format. Read the existing secret key with getKey and preserve the existing key-creation behavior when no suitable key exists.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/KeyStore.html) — KeyStore must be loaded before access unless already loaded during instantiation; file-based factories return an already-loaded store.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/KeyStore.PasswordProtection.html) — PasswordProtection.destroy() clears its stored password; callers are responsible for clearing clones.
- [official](https://docs.oracle.com/en/java/javase/26/security/java-cryptography-architecture-jca-reference-guide.html) — Oracle recommends PKCS12 and describes migrating JKS and JCEKS stores.
- [official](https://docs.oracle.com/en/java/javase/24/docs/specs/man/keytool.html) — keytool -importkeystore supports importing entries between keystores.
- [official](https://developer.android.com/privacy-and-security/keystore) — Android documents loading AndroidKeyStore and retrieving an entry without a subsequent getKey call.
- [official](https://developer.android.com/reference/java/security/KeyStore) — The file-based getInstance overloads are documented from Android API level 33.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/KeyStore.crysl) — The source declares SPEC java.security.KeyStore and the quoted Get, Load, read-or-write ORDER clause.
- [official](https://kotlinlang.org/docs/packages.html) — The supplied imports alone do not establish which declaration an unqualified expression refers to.
- [official](https://developer.android.com/reference/android/security/keystore/KeyProperties) — The KeyProperties reference does not list an ANDROID_KEYSTORE constant.
