<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `generateKeystoreNativeKey`

**Project:** `com.orgzlyrevived.debug_292.apk`  
**Class:** `com.orgzly.android.git.SshKey`  
**Specification:** `KeyPairGeneratorSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_FINDING_NO_SAFE_FIX`

## Interpretation

The detector violation was confirmed, but the available evidence does not support a safe automatic code change. This is not classified as a false positive.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `unknown`
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

no preparation of the AlgorithmParameterSpec given to KeyPairGenerator.initialize was observed

## Confirmed cause

The dynamic analysis observed this violation while the app ran: no preparation of the AlgorithmParameterSpec given to KeyPairGenerator.initialize was observed

## Confirmed facts

- generateKeystoreNativeKey constructs a KeyGenParameterSpec, selects KeyPairGenerator with algorithm.algorithm and the AndroidKeyStore provider, initializes the generator with that specification, and invokes generateKeyPair().
- The resolved repository callers of generateKeystoreNativeKey select only the Rsa and Ecdsa enum cases.
- The RSA and EC enum cases use the documented Android Keystore algorithm strings RSA and EC, respectively, and those strings are included in the KeyPairGeneratorSpec algorithm allowlist.
- A runtime measurement observed EC as the value reaching the governed call at SshKey.kt:202 in one run.
- The runtime measurement does not establish the source producer of the EC parameter object or whether it satisfies preparedEC.
- The native key-generation path writes the generated public key in SSH public-key text form, and the native key-retrieval path provides a KeyPair to the application's SSH session-factory implementation.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which rule-recognized producer, if any, establishes preparedRSA for the RSA KeyGenParameterSpec?
- Which rule-recognized producer, if any, establishes preparedEC for the EC KeyGenParameterSpec?
- Does the deployed AndroidKeyStore provider accept and successfully generate keys for each concrete source configuration?
- Did generateKeyPair complete successfully and persist a key under KEYSTORE_ALIAS in the measured EC run?
- What algorithm-specific requirements, if any, does the downstream SSH connection path impose on the returned KeyPair?

## Predicate assessment

### `The key-pair generator usage follows the KeyPairGeneratorSpec Get → Init → Gen event order.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SEQ-001, SPEC-001. The reviewed method obtains a KeyPairGenerator, invokes initialize(parameterSpec) in the same run block, and then invokes generateKeyPair(). The observed source sequence also records Get, Init, and Gen in that order.

### `The generator algorithm is one of the KeyPairGeneratorSpec allowlisted algorithms.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SRC-002, CALL-001, CALL-002, SPEC-001, WEB-005. The only resolved callers select SshKey.Algorithm.Rsa or SshKey.Algorithm.Ecdsa. The enum initializes their algorithm fields from KeyProperties.KEY_ALGORITHM_RSA and KEY_ALGORITHM_EC, whose documented values are RSA and EC; both are allowed by the specification.

### `An AlgorithmParameterSpec is constructed before the generator is initialized.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, WEB-007. generateKeystoreNativeKey builds parameterSpec with KeyGenParameterSpec.Builder and passes that value to initialize(parameterSpec).

### `The AlgorithmParameterSpec supplied for RSA generation satisfies the rule-defined preparedRSA predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source constructs a KeyGenParameterSpec for the RSA enum case, but the supplied evidence does not include a predicate-producing rule or other direct evidence that this construction establishes preparedRSA for the CrySL rule.

### `The AlgorithmParameterSpec supplied for EC generation satisfies the rule-defined preparedEC predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, RUN-001, SPEC-001. The source constructs a KeyGenParameterSpec for the EC enum case. RUN-001 establishes that EC reached the governed call in one observed run, but its not-observed result does not distinguish an unrecognized or unobserved producer from a parameter object that does not satisfy preparedEC. No predicate-producing evidence is supplied.

### `The selected AndroidKeyStore provider accepts the supplied algorithm and AlgorithmParameterSpec on each executed path.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, RUN-001, WEB-001. The source explicitly selects the AndroidKeyStore provider and constructs RSA- and EC-specific parameter configurations, but provider availability and acceptance of a concrete parameter specification depend on the deployed provider and runtime. The supplied runtime measurement records EC reaching the call, not successful generation.

### `The generated keyPair has the KeyPairGeneratorSpec generatedKeypair assurance for its selected algorithm.` — unknown (the evidence does not decide)

Evidence IDs: SPEC-001, SRC-001, SEQ-001. The specification ensures this assurance only after compliant Get, Init, and Gen usage, including applicable prepared* predicates. Event order and allowed source algorithms are established, but the required preparedRSA/preparedEC predicate is not established.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not replace the AndroidKeyStore KeyGenParameterSpec flow or add a speculative preparation call. First obtain the exact CrySL rule-pack/analyzer predicate producer definition or trace that determines whether this KeyGenParameterSpec establishes preparedRSA/preparedEC; any later change must retain the existing RSA/EC AndroidKeyStore configuration and downstream SSH-key behavior.

- generateKeystoreNativeKey constructs a KeyGenParameterSpec, selects KeyPairGenerator with algorithm.algorithm and the AndroidKeyStore provider, initializes the generator with that specification, and invokes generateKeyPair().
- The resolved repository callers of generateKeystoreNativeKey select only the Rsa and Ecdsa enum cases.
- The RSA and EC enum cases use the documented Android Keystore algorithm strings RSA and EC, respectively, and those strings are included in the KeyPairGeneratorSpec algorithm allowlist.
- The native key-generation path writes the generated public key in SSH public-key text form, and the native key-retrieval path provides a KeyPair to the application's SSH session-factory implementation.
- The supplied evidence does not establish the applicable CrySL preparedRSA or preparedEC predicate for the parameter object passed to initialize.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-006, CLM-007

**Strategy:** Do not replace the AndroidKeyStore KeyGenParameterSpec flow or add a speculative preparation call. First obtain the exact CrySL rule-pack/analyzer predicate producer definition or trace that determines whether this KeyGenParameterSpec establishes preparedRSA/preparedEC; any later change must retain the existing RSA/EC AndroidKeyStore configuration and downstream SSH-key behavior.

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
