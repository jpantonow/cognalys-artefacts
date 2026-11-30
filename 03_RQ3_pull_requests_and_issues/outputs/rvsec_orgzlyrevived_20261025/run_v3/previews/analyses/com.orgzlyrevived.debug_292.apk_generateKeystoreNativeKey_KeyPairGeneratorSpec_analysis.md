<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `generateKeystoreNativeKey`

**Project:** `com.orgzlyrevived.debug_292.apk`  
**Class:** `com.orgzly.android.git.SshKey`  
**Specification:** `KeyPairGeneratorSpec`  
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

no preparation of the AlgorithmParameterSpec given to KeyPairGenerator.initialize was observed

## Confirmed cause

The dynamic analysis observed this violation while the app ran: no preparation of the AlgorithmParameterSpec given to KeyPairGenerator.initialize was observed

## Confirmed facts

- SshKey.generateKeystoreNativeKey creates a java.security.KeyPairGenerator with algorithm.algorithm and provider AndroidKeyStore, initializes it with parameterSpec, and then invokes generateKeyPair().
- The governed KeyPairGenerator specification applies to java.security.KeyPairGenerator and defines the required protocol Get → Init → Gen.
- All resolved callers of generateKeystoreNativeKey select either the Rsa or Ecdsa Algorithm enum value.
- The Rsa configuration sets key size 3072, and the Ecdsa configuration sets key size 256 and ECGenParameterSpec("secp256r1") when building the initialization specification.
- A runtime measurement recorded EC at SshKey.kt:202 in one application run and recorded that the monitor saw no admitted producer for the tracked object.
- The runtime measurement does not establish which source expression produced parameterSpec or whether the rule-defined preparedEC predicate holds.
- The source writes the generated public key in SSH text form to publicKeyFile after generateKeyPair() returns to the method.

## Unsupported hypotheses

None reported.

## Missing evidence

- What direct rule or other authoritative evidence establishes preparedRSA for the KeyGenParameterSpec built on the Rsa path?
- What direct rule or other authoritative evidence establishes preparedEC for the KeyGenParameterSpec built on the Ecdsa path?
- Does the deployed AndroidKeyStore provider accept each constructed parameter specification and successfully generate the requested key pair at runtime?
- What external-library behavior and protocol requirements apply after GitSshKeyTransportSetter returns SshKey.getKeyPair()? The supplied source establishes the call relation but not the external consumer contract.

## Predicate assessment

### `The governed KeyPairGenerator usage performs Get before Init before Gen.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SEQ-001, SPEC-001. The reviewed method obtains a java.security.KeyPairGenerator, invokes initialize(parameterSpec) inside the same run block, and then invokes generateKeyPair(). This matches the specification's required event order.

### `The algorithm supplied to the governed KeyPairGenerator is in the specification allowlist.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SRC-002, CALL-001, CALL-002, SPEC-001, WEB-005. The only Algorithm enum values are Rsa and Ecdsa. Their configurations use KeyProperties.KEY_ALGORITHM_RSA and KeyProperties.KEY_ALGORITHM_EC, documented as RSA and EC respectively; both are allowed by the specification. The two resolved callers select these two enum values.

### `Initialization supplies an AlgorithmParameterSpec to the governed KeyPairGenerator before key-pair generation.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001, WEB-007. The method builds a KeyGenParameterSpec into parameterSpec and passes that value to initialize(parameterSpec) before generateKeyPair(). KeyGenParameterSpec is the Android Keystore specification used for key-generator initialization.

### `The parameter specification passed on the RSA path has the rule-required preparedRSA predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source constructs a KeyGenParameterSpec for the RSA configuration, but the supplied specification declares preparedRSA as a required predicate without supplying a predicate-producing rule or direct evidence that this construction establishes it. No runtime measurement covers the RSA path.

### `The parameter specification passed on the EC path has the rule-required preparedEC predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source constructs a KeyGenParameterSpec for the EC configuration, but the supplied specification does not establish that this construction produces preparedEC. The runtime measurement establishes that EC reached the governed call in one run and that the monitor observed no admitted producer; it does not establish the parameter object's source-level provenance or prove that preparedEC does not hold.

### `The generated key pair has the specification's generatedKeypair[keyPair, algorithm] assurance.` — unknown (the evidence does not decide)

Evidence IDs: SPEC-001, SRC-001, SEQ-001. The specification grants this assurance only after compliant usage. Although the Get, Init, and Gen event order and allowlisted algorithms are established, the applicable preparedRSA or preparedEC predicate is not established.

### `The RSA initialization configuration assigns a 3072-bit key size.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The Rsa enum configuration invokes setKeySize(3072) while constructing the KeyGenParameterSpec. This is a source configuration fact; it is not an integer argument bound by the specification's initialize(int) event.

### `The EC initialization configuration assigns a 256-bit key size and the secp256r1 EC parameter specification.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The Ecdsa enum configuration invokes setKeySize(256) and setAlgorithmParameterSpec(ECGenParameterSpec("secp256r1")) while constructing the KeyGenParameterSpec. These are source configuration facts; the supplied evidence does not map them to the rule-defined preparedEC predicate.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not replace the AndroidKeyStore KeyGenParameterSpec initialization with a different parameter-spec mechanism merely to satisfy an unproven CrySL producer predicate. Preserve the resolved RSA/EC selections, their configured 3072-bit/256-bit parameters, AndroidKeyStore provider use, and the generated public-key output unless the exact rule-pack producer semantics establishes a behaviorally equivalent compliant form.

- SshKey.generateKeystoreNativeKey creates a java.security.KeyPairGenerator with algorithm.algorithm and provider AndroidKeyStore, initializes it with parameterSpec, and then invokes generateKeyPair().
- The governed KeyPairGenerator specification applies to java.security.KeyPairGenerator and defines the required protocol Get → Init → Gen.
- A runtime measurement recorded EC at SshKey.kt:202 in one application run and recorded that the monitor saw no admitted producer for the tracked object.
- The runtime measurement does not establish which source expression produced parameterSpec or whether the rule-defined preparedEC predicate holds.
- The source writes the generated public key in SSH text form to publicKeyFile after generateKeyPair() returns to the method.
- The supplied evidence does not establish the rule-defined preparation predicate for either parameter-spec path.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-005, CLM-006, CLM-007, CLM-008

**Strategy:** Do not replace the AndroidKeyStore KeyGenParameterSpec initialization with a different parameter-spec mechanism merely to satisfy an unproven CrySL producer predicate. Preserve the resolved RSA/EC selections, their configured 3072-bit/256-bit parameters, AndroidKeyStore provider use, and the generated public-key output unless the exact rule-pack producer semantics establishes a behaviorally equivalent compliant form.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/KeyPairGenerator.html) — `KeyPairGenerator` supports integer-size and `AlgorithmParameterSpec` initialization; provider defaults may vary/change; explicit initialization is recommended; parameter-spec initialization has documented exception behavior.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/KeyPair.html) — `KeyPair` is a holder for public/private keys and is serializable.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/Key.html) — `Key.getEncoded()` returns a primary encoding or `null` when unsupported; documented example primary encodings include X.509 `SubjectPublicKeyInfo` and PKCS#8 `PrivateKeyInfo`.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/KeyPairGenerator.crysl) — The rule is scoped by `SPEC java.security.KeyPairGenerator`; declares the listed Get/Init/Gen event forms and ordering; constrains algorithms and key sizes; conditionally requires `prepared*` predicates for `params`; and ensures `generatedKeypair[keyPair, algorithm]`.
- [official](https://developer.android.com/reference/android/security/keystore/KeyProperties) — `KeyProperties.KEY_ALGORITHM_RSA` is `"RSA"` and `KeyProperties.KEY_ALGORITHM_EC` is `"EC"`.
- [official](https://developer.android.com/reference/android/security/KeyPairGeneratorSpec) — `KeyPairGeneratorSpec` is an `AlgorithmParameterSpec` for initializing Android Keystore key-pair generation and is deprecated in API level 23 in favor of `KeyGenParameterSpec`.
- [official](https://developer.android.com/reference/android/security/keystore/KeyGenParameterSpec) — `KeyGenParameterSpec` is the API-level-23-and-later Android Keystore specification used when initializing key generators.
- [primary](https://www.rfc-editor.org/rfc/rfc4253.html) — RFC 4253 specifies the SSH RSA public-key format identifier `ssh-rsa`.
- [primary](https://www.rfc-editor.org/rfc/rfc8332.html) — RFC 8332 specifies `rsa-sha2-256` and `rsa-sha2-512` SSH signature algorithm names and states that they use the `ssh-rsa` public-key format.
- [primary](https://www.rfc-editor.org/rfc/rfc8709.html) — RFC 8709 specifies the SSH public-key algorithm identifiers `ssh-ed25519` and `ssh-ed448`.
