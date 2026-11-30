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

- KeyPairSpec targets java.security.KeyPair and permits a constructor event followed by zero or more getPublic() or getPrivate() events.
- When no KeyPair constructor event is observed, KeyPairSpec requires the CrySL generatedKeypair[this, _] predicate.
- loadOrCreateKeyStore creates an RSA KeyPairGenerator, initializes it with KEY_SIZE_BITS, generates a keyPair, and uses its private and public components to create a certificate and store a key entry.
- loadOrCreateKeyStore is directly called from the TlsIdentity property initializer that initializes keyStore.
- Runtime exploration recorded the creation-unobserved label at TlsIdentity.kt:77 in two runs, while the supplied runtime observations list loadOrCreateKeyStore as executed and list KeyPairSpec as not executed.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether keyPair.private and keyPair.public resolve to java.security.KeyPair accessor invocations governed by KeyPairSpec.
- Whether a KeyPairSpec constructor event, accessor event, or no-constructor predicate requirement was evaluated at TlsIdentity.kt:77.
- Whether the analyzer propagated generatedKeypair provenance from the KeyPairGenerator result to the reported object.
- Why the supplied runtime metadata records a creation-unobserved report while separately listing KeyPairSpec as not executed.
- Which active CrySL rule bundle, analyzer configuration, and trace-to-label mapping produced KEYPAIR-ORDER-01.

## Predicate assessment

### `Each operation evaluated under KeyPairSpec resolves to an invocation on a java.security.KeyPair receiver or to its two-argument constructor.` — unknown (the evidence does not decide)

Evidence IDs: SPEC-001, SRC-001, SUP-001. KeyPairSpec governs only java.security.KeyPair constructor and accessor events. The reviewed Kotlin source contains keyPair.private and keyPair.public property syntax, but the supplied catalog does not resolve those source expressions to java.security.KeyPair.getPrivate() and getPublic(), nor does it identify a resolved java.security.KeyPair constructor invocation in the method.

### `For every governed java.security.KeyPair object whose constructor event is not observed, a generatedKeypair[this, _] predicate is available.` — unknown (the evidence does not decide)

Evidence IDs: SPEC-001, SRC-001, SUP-003. The specification conditionally requires generatedKeypair[this, _] when no constructor event is observed. The source shows a KeyPairGenerator-generated value assigned to keyPair, but the supplied evidence does not establish the active analyzer's predicate propagation from generateKeyPair() to the object involved in the reported rule evaluation.

### `Every observed java.security.KeyPair event sequence follows construction before zero or more public-key or private-key accessor events.` — unknown (the evidence does not decide)

Evidence IDs: SPEC-001, SRC-001, SUP-004. The specification permits Con followed by zero or more GetPubl or GetPriv events. The supplied source and runtime metadata do not provide a resolved KeyPair event trace for the reported object, so its rule-level sequence cannot be established.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not select a replacement construction or alter the generated key-pair flow. First resolve the compiled bindings for the Kotlin component-property accesses and obtain the detector trace/provenance for the reported KeyPair object; only then can a behavior-preserving remedy, if any, be identified for both the KeyPairSpec finding and its joined KeyStoreSpec sequence finding.

- KeyPairSpec targets java.security.KeyPair and permits a constructor event followed by zero or more getPublic() or getPrivate() events.
- When no KeyPair constructor event is observed, KeyPairSpec requires the CrySL generatedKeypair[this, _] predicate.
- loadOrCreateKeyStore creates an RSA KeyPairGenerator, initializes it with KEY_SIZE_BITS, generates a keyPair, and uses its private and public components to create a certificate and store a key entry.
- Runtime exploration recorded the creation-unobserved label at TlsIdentity.kt:77 in two runs, while the supplied runtime observations list loadOrCreateKeyStore as executed and list KeyPairSpec as not executed.
- The supplied evidence does not establish which resolved KeyPairSpec event or predicate-provenance path caused the runtime report.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-005, CLM-006

**Strategy:** Do not select a replacement construction or alter the generated key-pair flow. First resolve the compiled bindings for the Kotlin component-property accesses and obtain the detector trace/provenance for the reported KeyPair object; only then can a behavior-preserving remedy, if any, be identified for both the KeyPairSpec finding and its joined KeyStoreSpec sequence finding.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/KeyPair.html) — `KeyPair` is a documented holder of public/private components; direct construction is documented and no JDK call-sequence protocol is specified.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/KeyPairGenerator.html) — `KeyPairGenerator` generates key pairs, and explicit initialization is recommended over reliance on provider defaults.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/Key.html) — External key encodings are component-key properties; common representations include X.509 public-key and PKCS#8 private-key encodings, and encoding may be unavailable.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/serialized-form.html) — The documented serialized form has `privateKey` and `publicKey` fields and serialVersionUID `-7565189502268009837L`.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/KeyPair.crysl) — The rule targets `java.security.KeyPair`, describes constructor/accessor events, permits `Con, (GetPubl | GetPriv)*`, and requires `generatedKeypair[this, _]` where no constructor event is called.
