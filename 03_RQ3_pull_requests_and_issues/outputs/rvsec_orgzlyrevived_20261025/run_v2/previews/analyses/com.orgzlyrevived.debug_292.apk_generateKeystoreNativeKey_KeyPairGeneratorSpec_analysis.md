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
- **Runtime security impact:** `unknown`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

no preparation of the AlgorithmParameterSpec given to KeyPairGenerator.initialize was observed

## Confirmed cause

The dynamic analysis observed this violation while the app ran: no preparation of the AlgorithmParameterSpec given to KeyPairGenerator.initialize was observed

## Confirmed facts

- generateKeystoreNativeKey invokes the resolved java.security.KeyPairGenerator factory with algorithm.algorithm and the literal provider name AndroidKeyStore.
- The target creates a KeyGenParameterSpec using KEYSTORE_ALIAS and PURPOSE_SIGN, applies the selected Algorithm configuration, and passes the built object to initialize.
- The repository's resolved callers of generateKeystoreNativeKey select its Rsa and Ecdsa enum variants.
- The Rsa configuration sets key size 3072, while the Ecdsa configuration sets key size 256 and ECGenParameterSpec("secp256r1").
- The runtime detector measured EC reaching the governed call in one reported clean-emulator run.
- The source serializes the generated public key to the SSH public-key file and marks the stored key type as KeystoreNative.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the KeyGenParameterSpec construction establishes the applicable CrySL preparedRSA or preparedEC predicate.
- Whether the supplied detector version treats key sizes configured in KeyGenParameterSpec as satisfying the rule's keysize constraints for parameter-spec initialization.
- Whether AndroidKeyStore supports the selected algorithm and complete parameter configuration on every relevant Android device and provider implementation.
- Whether generateKeyPair() successfully completes and persists a usable pair at runtime on relevant deployments.

## Predicate assessment

### `The resolved java.security.KeyPairGenerator usage follows the required Get → Init → Gen order.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SEQ-001, SPEC-001. The target method obtains a KeyPairGenerator, calls initialize(parameterSpec) inside its run block, and then calls generateKeyPair(). The resolved invocation data binds these calls to java.security.KeyPairGenerator.

### `The algorithm supplied to the governed KeyPairGenerator factory belongs to the specification allowlist.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SRC-002, CALL-001, CALL-002, SPEC-001, WEB-007. The repository callers pass the two declared Algorithm values. Their algorithm fields are sourced from KeyProperties.KEY_ALGORITHM_RSA and KeyProperties.KEY_ALGORITHM_EC, documented as RSA and EC; both are in the specification allowlist.

### `The generator is explicitly initialized with an AlgorithmParameterSpec before generateKeyPair is called.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SEQ-001, SPEC-001, WEB-010. parameterSpec is built as a KeyGenParameterSpec and passed to initialize(parameterSpec) before generateKeyPair() in the same run block.

### `Each AlgorithmParameterSpec passed to initialize meets the applicable CrySL preparedRSA or preparedEC predicate for the selected algorithm.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The specification requires preparedRSA[params] for RSA and preparedEC[params] for EC parameter-spec initialization. The source establishes construction of KeyGenParameterSpec objects, but does not establish that this construction produces either CrySL predicate. The runtime measurement establishes that EC reached the governed call in one observed run and that no admitted predicate producer was observed, but its documented limits do not establish the predicate's absence.

### `The configured key size meets the CrySL algorithm-dependent size constraint applicable to this initialization.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source configures RSA with 3072 and EC with 256. However, the supplied CrySL event declarations bind keysize on integer initialize overloads, whereas this method uses the AlgorithmParameterSpec overload. The supplied evidence does not establish whether or how the rule evaluates the KeyGenParameterSpec key-size settings as the rule's keysize binding.

### `The generated keyPair has the specification's generatedKeypair[keyPair, algorithm] assurance.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The assurance follows only after compliant usage. Although the source assigns generateKeyPair() to keyPair, the required preparation predicate is not established.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Retain the Android Keystore initialization model—constructing a KeyGenParameterSpec and passing it to KeyPairGenerator.initialize—until the exact analyzed CrySL rule-pack/version and the producer definitions for preparedRSA and preparedEC are available. If those definitions show that KeyGenParameterSpec is a valid Android-specific producer, correct the rule or its Android modeling upstream rather than changing the application's keystore configuration. Do not change algorithm, key size, provider, or parameter construction merely to manufacture an unverified CrySL predicate.

- generateKeystoreNativeKey invokes the resolved java.security.KeyPairGenerator factory with algorithm.algorithm and the literal provider name AndroidKeyStore.
- The target creates a KeyGenParameterSpec using KEYSTORE_ALIAS and PURPOSE_SIGN, applies the selected Algorithm configuration, and passes the built object to initialize.
- The source serializes the generated public key to the SSH public-key file and marks the stored key type as KeystoreNative.
- The available evidence does not establish a CrySL-recognized preparation predicate for the KeyGenParameterSpec passed to initialize.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-006, CLM-007

**Strategy:** Retain the Android Keystore initialization model—constructing a KeyGenParameterSpec and passing it to KeyPairGenerator.initialize—until the exact analyzed CrySL rule-pack/version and the producer definitions for preparedRSA and preparedEC are available. If those definitions show that KeyGenParameterSpec is a valid Android-specific producer, correct the rule or its Android modeling upstream rather than changing the application's keystore configuration. Do not change algorithm, key size, provider, or parameter construction merely to manufacture an unverified CrySL predicate.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/KeyPairGenerator.html) — Documents `KeyPairGenerator` generation and initialization semantics, recommends explicit initialization over provider defaults, and documents exceptions and required platform support.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/spec/AlgorithmParameterSpec.html) — `AlgorithmParameterSpec` is the marker interface for algorithm-specific parameter specifications.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/Key.html) — `Key.getEncoded()` supplies a primary encoding if supported; public and private keys are commonly encoded respectively as X.509 SubjectPublicKeyInfo and PKCS#8 PrivateKeyInfo.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Implementations may support additional algorithms and providers should document additional supported algorithms.
- [official](https://docs.oracle.com/pls/topic/lookup?ctx=javase25&id=security_guide_jdk_providers) — Documents provider-specific key-generation defaults/support and advises general-purpose applications not to request a specific provider unless necessary.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/KeyPairGenerator.crysl) — The source declares `SPEC java.security.KeyPairGenerator`, the `Get`, `Init`, and `Gen` event alternatives, `Get, Init, Gen` order, listed constraints, `prepared…[params]` requirements, and `generatedKeypair[keyPair, algorithm]` assurance.
- [official](https://developer.android.com/reference/android/security/keystore/KeyProperties) — `KeyProperties.KEY_ALGORITHM_RSA` is `"RSA"` and `KeyProperties.KEY_ALGORITHM_EC` is `"EC"`.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/KeyPairGenerator.html) — `KeyPairGenerator.getInstance(String)` obtains a generator for the requested algorithm and throws `NoSuchAlgorithmException` if no provider supports it.
- [official](https://developer.android.com/reference/android/security/KeyPairGeneratorSpec) — `KeyPairGeneratorSpec` is an `AlgorithmParameterSpec` for initializing Android Keystore key-pair generation and is deprecated in API level 23 in favor of `KeyGenParameterSpec`.
- [official](https://developer.android.com/reference/android/security/keystore/KeyGenParameterSpec) — `KeyGenParameterSpec` is the API-level-23-and-later Android Keystore specification used when initializing key generators.
- [primary](https://www.rfc-editor.org/rfc/rfc4253.html) — RFC 4253 specifies the SSH RSA public-key format identifier `ssh-rsa`.
- [primary](https://www.rfc-editor.org/rfc/rfc8332.html) — RFC 8332 specifies `rsa-sha2-256` and `rsa-sha2-512` SSH signature algorithm names and states that they use the `ssh-rsa` public-key format.
- [primary](https://www.rfc-editor.org/rfc/rfc8709.html) — RFC 8709 specifies the SSH public-key algorithm identifiers `ssh-ed25519` and `ssh-ed448`.
