<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `save`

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
- **Scope:** `incomplete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the observed call sequence is not one KeyStoreSpec accepts

## Confirmed cause

The initial-keystore creation branch invokes Store on the same java.security.KeyStore field after Get and Load but before any SetEntry, which violates the reported KeyStoreSpec order requirement (C-001, C-002, C-003).

## Confirmed facts

- The reviewed class imports java.security.KeyStore, declares keyStore with that type, and invokes KeyStore.getInstance("BKS"), keyStore.load, keyStore.getKey, keyStore.setEntry, and keyStore.store.
- KeyStoreSpec governs java.security.KeyStore and defines the modeled protocol Get, Load, followed by repetitions of either optional GetEntry then GetKey or SetEntry then Store.
- The source contains a conditional execution path that loads a newly created KeyStore and then stores it without a preceding setEntry call on that object.
- The reviewed factory argument is the literal BKS, while the specification's factory-type allowlist excludes BKS.
- A literal password flows from a supplied X509KeyStoreFile construction site to a modeled KeyStore load password argument.
- A runtime detector measurement reports the sequence label at X509KeyStoreFile.java:129 in two exploration runs; the measurement does not identify the individual KeyStore events or their same-object order.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which exact KeyStore events, object identities, and call order occurred in the two runtime exploration runs.
- Whether the BKS provider is available and supports the reviewed file and operations on the deployed Android runtime.
- Whether every public getPrivateKey invocation is preceded by successful KeyStore initialization.
- Whether the save version-guard return can occur after storeKey has performed setEntry in a relevant execution.
- Which detector version, configuration, and historical CrySL rule revision produced the reported sequence label.

## Predicate assessment

### `The KeyStore factory type argument is one of the KeyStoreSpec-allowed type strings.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source invokes java.security.KeyStore.getInstance with the literal "BKS". KeyStoreSpec allows only JCEKS, JKS, DKS, PKCS11, and PKCS12, which does not include BKS.

### `Each governed KeyStore Store event follows SetEntry on the same KeyStore object in the modeled write branch.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. In load(boolean), the source assigns keyStore from KeyStore.getInstance("BKS"), calls keyStore.load(null, null), and, when the file does not exist and createNew is true, calls save(). save() invokes keyStore.store(fos, password.toCharArray()) on that field without a preceding setEntry on this path. The specification permits Store only after SetEntry in its modeled write branch.

### `A governed KeyStore Load event follows Get on the same KeyStore object.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. load(boolean) first assigns the keyStore field from KeyStore.getInstance("BKS") and then invokes keyStore.load(null, null) on that field. The same method later invokes keyStore.load(is, password.toCharArray()) on the same field.

### `A governed KeyStore SetEntry event follows Load on the same KeyStore object.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. storeKey calls load(false) before invoking keyStore.setEntry(alias, entry, protection). load(boolean) constructs and loads the keyStore field before returning normally.

### `The password values passed to modeled KeyStore load, store, and getKey calls are not String-typed.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The password arguments at the modeled calls are password.toCharArray(), whose source expression produces char[]. This applies to load(InputStream, char[]), store(OutputStream, char[]), and getKey(String, char[]) in the reviewed class.

### `The password supplied to the modeled KeyStore load operation is not hard-coded.` — violated (the requirement does not hold)

Evidence IDs: CTOR-002, SRC-001, SPEC-001. A construction site creates X509KeyStoreFile with the literal "password" and immediately invokes ks.load(false). The constructor stores that argument in the password field, and load passes password.toCharArray() to keyStore.load(is, password.toCharArray()).

### `Each governed KeyStore getKey event is preceded by Load on the same KeyStore object.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. getPrivateKey invokes reloadIfNeeded before keyStore.getKey, but reloadIfNeeded calls load(false) only when sharedPrefs is non-null and the recorded version differs. The supplied evidence does not establish initialization for every getPrivateKey invocation or all externally possible lifecycle paths.

### `Each governed KeyStore SetEntry event is followed by Store on every relevant execution path.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. storeKey invokes save() after setEntry, but save() can return before invoking keyStore.store when its SharedPreferences version check detects that the keystore is not up to date. Whether that branch is reachable after the observed setEntry depends on runtime state and interleavings not established by the supplied evidence.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The KeyStore factory type argument is one of the KeyStoreSpec-allowed type strings.**
  The source invokes java.security.KeyStore.getInstance with the literal "BKS". KeyStoreSpec allows only JCEKS, JKS, DKS, PKCS11, and PKCS12, which does not include BKS.

- **The password supplied to the modeled KeyStore load operation is not hard-coded.**
  A construction site creates X509KeyStoreFile with the literal "password" and immediately invokes ks.load(false). The constructor stores that argument in the password field, and load passes password.toCharArray() to keyStore.load(is, password.toCharArray()).

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Keep the BKS format unchanged and remove or defer the initial-creation-path Store that occurs immediately after Load with no SetEntry. Persist a newly created keystore through the existing SetEntry-to-save path once an entry is actually written. Do not replace BKS merely to satisfy the rule's type allowlist: BKS usage matches the rule's documented provider-integrated false-positive shape, and changing keystore type risks incompatible persisted files.

- The reviewed class imports java.security.KeyStore, declares keyStore with that type, and invokes KeyStore.getInstance("BKS"), keyStore.load, keyStore.getKey, keyStore.setEntry, and keyStore.store.
- KeyStoreSpec governs java.security.KeyStore and defines the modeled protocol Get, Load, followed by repetitions of either optional GetEntry then GetKey or SetEntry then Store.
- The source contains a conditional execution path that loads a newly created KeyStore and then stores it without a preceding setEntry call on that object.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C-001, C-002, C-003

**Strategy:** Keep the BKS format unchanged and remove or defer the initial-creation-path Store that occurs immediately after Load with no SetEntry. Persist a newly created keystore through the existing SetEntry-to-save path once an entry is actually written. Do not replace BKS merely to satisfy the rule's type allowlist: BKS usage matches the rule's documented provider-integrated false-positive shape, and changing keystore type risks incompatible persisted files.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/KeyStore.html) — Defines `KeyStore` as a storage facility for cryptographic keys and certificates; documents load/access requirements, method behavior and exceptions, and provider-dependent persistence.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html#keystore-types) — Describes JKS, JCEKS, DKS, PKCS11, and PKCS12 keystore type meanings.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/man/keytool.html) — States that differing keystore types are not compatible, identifies PKCS12 as the JDK 9+ default, and documents `keytool -importkeystore`.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/KeyStore.crysl) — Declares `SPEC java.security.KeyStore`, the event patterns, `ORDER` expression, type allowlist, and password constraints quoted in the findings.
