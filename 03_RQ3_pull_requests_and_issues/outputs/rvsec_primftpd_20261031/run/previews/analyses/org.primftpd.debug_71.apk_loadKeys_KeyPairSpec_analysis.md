<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `loadKeys`

**Project:** `org.primftpd.debug_71.apk`  
**Class:** `org.primftpd.services.SshServerService`  
**Specification:** `KeyPairSpec`  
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

no generator of the private key given to the KeyPair constructor was observed

## Confirmed cause

The dynamic analysis observed this violation while the app ran: no generator of the private key given to the KeyPair constructor was observed

## Confirmed facts

- SshServerService.loadKeys directly constructs java.security.KeyPair objects from a PublicKey and a PrivateKey reconstructed from files.
- KeyPairSpec requires generatedPubkey for the public constructor argument and generatedPrivkey for the private constructor argument when the KeyPair constructor event is observed.
- The repository contains host-key generation routines that use key-pair generators and serialize generated component keys to output streams.
- In one runtime-measured run, the monitor reported no admitted private-key producer for the value reaching SshServerService.java:341.
- Direct java.security.KeyPair construction stores existing component key references and does not itself establish key provenance, correspondence, strength, or secure storage.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the public-key and private-key files opened by SshServerService.loadKeys were produced by the repository's HostKeyAlgorithm generation routines, imported from elsewhere, restored, or modified after generation.
- Whether CrySL generatedPubkey and generatedPrivkey predicates propagate through the observed serialization-to-file and file-to-KeyFactory reconstruction paths under the analyzer configuration that produced the report.
- Whether the public and private key objects reconstructed from separately read files mathematically correspond and are usable together.
- Which exact active CrySL rule bundle and analyzer configuration produced the reported UnsatisfiedConstraint category.

## Predicate assessment

### `The call at SshServerService.loadKeys constructs a java.security.KeyPair with a PublicKey argument and a PrivateKey argument.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The target source imports java.security.KeyPair, PublicKey, and PrivateKey; declares the two local arguments with PublicKey and PrivateKey types; and invokes new KeyPair(publicKey, privateKey). The specification governs this resolved constructor shape.

### `The PublicKey supplied to the KeyPair constructor carries the generatedPubkey[publicKey] predicate required by KeyPairSpec.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-003, SRC-004, SPEC-001. The public-key argument is read from a file through HostKeyAlgorithm.readPublicKey. Although repository code contains key-generation routines that produce public keys and serialize them to caller-supplied output streams, the supplied evidence does not establish that the exact file read by loadKeys was written by those routines or that CrySL's predicate propagates through the serialization and reconstruction path.

### `The PrivateKey supplied to the KeyPair constructor carries the generatedPrivkey[privateKey] predicate required by KeyPairSpec.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-003, SRC-004, SPEC-001, RUN-001. The private-key argument is read from a file through HostKeyAlgorithm.readPrivateKey. Repository generation routines create private keys using key-pair generators and serialize them to caller-supplied output streams, but the evidence does not connect those output streams to the specific files subsequently opened by loadKeys, nor establish CrySL predicate propagation through file storage and KeyFactory reconstruction. In one measured run, the runtime monitor reported that no admitted producer was observed for the private-key value reaching the governed location; that measurement does not identify the source expression or prove that the predicate does not hold.

### `Accessor events on the KeyPair objects constructed by loadKeys occur only after their construction.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. loadKeys constructs and returns the list before launchServer installs the provider. The provider's getKeyTypes loop later invokes keyPair.getPrivate() on elements of that list. This ordering conforms to the specified construction-then-accessor event language for the observed accessor use.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not replace persisted SSH host-key components with newly generated keys merely to create a locally observable KeyPairGenerator provenance. First establish whether the files loaded by loadKeys are the application-generated host-key files and whether the active CrySL analysis can propagate the relevant predicates through serialization and reconstruction. Any later repair must preserve the existing persisted host-key identity unless compatibility review establishes that rotating it is acceptable.

- SshServerService.loadKeys directly constructs java.security.KeyPair objects from a PublicKey and a PrivateKey reconstructed from files.
- KeyPairSpec requires generatedPubkey for the public constructor argument and generatedPrivkey for the private constructor argument when the KeyPair constructor event is observed.
- The repository contains host-key generation routines that use key-pair generators and serialize generated component keys to output streams.
- The supplied evidence does not establish that the exact component-key files loaded by SshServerService.loadKeys originated from the repository generation routines or retain the CrySL generated-key predicates after persistence and reconstruction.
- In one runtime-measured run, the monitor reported no admitted private-key producer for the value reaching SshServerService.java:341.
- Direct java.security.KeyPair construction stores existing component key references and does not itself establish key provenance, correspondence, strength, or secure storage.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005, CLM-006

**Strategy:** Do not replace persisted SSH host-key components with newly generated keys merely to create a locally observable KeyPairGenerator provenance. First establish whether the files loaded by loadKeys are the application-generated host-key files and whether the active CrySL analysis can propagate the relevant predicates through serialization and reconstruction. Any later repair must preserve the existing persisted host-key identity unless compatibility review establishes that rotating it is acceptable.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/KeyPair.html) — Documents `KeyPair` as a holder of public and private keys; says it does not enforce security; documents `KeyPair(PublicKey, PrivateKey)`, `getPublic()`, and `getPrivate()`; lists the class as serializable and since Java 1.1.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/KeyPairGenerator.html) — Documents `KeyPairGenerator` as the engine for generating public/private key pairs, `generateKeyPair()` as producing a pair, and recommends explicit initialization rather than relying on provider defaults.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — Documents component-key encodings and specifications, including X.509 public-key and PKCS #8 private-key forms, and documents `KeyFactory` conversion between key specifications/encodings and key objects.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/serialized-form.html) — Records `KeyPair` serialVersionUID `-7565189502268009837L` and serialized fields `privateKey` and `publicKey`.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/KeyPair.crysl) — Scopes the rule to `SPEC java.security.KeyPair`; declares `KeyPair(publicKey, privateKey)`, `getPublic()`, and `getPrivate()` events; and contains the listed generated-key predicates and `noCallTo[Con]` condition.
- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/security/KeyPair.html) — `KeyPair` has a constructor accepting `PublicKey` and `PrivateKey`; its documented parameters do not include a generator or provenance requirement.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/KeyPairGenerator.html) — `KeyPairGenerator.generateKeyPair()` generates and returns a `KeyPair`.
