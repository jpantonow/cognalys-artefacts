<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `generateKeystoreNativeKey`

**Project:** `com.orgzlyrevived.debug_292.apk`  
**Class:** `com.orgzly.android.git.SshKey`  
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

- KeyPairSpec is scoped to java.security.KeyPair and models its two-argument constructor plus zero-argument getPublic and getPrivate accessors.
- generateKeystoreNativeKey builds a KeyGenParameterSpec, initializes a KeyPairGenerator with that specification, generates a key pair, and writes the generated result's public property in SSH format.
- The supplied source does not establish a resolved KeyPairSpec-governed java.security.KeyPair event in generateKeystoreNativeKey.
- The source-level keyPair.public access may be relevant to KeyPairSpec only if it resolves to java.security.KeyPair.getPublic(), which is not established by the supplied evidence.
- RSA and ECDSA UI generation paths call generateKeystoreNativeKey with their respective Algorithm enum values.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether keyPair.public compiles to java.security.KeyPair.getPublic() in the analyzed Android build.
- Whether generatedKeypair provenance is produced by the active KeyPairGenerator rule after the observed getInstance, initialize, and generateKeyPair sequence.
- Whether the lexical constructor candidate recorded in SEQ-001 belongs to generateKeystoreNativeKey and, if so, what resolved constructor it denotes.
- What preparation requirement the active KeyPairGeneratorSpec imposes on the AlgorithmParameterSpec passed to initialize.
- Whether the separate KeyPair(publicKey, privateKey) expression in getKeyPair is a governed java.security.KeyPair construction and whether its argument provenance predicates are available.

## Predicate assessment

### `Any KeyPairSpec-governed accessor event in generateKeystoreNativeKey is resolved as an invocation on a java.security.KeyPair object.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source accesses keyPair.public after generateKeyPair(), but the supplied source does not resolve the inferred type of keyPair or establish that the Kotlin property access invokes java.security.KeyPair.getPublic(). KeyPairSpec only governs resolved java.security.KeyPair constructor and accessor events.

### `A java.security.KeyPair accessor event, if present in generateKeystoreNativeKey, occurs after a KeyPairSpec-acceptable construction or has the required generatedKeypair provenance.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source shows KeyPairGenerator.getInstance(...), initialize(parameterSpec), generateKeyPair(), and a subsequent keyPair.public property access, but it does not establish the KeyPairSpec event binding, an observed KeyPair constructor event, or a generatedKeypair predicate propagated from the generator result.

### `A directly constructed java.security.KeyPair receives component arguments that carry the required generatedPubkey and generatedPrivkey predicates.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. No resolved java.security.KeyPair constructor event is established in generateKeystoreNativeKey. A separate KeyPair(publicKey, privateKey) expression appears in getKeyPair(), but its constructor binding remains unresolved in the supplied analysis, and it is outside the reviewed target method.

### `The AlgorithmParameterSpec argument supplied to KeyPairGenerator.initialize in generateKeystoreNativeKey is built before that initialization call.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. parameterSpec is built with KeyGenParameterSpec.Builder, including algorithm-specific configuration and conditional authentication configuration, before it is passed to initialize(parameterSpec) on the KeyPairGenerator receiver.

### `The AlgorithmParameterSpec argument supplied to KeyPairGenerator.initialize satisfies any preparation requirement imposed by the co-reported KeyPairGeneratorSpec.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The source establishes that a KeyGenParameterSpec is constructed before initialize, but no KeyPairGeneratorSpec rule text, deployed rule revision, or detector configuration defining the reported preparation requirement is supplied.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not modify the key-generation sequence until compiled call binding establishes whether `keyPair.public` is the governed `java.security.KeyPair.getPublic()` event and the active KeyPairGeneratorSpec rule/configuration establishes the co-reported preparation predicate. If a governed event is confirmed, preserve the existing generator initialization-before-generation order while repairing only the rule-established missing predicate or sequence.

- KeyPairSpec is scoped to java.security.KeyPair and models its two-argument constructor plus zero-argument getPublic and getPrivate accessors.
- generateKeystoreNativeKey builds a KeyGenParameterSpec, initializes a KeyPairGenerator with that specification, generates a key pair, and writes the generated result's public property in SSH format.
- The supplied source does not establish a resolved KeyPairSpec-governed java.security.KeyPair event in generateKeystoreNativeKey.
- The source-level keyPair.public access may be relevant to KeyPairSpec only if it resolves to java.security.KeyPair.getPublic(), which is not established by the supplied evidence.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004

**Strategy:** Do not modify the key-generation sequence until compiled call binding establishes whether `keyPair.public` is the governed `java.security.KeyPair.getPublic()` event and the active KeyPairGeneratorSpec rule/configuration establishes the co-reported preparation predicate. If a governed event is confirmed, preserve the existing generator initialization-before-generation order while repairing only the rule-established missing predicate or sequence.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/KeyPair.html) — `KeyPair` holds public/private keys, does not itself enforce security, and should be handled like a private key; it is available since Java 1.1.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/KeyPairGenerator.html) — `KeyPairGenerator` generates key pairs and Oracle recommends explicit initialization rather than dependence on provider defaults.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/KeyFactory.html) — `KeyFactory` provides `generatePublic(KeySpec)` and `generatePrivate(KeySpec)` for supported conversions.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/Key.html) — Public-key and private-key encodings may use X.509 `SubjectPublicKeyInfo` and PKCS #8 respectively, while a key may not support encoding.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/serialized-form.html) — Java SE 17 and Java SE 26 document the same `KeyPair` serialVersionUID and `privateKey`/`publicKey` serialized fields.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/KeyPair.crysl) — The rule is scoped by `SPEC java.security.KeyPair`, defines the constructor and zero-argument accessor events, and includes `noCallTo[Con] => generatedKeypair[this, _];`.
