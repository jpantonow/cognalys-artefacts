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
- **Runtime security impact:** `unknown`
- **Scope:** `incomplete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the observed call sequence is not one KeyStoreSpec accepts

## Confirmed cause

The reported order violation is caused by X509KeyStoreFile.load(boolean) assigning the result of KeyStore.getInstance("BKS") to the keyStore field and then invoking keyStore.load(null, null) followed by keyStore.load(is, password.toCharArray()) on that same field. KeyStoreSpec permits Get followed by one Load before its read/write repetitions, not a second Load.

## Confirmed facts

- KeyStoreSpec governs java.security.KeyStore and defines the accepted protocol as Get, Load, followed by zero or more read or write branches consisting of optional GetEntry then GetKey, or SetEntry then Store.
- X509KeyStoreFile.load(boolean) resolves its factory and two Load invocations to java.security.KeyStore and performs Get, Load, Load on the keyStore field in source order.
- The source-level Get, Load, Load path in X509KeyStoreFile.load(boolean) does not conform to the KeyStoreSpec order expression.
- The reviewed factory uses the BKS type string, which does not satisfy the KeyStoreSpec allowlist constraint.
- At least one X509KeyStoreFile construction and load path uses a hard-coded password value: CTOR-002 passes the literal "password" to the constructor before invoking load(false).
- The supplied runtime measurement reports a sequence label at the second Load source location in two runs, but it does not establish provider support, normal return, the source value that reached the call, or security impact.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether BKS is supported by the deployed provider and Android runtime.
- Whether either KeyStore.load invocation completed normally in the explored executions.
- Whether any runtime trace invokes Store after SetEntry for each relevant storeKey execution, rather than returning early from save().
- Whether every getPrivateKey execution has a prior successful Load on the same field-held KeyStore object.
- What value defines KEYSTORE_PASSWORD and whether its construction path supplies a non-hard-coded password.
- Whether the historical detector used the supplied mutable-master KeyStoreSpec revision and how it models wrappers, fields, and interprocedural order.

## Predicate assessment

### `Each governed java.security.KeyStore invocation sequence on the keyStore field conforms to the KeyStoreSpec protocol.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, SEQ-002. The protocol requires Get, then Load, followed only by repetitions of an optional GetEntry plus GetKey or SetEntry plus Store. In load(boolean), the same keyStore field is assigned from KeyStore.getInstance("BKS"), then receives keyStore.load(null, null), and—after that initial load returns normally—receives keyStore.load(is, password.toCharArray()). A second Load is not admitted at that position in the protocol.

### `The type argument supplied to each governed KeyStore.getInstance call belongs to the KeyStoreSpec allowlist.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The reviewed factory call is java.security.KeyStore.getInstance("BKS"). KeyStoreSpec permits only JCEKS, JKS, DKS, PKCS11, and PKCS12 for its type argument, and BKS is not among those values.

### `Each modeled load password is supplied as a char[] rather than as a String-typed argument.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The resolved second load call passes password.toCharArray(), and the first load invocation is resolved as the InputStream,char[] overload with null arguments. The specification's String-type restriction applies to modeled password variables, not to the String field before conversion.

### `Each modeled passwordIn value used to load a keystore is not hard-coded.` — violated (the requirement does not hold)

Evidence IDs: CTOR-002, SRC-001, SPEC-001. One construction site creates X509KeyStoreFile with the compiled String literal "password" and immediately invokes ks.load(false). The constructor stores that argument in the password field, and load passes password.toCharArray() to the file-backed KeyStore.load invocation. This establishes a hard-coded passwordIn path for that instance.

### `Each governed GetKey operation occurs after a Load on the same KeyStore object.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. getPrivateKey invokes reloadIfNeeded(), but reloadIfNeeded loads only when sharedPrefs is non-null and the stored version differs. The supplied source does not establish the object lifecycle or runtime state for every getPrivateKey invocation, including whether a prior successful load initialized keyStore.

### `Each governed SetEntry operation is followed by Store in the modeled write branch.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. storeKey calls load(false), invokes keyStore.setEntry(...), and then calls save(). However, save can return before keyStore.store(...) when the shared-preference version check fails. The supplied evidence does not establish whether a SetEntry execution reaches Store for each runtime state.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The type argument supplied to each governed KeyStore.getInstance call belongs to the KeyStoreSpec allowlist.**
  The reviewed factory call is java.security.KeyStore.getInstance("BKS"). KeyStoreSpec permits only JCEKS, JKS, DKS, PKCS11, and PKCS12 for its type argument, and BKS is not among those values.

- **Each modeled passwordIn value used to load a keystore is not hard-coded.**
  One construction site creates X509KeyStoreFile with the compiled String literal "password" and immediately invokes ks.load(false). The constructor stores that argument in the password field, and load passes password.toCharArray() to the file-backed KeyStore.load invocation. This establishes a hard-coded passwordIn path for that instance.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Remove only the preliminary KeyStore.load(null, null) call from X509KeyStoreFile.load(boolean), retaining KeyStore.getInstance("BKS"), the file-backed load, and the char[] password conversion. Do not replace BKS or alter the persisted keystore representation as part of this order-only correction.

- KeyStoreSpec governs java.security.KeyStore and defines the accepted protocol as Get, Load, followed by zero or more read or write branches consisting of optional GetEntry then GetKey, or SetEntry then Store.
- X509KeyStoreFile.load(boolean) resolves its factory and two Load invocations to java.security.KeyStore and performs Get, Load, Load on the keyStore field in source order.
- The source-level Get, Load, Load path in X509KeyStoreFile.load(boolean) does not conform to the KeyStoreSpec order expression.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C-001, C-002, C-003

**Strategy:** Remove only the preliminary KeyStore.load(null, null) call from X509KeyStoreFile.load(boolean), retaining KeyStore.getInstance("BKS"), the file-backed load, and the char[] password conversion. Do not replace BKS or alter the persisted keystore representation as part of this order-only correction.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/KeyStore.html) — Defines `KeyStore` as a storage facility for cryptographic keys and certificates; documents load/access requirements, method behavior and exceptions, and provider-dependent persistence.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html#keystore-types) — Describes JKS, JCEKS, DKS, PKCS11, and PKCS12 keystore type meanings.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/man/keytool.html) — States that differing keystore types are not compatible, identifies PKCS12 as the JDK 9+ default, and documents `keytool -importkeystore`.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/KeyStore.crysl) — Declares `SPEC java.security.KeyStore`, the event patterns, `ORDER` expression, type allowlist, and password constraints quoted in the findings.
