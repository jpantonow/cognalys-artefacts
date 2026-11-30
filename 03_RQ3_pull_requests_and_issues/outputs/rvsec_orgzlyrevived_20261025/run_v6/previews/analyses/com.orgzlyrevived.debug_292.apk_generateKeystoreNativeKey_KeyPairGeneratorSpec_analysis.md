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
- **Runtime security impact:** `non_security`
- **Scope:** `complete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

no preparation of the AlgorithmParameterSpec given to KeyPairGenerator.initialize was observed

## Confirmed cause

The KeyPairGeneratorSpec finding is caused by the rule's required preparedRSA/preparedEC provenance predicates not being observed for the KeyGenParameterSpec supplied to the resolved AlgorithmParameterSpec initialize call, despite the source's documented Get → Init → Gen use. Consequently, the generator rule does not establish generatedKeypair provenance, which is the cause of the joined KeyPairSpec report concerning the generated KeyPair's subsequent public-key access rather than a separate key-pair construction defect.

## Confirmed facts

- The reviewed method uses java.security.KeyPairGenerator, explicitly selecting the AndroidKeyStore provider.
- The reviewed method constructs a KeyGenParameterSpec and invokes the resolved AlgorithmParameterSpec overload of KeyPairGenerator.initialize before generateKeyPair().
- The resolved repository callers of generateKeystoreNativeKey select only the RSA and EC algorithm cases.
- The generated public key is serialized to SSH public-key text and written to the application public-key file.
- In one measured application run, EC was the value that reached the governed call at SshKey.kt:202.

## Unsupported hypotheses

None reported.

## Missing evidence

- What source, companion CrySL rule, or analyzer trace establishes preparedRSA for the RSA parameterSpec object?
- What source, companion CrySL rule, or analyzer trace establishes preparedEC for the EC parameterSpec object?
- Does AndroidKeyStore accept the constructed RSA and EC KeyGenParameterSpec values on the deployed Android/provider versions?
- Did generateKeyPair() successfully complete on the executed paths?
- Does the later KeystoreNative getKeyPair path retrieve the same key material created by a particular prior generateKeystoreNativeKey invocation?

## Predicate assessment

### `The governed java.security.KeyPairGenerator usage follows the required Get → Init → Gen event order.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source obtains a KeyPairGenerator, then invokes initialize(parameterSpec) and generateKeyPair() within the same Kotlin run block. The resolved-call evidence identifies the factory, initialization, and generation calls as java.security.KeyPairGenerator calls, and the specification requires this order.

### `The factory-selected algorithm is in the specification allowlist for every resolved caller of generateKeystoreNativeKey.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SRC-002, CALL-001, CALL-002, SPEC-001, WEB-005. The complete resolved-caller set supplies only SshKey.Algorithm.Rsa and SshKey.Algorithm.Ecdsa. Their algorithm fields are KeyProperties.KEY_ALGORITHM_RSA and KEY_ALGORITHM_EC, respectively, whose documented values are RSA and EC; both are in the specification allowlist.

### `Initialization receives an AlgorithmParameterSpec constructed for the selected native-key algorithm before key-pair generation.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The method constructs parameterSpec with KeyGenParameterSpec.Builder, applies the selected Algorithm configuration, builds it, and passes parameterSpec to the resolved KeyPairGenerator.initialize(AlgorithmParameterSpec) invocation before generateKeyPair().

### `The RSA initialization parameter satisfies the specification-required preparedRSA predicate when the RSA caller is selected.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source constructs a KeyGenParameterSpec for the RSA case and passes it to initialize, but the supplied specification states that observing parameter-spec initialization alone does not establish the rule-defined preparedRSA predicate. No supplied predicate-producing rule or analysis trace establishes that predicate for this object.

### `The EC initialization parameter satisfies the specification-required preparedEC predicate when the EC caller is selected.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source constructs a KeyGenParameterSpec with EC-specific configuration and passes it to initialize. The runtime measurement establishes that EC reached the governed call in one observed run, but neither it nor the source establishes the CrySL preparedEC predicate required by the specification.

### `The selected AndroidKeyStore provider supports each requested algorithm and constructed initialization parameter at execution.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-001. The source explicitly selects AndroidKeyStore and supplies RSA or EC configuration, but provider support and parameter acceptance depend on the deployed Android/provider runtime. No successful generation result or provider capability evidence is supplied.

### `The generated keyPair has the generatedKeypair assurance declared by the specification.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The specification declares this assurance only after compliant usage. Although the source calls generateKeyPair(), the required preparedRSA/preparedEC predicate for the applicable parameter object is not established by the supplied evidence.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Retain the documented AndroidKeyStore KeyGenParameterSpec initialization path and its RSA/EC configuration. Do not replace it with deprecated KeyPairGeneratorSpec solely to manufacture CrySL preparedRSA/preparedEC provenance; such a change is not a forward-compatible security improvement.

- The reviewed method uses java.security.KeyPairGenerator, explicitly selecting the AndroidKeyStore provider.
- The reviewed method constructs a KeyGenParameterSpec and invokes the resolved AlgorithmParameterSpec overload of KeyPairGenerator.initialize before generateKeyPair().
- The resolved repository callers of generateKeystoreNativeKey select only the RSA and EC algorithm cases.
- The generated public key is serialized to SSH public-key text and written to the application public-key file.

## Forward compatibility

**Status:** `preserved`

Claim IDs: KG-001, KG-002, KG-003, KG-004

**Strategy:** Retain the documented AndroidKeyStore KeyGenParameterSpec initialization path and its RSA/EC configuration. Do not replace it with deprecated KeyPairGeneratorSpec solely to manufacture CrySL preparedRSA/preparedEC provenance; such a change is not a forward-compatible security improvement.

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
