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

- generateKeystoreNativeKey obtains a java.security.KeyPairGenerator using algorithm.algorithm and the AndroidKeyStore provider, initializes it with parameterSpec, and then invokes generateKeyPair().
- parameterSpec is built by KeyGenParameterSpec.Builder with KEYSTORE_ALIAS and PURPOSE_SIGN; the selected Algorithm configuration is applied before build().
- The source defines an RSA configuration that calls setKeySize(3072) and an ECDSA configuration that calls setKeySize(256) and setAlgorithmParameterSpec(ECGenParameterSpec("secp256r1")).
- One measured execution reached the governed call with algorithm value EC.
- The method writes the generated public key in SSH text form to publicKeyFile; the supplied source does not establish a broader persistence or interoperability contract for a changed key-generation configuration.

## Unsupported hypotheses

None reported.

## Missing evidence

- What rule, constructor contract, or other evidence establishes preparedEC[parameterSpec] or preparedRSA[parameterSpec]?
- What exact values do the Android KeyProperties RSA and EC algorithm constants supply to algorithm.algorithm on all caller paths?
- Does AndroidKeyStore on the deployed runtime accept and successfully generate keys for each requested algorithm and constructed KeyGenParameterSpec?
- Does any external persistence, SSH, or interoperability contract require compatibility with previously generated keys?

## Predicate assessment

### `The reviewed KeyPairGenerator usage performs Get before Init before Gen.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SEQ-001, SPEC-001. The source constructs the generator, enters its run block, calls initialize(parameterSpec), then calls generateKeyPair(); the observed sequence independently records Get, Init, Gen in that order.

### `The algorithm reaching the governed KeyPairGenerator call in the measured execution is permitted by the specification allowlist.` — confirmed (the requirement holds)

Evidence IDs: RUN-001, SPEC-001. The runtime measurement recorded EC at the governed call. EC is included in the specification allowlist.

### `Every reviewed caller path supplies an algorithm value permitted by the specification allowlist to KeyPairGenerator.getInstance.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-002, CALL-001, CALL-002, RUN-001, SPEC-001. The source passes algorithm.algorithm to getInstance and has RSA and ECDSA enum configurations, but the supplied evidence does not provide the Android constant values or otherwise establish the exact string passed on every possible execution. The runtime measurement establishes EC for one run only.

### `The AlgorithmParameterSpec used when the governed call uses EC satisfies preparedEC[params].` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, RUN-001, SPEC-001. The measured execution reached the governed call with EC, and source constructs and passes a KeyGenParameterSpec. However, the KeyPairGenerator specification requires preparedEC[params], while neither supplied source nor the supplied rule material establishes a predicate-producing rule or another direct basis for that formal predicate.

### `The AlgorithmParameterSpec used when the governed call uses RSA satisfies preparedRSA[params].` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, CALL-002, SPEC-001. A reviewed caller can invoke the method with Algorithm.Rsa, and the method passes a built KeyGenParameterSpec to initialize. The supplied evidence does not establish preparedRSA[params] or identify a predicate-producing rule for it.

### `The selected AndroidKeyStore provider supports the requested algorithm and supplied KeyGenParameterSpec on each execution.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-007, WEB-008. The provider name is explicitly supplied to getInstance, but provider availability, support for each requested algorithm and parameter combination, and successful generation are runtime-dependent.

### `The generated keyPair has the specification's generatedKeypair[keyPair, algorithm] assurance.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The specification grants this assurance only after compliant usage. Although the source invokes generateKeyPair and assigns its result, the applicable preparedEC/preparedRSA requirement is not established.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** No source edit can be safely selected until an authoritative producer contract or rule establishes how a KeyGenParameterSpec obtains preparedEC[params] or preparedRSA[params]. Retain the explicit Get → Init → Gen sequence and AndroidKeyStore KeyGenParameterSpec initialization when reassessing the finding.

- generateKeystoreNativeKey obtains a java.security.KeyPairGenerator using algorithm.algorithm and the AndroidKeyStore provider, initializes it with parameterSpec, and then invokes generateKeyPair().
- parameterSpec is built by KeyGenParameterSpec.Builder with KEYSTORE_ALIAS and PURPOSE_SIGN; the selected Algorithm configuration is applied before build().
- The source defines an RSA configuration that calls setKeySize(3072) and an ECDSA configuration that calls setKeySize(256) and setAlgorithmParameterSpec(ECGenParameterSpec("secp256r1")).
- One measured execution reached the governed call with algorithm value EC.
- The supplied evidence does not establish the formal preparedEC or preparedRSA predicate required by the applicable conditional CrySL requirements.
- The method writes the generated public key in SSH text form to publicKeyFile; the supplied source does not establish a broader persistence or interoperability contract for a changed key-generation configuration.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005, CLM-006

**Strategy:** No source edit can be safely selected until an authoritative producer contract or rule establishes how a KeyGenParameterSpec obtains preparedEC[params] or preparedRSA[params]. Retain the explicit Get → Init → Gen sequence and AndroidKeyStore KeyGenParameterSpec initialization when reassessing the finding.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/KeyPairGenerator.html) — Documents `KeyPairGenerator` generation and initialization semantics, recommends explicit initialization over provider defaults, and documents exceptions and required platform support.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/spec/AlgorithmParameterSpec.html) — `AlgorithmParameterSpec` is the marker interface for algorithm-specific parameter specifications.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/Key.html) — `Key.getEncoded()` supplies a primary encoding if supported; public and private keys are commonly encoded respectively as X.509 SubjectPublicKeyInfo and PKCS#8 PrivateKeyInfo.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Implementations may support additional algorithms and providers should document additional supported algorithms.
- [official](https://docs.oracle.com/pls/topic/lookup?ctx=javase25&id=security_guide_jdk_providers) — Documents provider-specific key-generation defaults/support and advises general-purpose applications not to request a specific provider unless necessary.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/KeyPairGenerator.crysl) — The source declares `SPEC java.security.KeyPairGenerator`, the `Get`, `Init`, and `Gen` event alternatives, `Get, Init, Gen` order, listed constraints, `prepared…[params]` requirements, and `generatedKeypair[keyPair, algorithm]` assurance.
- [official](https://developer.android.com/reference/java/security/KeyPairGenerator) — `getInstance(String)` selects a key-pair generator by algorithm name; provider support determines availability. `initialize(AlgorithmParameterSpec)` accepts generation parameters and can reject inappropriate parameters.
- [official](https://developer.android.com/reference/android/security/keystore/KeyGenParameterSpec) — `KeyGenParameterSpec` is used to initialize Android Keystore `KeyPairGenerator` or `KeyGenerator` instances.
- [official](https://developer.android.com/reference/android/security/keystore/KeyProperties) — `KeyProperties` defines Android Keystore algorithm-related constants.
- [official](https://developer.android.com/reference/android/security/KeyPairGeneratorSpec.Builder) — `KeyPairGeneratorSpec.Builder` is deprecated from API level 23; Android directs callers to `KeyGenParameterSpec.Builder`.
