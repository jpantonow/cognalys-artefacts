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

- KeyPairSpec governs java.security.KeyPair, with an allowed event language of construction followed by zero or more getPublic() or getPrivate() events.
- TlsIdentity.loadOrCreateKeyStore creates a PKCS12 KeyStore and, on the creation path, initializes an RSA KeyPairGenerator with KEY_SIZE_BITS before calling generateKeyPair().
- The source passes the generated pair's private and public Kotlin properties to createCertificate and stores the private property in a PKCS12 key entry that is written to localsend-identity.p12.
- The source reloads the PKCS12 store from the identity file when it exists and returns it early when the configured alias is present.
- In each of two reported exploratory runs, the runtime trace lists execution of loadOrCreateKeyStore but lists generateKeyPair as not executed; this does not establish that generateKeyPair cannot execute on another path or run.
- The supplied evidence does not establish the exact active CrySL rule bundle, analyzer configuration, bytecode receiver binding, or predicate-propagation path needed to determine whether the reported KeyPairSpec order condition is a defect in this source.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether Kotlin property accesses keyPair.private and keyPair.public resolve to java.security.KeyPair.getPrivate() and getPublic() on the object monitored by KeyPairSpec.
- Whether the reported runtime location corresponds to either of those accessor calls, a different KeyPair object, or an analyzer observation gap.
- Whether the active KeyPairGenerator rule establishes generatedKeypair for the result of generator.generateKeyPair() under the detector configuration that produced the alert.
- Whether a constructor event, accessor event, or provenance-predicate condition caused the reported order label.
- Whether the detector's creation-unobserved label represents a real protocol defect rather than incomplete construction or provenance observation.

## Predicate assessment

### `KeyPairSpec is applied only to resolved uses of java.security.KeyPair and its specified constructor or zero-argument accessor events.` — confirmed (the requirement holds)

Evidence IDs: SPEC-001, WEB-006. The verified specification scopes itself to java.security.KeyPair and defines Con as the two-argument KeyPair constructor and GetPubl/GetPriv as zero-argument accessors.

### `The KeyPairGenerator used to obtain keyPair is initialized before generateKeyPair() is invoked in loadOrCreateKeyStore.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The source calls KeyPairGenerator.getInstance("RSA"), then generator.initialize(KEY_SIZE_BITS), then generator.generateKeyPair() in that order.

### `Every java.security.KeyPair object governed in loadOrCreateKeyStore follows the KeyPairSpec event language of construction followed by zero or more public/private accessor calls.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SEQ-001. The supplied Kotlin source uses keyPair.private and keyPair.public, but it does not itself resolve these property accesses to java.security.KeyPair.getPrivate()/getPublic(), identify the monitored receiver object, or provide a resolved bytecode call sequence. The lexical sequence evidence is explicitly not sufficient to establish receiver or overload resolution.

### `A KeyPair object without an observed KeyPair constructor event carries the generatedKeypair predicate required by KeyPairSpec.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The rule conditionally requires generatedKeypair[this, _] when no constructor event is observed. The supplied source shows a KeyPairGenerator result, but it does not establish the active KeyPairGenerator rule, analyzer predicate propagation, or a generatedKeypair analysis fact for the relevant receiver.

### `The PublicKey and PrivateKey arguments of any governed KeyPair constructor carry the generatedPubkey and generatedPrivkey predicates required by KeyPairSpec.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source does not establish a resolved java.security.KeyPair constructor invocation in the reviewed method, nor provenance predicates for constructor arguments.

### `The generated key pair's Kotlin private and public component accesses are supplied to createCertificate in loadOrCreateKeyStore.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The source directly passes keyPair.private and keyPair.public as the two arguments to createCertificate after generateKeyPair().

### `The generated private-key component is supplied to the PKCS12 store entry written by loadOrCreateKeyStore.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The source passes keyPair.private to store.setKeyEntry and subsequently writes the store to the identity file.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not change the PKCS12/key-pair creation path on this record. First resolve the bytecode targets and receivers for Kotlin `keyPair.private` and `keyPair.public`, obtain the active KeyPairGenerator/KeyPair predicate-propagation trace, and obtain the governing KeyStoreSpec rule and event trace for the joined KeyStore report. Reassess the separately co-reported SSLContext trust-manager finding from `createSslContext` independently once its source and call bindings are supplied.

- KeyPairSpec governs java.security.KeyPair, with an allowed event language of construction followed by zero or more getPublic() or getPrivate() events.
- TlsIdentity.loadOrCreateKeyStore creates a PKCS12 KeyStore and, on the creation path, initializes an RSA KeyPairGenerator with KEY_SIZE_BITS before calling generateKeyPair().
- The source passes the generated pair's private and public Kotlin properties to createCertificate and stores the private property in a PKCS12 key entry that is written to localsend-identity.p12.
- The supplied evidence does not establish the exact active CrySL rule bundle, analyzer configuration, bytecode receiver binding, or predicate-propagation path needed to determine whether the reported KeyPairSpec order condition is a defect in this source.

## Forward compatibility

**Status:** `preserved`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-006

**Strategy:** Do not change the PKCS12/key-pair creation path on this record. First resolve the bytecode targets and receivers for Kotlin `keyPair.private` and `keyPair.public`, obtain the active KeyPairGenerator/KeyPair predicate-propagation trace, and obtain the governing KeyStoreSpec rule and event trace for the joined KeyStore report. Reassess the separately co-reported SSLContext trust-manager finding from `createSslContext` independently once its source and call bindings are supplied.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/KeyPair.html) — `KeyPair` holds public/private keys, does not itself enforce security, and should be handled like a private key; it is available since Java 1.1.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/KeyPairGenerator.html) — `KeyPairGenerator` generates key pairs and Oracle recommends explicit initialization rather than dependence on provider defaults.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/KeyFactory.html) — `KeyFactory` provides `generatePublic(KeySpec)` and `generatePrivate(KeySpec)` for supported conversions.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/Key.html) — Public-key and private-key encodings may use X.509 `SubjectPublicKeyInfo` and PKCS #8 respectively, while a key may not support encoding.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/serialized-form.html) — Java SE 17 and Java SE 26 document the same `KeyPair` serialVersionUID and `privateKey`/`publicKey` serialized fields.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/KeyPair.crysl) — The rule is scoped by `SPEC java.security.KeyPair`, defines the constructor and zero-argument accessor events, and includes `noCallTo[Con] => generatedKeypair[this, _];`.
