<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `load`

**Project:** `xyz.zedler.patrick.grocy.debug_64.apk`  
**Class:** `xyz.zedler.patrick.grocy.ssl.ikm.X509KeyStoreFile`  
**Specification:** `KeyStoreSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the observed call sequence is not one KeyStoreSpec accepts

## Confirmed cause

The tracked java.security.KeyStore instance is created once and receives load(null, null) followed by load(inputStream, password.toCharArray()) in the same load invocation; KeyStoreSpec permits only the first Load after Get before modeled read/write repetitions.

## Confirmed facts

- X509KeyStoreFile.load creates a java.security.KeyStore using the BKS type string and invokes two load operations on the resulting keyStore field.
- KeyStoreSpec requires the order Get, Load, followed by zero or more modeled read branches or modeled write branches.
- The two consecutive Load events after one Get violate the KeyStoreSpec order expression for the tracked keyStore object.
- BKS is not among the five KeyStore type strings permitted by the supplied KeyStoreSpec constraint.
- The reviewed source contains constructor paths that provide compiled-in password literals to X509KeyStoreFile instances whose load method converts the stored password to char[] for KeyStore.load.
- The supplied runtime exploration reached X509KeyStoreFile.load but did not record execution of the governed KeyStore factory or BKS operations.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether BKS is supported by the provider on the deployed Android runtime.
- Whether either reviewed KeyStore.load invocation completes normally, validates integrity, or unlocks the keystore at runtime.
- Whether save reaches keyStore.store after every setEntry execution, given its conditional early return.
- Whether save executes from load(createNew) before any setEntry for a relevant runtime file state.
- Whether every use of field-dependent methods such as getPrivateKey follows a successful load on the same X509KeyStoreFile instance.
- Which exact detector implementation and rule revision produced the report; this does not affect the source-established KeyStoreSpec order and constraint violations.

## Predicate assessment

### `Each tracked java.security.KeyStore trace follows the KeyStoreSpec order: Get, Load, followed only by permitted read or write repetitions.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, SEQ-002. The reviewed method assigns the same keyStore field from KeyStore.getInstance("BKS"), then invokes keyStore.load(null, null) and keyStore.load(is, password.toCharArray()) sequentially. KeyStoreSpec permits Get followed by Load, then repetitions of either optional GetEntry followed by GetKey or SetEntry followed by Store; another Load is not an allowed repetition.

### `The KeyStore type argument is one of the KeyStoreSpec-permitted type strings.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source calls KeyStore.getInstance("BKS"), while the specification permits only JCEKS, JKS, DKS, PKCS11, and PKCS12.

### `The password argument supplied to the modeled file-input KeyStore.load call is not String-typed.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The modeled load call supplies password.toCharArray(), which is a char[] expression rather than a String expression.

### `The password material supplied to the modeled file-input KeyStore.load call is not hard-coded.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SUP-003, CTOR-001, CTOR-002, SPEC-001. The password field used by X509KeyStoreFile.load is initialized from constructor arguments. Supplied construction sites initialize it from InteractiveKeyManager.KEYSTORE_PASSWORD, a String literal constant, and from the literal "password". The value is then converted with password.toCharArray() for the modeled load call.

### `Each modeled getKey password argument is not String-typed.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The reviewed getKey invocation supplies password.toCharArray(), a char[] expression, as required by the specification's neverTypeOf constraint for passwordKey.

### `Each modeled store password argument is not String-typed.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The reviewed store invocation supplies password.toCharArray(), a char[] expression, as required by the specification's neverTypeOf constraint for passwordOut.

### `Every modeled SetEntry operation is followed by Store in its modeled write branch.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SEQ-002. storeKey invokes setEntry and then calls save, but save can return before its keyStore.store invocation when its shared-preference version condition is true. The supplied source does not establish whether that branch is reachable for a given setEntry execution.

### `Every modeled Store operation is preceded by SetEntry in its modeled write branch.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SEQ-002. load(boolean) can call save when !file.exists() && createNew, and save invokes keyStore.store without a preceding setEntry in that method. Whether that conditional path executes depends on the file state and createNew value at runtime.

### `Each modeled getKey operation occurs after Load on the same KeyStore object.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SEQ-002. getPrivateKey calls reloadIfNeeded before keyStore.getKey, but reloadIfNeeded only invokes load(false) when the shared-preference version condition holds. The supplied source does not establish initialization state or the version condition for every getPrivateKey invocation.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The KeyStore type argument is one of the KeyStoreSpec-permitted type strings.**
  The source calls KeyStore.getInstance("BKS"), while the specification permits only JCEKS, JKS, DKS, PKCS11, and PKCS12.

- **The password material supplied to the modeled file-input KeyStore.load call is not hard-coded.**
  The password field used by X509KeyStoreFile.load is initialized from constructor arguments. Supplied construction sites initialize it from InteractiveKeyManager.KEYSTORE_PASSWORD, a String literal constant, and from the literal "password". The value is then converted with password.toCharArray() for the modeled load call.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** In X509KeyStoreFile.load, make empty-keystore initialization and file-backed loading mutually exclusive: retain load(null, null) only on the no-file/create-new path that requires an initialized empty keystore, and retain load(inputStream, password.toCharArray()) only when loading the existing file. Do not change the BKS type, password representation, or persisted keystore format as part of this sequence repair.

- X509KeyStoreFile.load creates a java.security.KeyStore using the BKS type string and invokes two load operations on the resulting keyStore field.
- KeyStoreSpec requires the order Get, Load, followed by zero or more modeled read branches or modeled write branches.
- The two consecutive Load events after one Get violate the KeyStoreSpec order expression for the tracked keyStore object.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003

**Strategy:** In X509KeyStoreFile.load, make empty-keystore initialization and file-backed loading mutually exclusive: retain load(null, null) only on the no-file/create-new path that requires an initialized empty keystore, and retain load(inputStream, password.toCharArray()) only when loading the existing file. Do not change the BKS type, password representation, or persisted keystore format as part of this sequence repair.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/KeyStore.html) — Defines `KeyStore` as a storage facility for cryptographic keys and certificates; documents load/access requirements, method behavior and exceptions, and provider-dependent persistence.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html#keystore-types) — Describes JKS, JCEKS, DKS, PKCS11, and PKCS12 keystore type meanings.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/man/keytool.html) — States that differing keystore types are not compatible, identifies PKCS12 as the JDK 9+ default, and documents `keytool -importkeystore`.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/KeyStore.crysl) — Declares `SPEC java.security.KeyStore`, the event patterns, `ORDER` expression, type allowlist, and password constraints quoted in the findings.
