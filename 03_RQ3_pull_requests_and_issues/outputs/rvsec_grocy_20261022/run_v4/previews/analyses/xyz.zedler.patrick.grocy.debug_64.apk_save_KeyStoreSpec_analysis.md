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
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the observed call sequence is not one KeyStoreSpec accepts

## Confirmed cause

In load(boolean), the conditional create-new route assigns keyStore from KeyStore.getInstance("BKS"), loads it, and invokes save(), whose Store event occurs without a preceding SetEntry on that newly created KeyStore object. This violates KeyStoreSpec's modeled write order.

## Confirmed facts

- KeyStoreSpec governs java.security.KeyStore and defines the accepted protocol as Get, Load, followed by zero or more read branches or SetEntry/Store write branches.
- The reviewed X509KeyStoreFile source imports java.security.KeyStore, stores a KeyStore in the keyStore field, and invokes its getInstance, load, getKey, setEntry, and store methods.
- The reviewed source requests the BKS KeyStore type through KeyStore.getInstance("BKS").
- The source contains a conditional create-new path from load(boolean) to save() that reaches keyStore.store without a preceding setEntry on the newly created KeyStore field value.
- A supplied construction site passes the literal password "password" to X509KeyStoreFile and then invokes load(false) on that instance.
- Runtime exploration executed X509KeyStoreFile.load and X509KeyStoreFile.save in each of the two reported explorer runs.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which concrete same-object KeyStore event sequence occurred in the two runtime reports at the store location is not established by the supplied runtime measurements.
- Whether the BKS provider exists and successfully supports the requested type on the deployed runtime is not established.
- Whether keyStore.load operations completed normally, including file integrity verification or password-based unlocking, is not established.
- Whether the conditional create-new path was the path exercised by either reported runtime run is not established.
- Whether a changed usage sequence preserves readability and compatibility of the persisted keystore for the actual provider, runtime versions, and entries is not established.
- The exact detector implementation behavior for unresolved calls, interprocedural state, and exception paths is not established by the supplied specification.

## Predicate assessment

### `The KeyStore type argument supplied to java.security.KeyStore.getInstance must be one of JCEKS, JKS, DKS, PKCS11, or PKCS12.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The reviewed source calls KeyStore.getInstance("BKS"), while the specification allowlist excludes BKS.

### `Each modeled KeyStore Load event must occur after Get on the same KeyStore object.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The load(boolean) method assigns keyStore from KeyStore.getInstance("BKS") and then invokes keyStore.load(null, null); the later keyStore.load(is, password.toCharArray()) uses that same field unless control has left the method through an exception.

### `Each modeled KeyStore Store event must occur after SetEntry in the modeled write branch.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. On the conditional route in load(boolean) where !file.exists() and createNew are true, the source assigns a new KeyStore, invokes load(null, null), then calls save(), whose store call is reached without any preceding setEntry on that new field value.

### `The password supplied to a modeled KeyStore load call must not be hard-coded.` — violated (the requirement does not hold)

Evidence IDs: CTOR-002, SRC-001, SPEC-001. A construction site creates X509KeyStoreFile with the literal "password" and immediately invokes ks.load(false). The target source converts the instance password field to char[] for keyStore.load(is, password.toCharArray()).

### `The password arguments supplied to modeled KeyStore load, store, and getKey calls must not be String-typed.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source supplies password.toCharArray() to keyStore.load, keyStore.store, and keyStore.getKey. The specification requires char[] rather than String for these modeled password variables.

### `The deployed runtime provider must support the requested BKS KeyStore type.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SUP-002. The source requests BKS, but the supplied runtime observations do not establish that KeyStore.getInstance("BKS") executed successfully or identify the provider that would service it.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The KeyStore type argument supplied to java.security.KeyStore.getInstance must be one of JCEKS, JKS, DKS, PKCS11, or PKCS12.**
  The reviewed source calls KeyStore.getInstance("BKS"), while the specification allowlist excludes BKS.

- **The password supplied to a modeled KeyStore load call must not be hard-coded.**
  A construction site creates X509KeyStoreFile with the literal "password" and immediately invokes ks.load(false). The target source converts the instance password field to char[] for keyStore.load(is, password.toCharArray()).

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Correct the reported order violation without changing the persisted keystore type: retain the existing BKS selection and ensure the create-new route does not persist an empty KeyStore before an entry has been set. Persistence should remain on the established storeKey route, where setEntry precedes save/store. Do not replace BKS with a whitelist type as part of this order fix, because that would change the on-disk keystore format and requires separate compatibility review.

- KeyStoreSpec governs java.security.KeyStore and defines the accepted protocol as Get, Load, followed by zero or more read branches or SetEntry/Store write branches.
- The reviewed X509KeyStoreFile source imports java.security.KeyStore, stores a KeyStore in the keyStore field, and invokes its getInstance, load, getKey, setEntry, and store methods.
- The source contains a conditional create-new path from load(boolean) to save() that reaches keyStore.store without a preceding setEntry on the newly created KeyStore field value.
- Runtime exploration executed X509KeyStoreFile.load and X509KeyStoreFile.save in each of the two reported explorer runs.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLAIM-001, CLAIM-002, CLAIM-004, CLAIM-006

**Strategy:** Correct the reported order violation without changing the persisted keystore type: retain the existing BKS selection and ensure the create-new route does not persist an empty KeyStore before an entry has been set. Persistence should remain on the established storeKey route, where setEntry precedes save/store. Do not replace BKS with a whitelist type as part of this order fix, because that would change the on-disk keystore format and requires separate compatibility review.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/KeyStore.html) — Defines `KeyStore` as a storage facility for cryptographic keys and certificates; documents load/access requirements, method behavior and exceptions, and provider-dependent persistence.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html#keystore-types) — Describes JKS, JCEKS, DKS, PKCS11, and PKCS12 keystore type meanings.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/man/keytool.html) — States that differing keystore types are not compatible, identifies PKCS12 as the JDK 9+ default, and documents `keytool -importkeystore`.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/KeyStore.crysl) — Declares `SPEC java.security.KeyStore`, the event patterns, `ORDER` expression, type allowlist, and password constraints quoted in the findings.
