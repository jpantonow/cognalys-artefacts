<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `loadOrCreateKeyStore`

**Project:** `io.github.mouse233.localsendkotlin.debug_23.apk`  
**Class:** `io.github.mouse233.localsendkotlin.security.TlsIdentity`  
**Specification:** `KeyPairSpec`  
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

the observed call sequence is not one KeyPairSpec accepts and no construction of the key pair was observed

## Confirmed cause

The dynamic analysis observed this violation while the app ran: the observed call sequence is not one KeyPairSpec accepts and no construction of the key pair was observed

## Confirmed facts

- The reviewed method creates a PKCS12 KeyStore, loads it from an existing file when present, and otherwise loads an empty store before generating and storing a new identity.
- The reviewed method obtains a key pair by calling KeyPairGenerator.getInstance("RSA"), initialize(KEY_SIZE_BITS), and generateKeyPair().
- The reviewed method contains no source-level KeyPair(PublicKey, PrivateKey) constructor call.
- KeyPairSpec governs java.security.KeyPair constructor and accessor events and conditionally requires generatedKeypair[this, _] when no constructor event is observed.
- KeyStoreSpec models setEntry followed by store in its write branch and does not model setKeyEntry.
- The detector runtime measurement reported the creation-unobserved label at TlsIdentity.kt:77 in two runs on clean, read-only emulators.
- The KeyStore returned by loadOrCreateKeyStore is retained in the keyStore property and used to retrieve the certificate for the configured alias.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the active analyzer resolves the Kotlin keyPair.private and keyPair.public property accesses as java.security.KeyPair getPrivate() and getPublic() events.
- Whether the active KeyPairGenerator rule version establishes generatedKeypair for the result of generateKeyPair(), and whether that fact reaches this method's keyPair value.
- Which concrete KeyPairSpec event trace and receiver caused the reported order alert.
- Whether the detector's deployed KeyPairSpec and KeyStoreSpec revisions match the supplied specifications.
- Whether the KeyStoreSpec setKeyEntry/store protocol violation represents a runtime or security failure; the supplied KeyStore specification describes a modeled typestate protocol and explicitly identifies setKeyEntry as unmodeled.

## Predicate assessment

### `The KeyPairSpec accepted event sequence and conditional provenance requirement hold for every resolved java.security.KeyPair use in the reviewed method.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SUP-002, SUP-003. KeyPairSpec permits construction followed by public/private accessor calls; where no constructor event is observed, it requires generatedKeypair[this, _]. The method generates a pair through KeyPairGenerator and uses Kotlin property syntax for its private and public components, but the supplied evidence does not establish the active KeyPairGenerator predicate rule or analyzer propagation that would prove generatedKeypair for the returned pair, nor does it resolve the property accesses as KeyPairSpec events.

### `A directly constructed java.security.KeyPair has generated public-key and private-key provenance for its constructor arguments.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The reviewed method has no source-level KeyPair(PublicKey, PrivateKey) construction. It obtains keyPair from KeyPairGenerator.generateKeyPair(), so the direct-constructor requirement is not established as applicable to this method.

### `The java.security.KeyStore factory type argument satisfies the KeyStoreSpec allowed-type constraint.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-002. The method invokes KeyStore.getInstance("PKCS12"), and PKCS12 is one of the KeyStoreSpec permitted type strings.

### `Each modeled java.security.KeyStore load operation occurs after the KeyStore factory operation on the same store object.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-002. The method creates one store with KeyStore.getInstance("PKCS12") and invokes store.load(...) in both the existing-file and creation paths. The KeyStoreSpec protocol begins with Get followed by Load.

### `Each modeled java.security.KeyStore Store operation is preceded by the KeyStoreSpec SetEntry event in its write branch.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-002. On the creation path, the method invokes store.setKeyEntry(...) and then store.store(...). KeyStoreSpec models SetEntry only as setEntry(...), explicitly does not model setKeyEntry(...), and permits Store only after the modeled SetEntry event. Therefore the source trace does not meet this modeled ordering requirement.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** First obtain the active KeyPairGenerator/KeyPair rule bundle and a resolved detector or bytecode trace for the reported location. That evidence must establish whether Kotlin property access is a governed java.security.KeyPair accessor and whether the generated pair carries the required CrySL predicate. Do not introduce an artificial KeyPair construction merely to alter the analyzer trace. Independently, the joined KeyStoreSpec sequence can be made rule-conformant only by using the rule-modelled entry-writing API while preserving creation, reload, certificate retrieval, and PKCS12 persistence behavior; validate that change against a newly created and reloaded store before proposing it.

- The reviewed method creates a PKCS12 KeyStore, loads it from an existing file when present, and otherwise loads an empty store before generating and storing a new identity.
- The reviewed method obtains a key pair by calling KeyPairGenerator.getInstance("RSA"), initialize(KEY_SIZE_BITS), and generateKeyPair().
- The reviewed method contains no source-level KeyPair(PublicKey, PrivateKey) constructor call.
- KeyPairSpec governs java.security.KeyPair constructor and accessor events and conditionally requires generatedKeypair[this, _] when no constructor event is observed.
- KeyStoreSpec models setEntry followed by store in its write branch and does not model setKeyEntry.
- The detector runtime measurement reported the creation-unobserved label at TlsIdentity.kt:77 in two runs on clean, read-only emulators.
- The KeyStore returned by loadOrCreateKeyStore is retained in the keyStore property and used to retrieve the certificate for the configured alias.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005, CLM-006, CLM-007

**Strategy:** First obtain the active KeyPairGenerator/KeyPair rule bundle and a resolved detector or bytecode trace for the reported location. That evidence must establish whether Kotlin property access is a governed java.security.KeyPair accessor and whether the generated pair carries the required CrySL predicate. Do not introduce an artificial KeyPair construction merely to alter the analyzer trace. Independently, the joined KeyStoreSpec sequence can be made rule-conformant only by using the rule-modelled entry-writing API while preserving creation, reload, certificate retrieval, and PKCS12 persistence behavior; validate that change against a newly created and reloaded store before proposing it.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/KeyPair.html) — `KeyPair` is a documented holder of public/private components; direct construction is documented and no JDK call-sequence protocol is specified.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/KeyPairGenerator.html) — `KeyPairGenerator` generates key pairs, and explicit initialization is recommended over reliance on provider defaults.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/Key.html) — External key encodings are component-key properties; common representations include X.509 public-key and PKCS#8 private-key encodings, and encoding may be unavailable.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/serialized-form.html) — The documented serialized form has `privateKey` and `publicKey` fields and serialVersionUID `-7565189502268009837L`.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/KeyPair.crysl) — The rule targets `java.security.KeyPair`, describes constructor/accessor events, permits `Con, (GetPubl | GetPriv)*`, and requires `generatedKeypair[this, _]` where no constructor event is called.
