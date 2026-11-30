<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `getKeyFromPassphrase`

**Project:** `org.jimvixx.smsecure.debug_10400.apk`  
**Class:** `org.jimvixx.smsecure.crypto.MasterSecretUtil`  
**Specification:** `PBEKeySpecSpec`  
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

PBEKeySpec(char[], byte[], int) is forbidden by the expert PBEKeySpec.crysl

## Confirmed cause

The reported PBEKeySpec instance in getKeyFromPassphrase is constructed with the forbidden javax.crypto.spec.PBEKeySpec(char[], byte[], int) overload rather than the PBEKeySpecSpec-required four-argument construction (CLM-001, CLM-002). The joined SecretKeyFactory violation is independently caused by requesting PBEWITHSHA1AND128BITAES-CBC-BC, which is outside SecretKeyFactorySpec's explicit allowlist (CLM-006). The resulting PBEKeySpec cannot establish the speccedKey predicate required by the joined generateSecret event. Separately, the constructed PBEKeySpec is not cleared with clearPassword() after use (CLM-005).

## Confirmed facts

- The reviewed target method constructs javax.crypto.spec.PBEKeySpec with three arguments: a char[] derived from the passphrase, salt, and iterations.
- The verified PBEKeySpecSpec contract requires an accepted four-argument construction and identifies the three-argument PBEKeySpec(char[], byte[], int) constructor as forbidden.
- The iteration-producing method in the reviewed source has a 10000 minimum and is the producer used for iterations at the repository call sites reaching getKeyFromPassphrase.
- The reviewed source generates new 16-byte salt arrays with SecureRandom.nextBytes before storing and forwarding them on master-secret creation and passphrase-change paths.
- The reviewed source contains no clearPassword() invocation for the PBEKeySpec instance created in getKeyFromPassphrase.
- The reviewed SecretKeyFactory algorithm string is PBEWITHSHA1AND128BITAES-CBC-BC, which is not in the verified SecretKeyFactorySpec allowlist.
- The passphrase-derived key participates in local master-secret encryption/decryption and MAC generation/verification, with salts and iteration count stored in SharedPreferences.
- The supplied test source defines tests for preserving stored master-secret material, decryptability, and passphrase-change behavior, but does not directly invoke the private getKeyFromPassphrase method.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the actual Android/provider configuration supports PBEWITHSHA1AND128BITAES-CBC-BC and produces the expected key for the supplied PBEKeySpec.
- Whether the existing stored master-secret representation must remain compatible with data created using the current provider-specific algorithm and three-argument constructor.
- Whether SecureRandom.nextBytes through generateSalt satisfies the detector's exact randomized[salt] predicate implementation.
- Whether every upstream passphrase value is non-hard-coded under the detector's relevant data-flow semantics.
- Whether changing constructor arity, algorithm, requested key length, or derivation parameters preserves decryption and MAC verification of previously stored values.

## Predicate assessment

### `PBEKeySpec constructions governed by PBEKeySpecSpec use the required four-argument constructor.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. MasterSecretUtil constructs PBEKeySpec with passphrase.toCharArray(), salt, and iterations, which is a three-argument invocation. The verified specification requires construct4(password, salt, iterationCount, keyLength) and identifies the three-argument overload as forbidden.

### `No governed PBEKeySpec construction invokes the fixed-size three-argument constructor.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The target method invokes new PBEKeySpec(passphrase.toCharArray(), salt, iterations), and the benchmarking method in the same source invokes the same three-argument form. PBEKeySpecSpec explicitly identifies javax.crypto.spec.PBEKeySpec(char[], byte[], int) as a forbidden constructor.

### `The iteration count supplied to the reviewed PBEKeySpec construction is at least 10000.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The target receives iterations from generateIterationCount at its repository call sites. That method returns MINIMUM_ITERATION_COUNT (10000) when the scaled target is below the floor or on the handled exception path; otherwise it returns Math.min(scaledIterationTarget, BENCHMARK_ITERATION_COUNT), after excluding values below the floor.

### `The password argument passed to the reviewed PBEKeySpec constructor is not a java.lang.String.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The constructor receives passphrase.toCharArray(), while passphrase is declared as String. The passed constructor argument is therefore a char[] expression rather than a String expression.

### `The password material passed to the reviewed PBEKeySpec constructor is not hard-coded.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The constructor receives a char[] derived from a method parameter, but the supplied evidence does not fully establish all upstream passphrase origins or the detector-specific notHardCoded predicate semantics.

### `The salt passed to the reviewed PBEKeySpec constructor carries the CrySL randomized[salt] predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source's generateSalt method allocates a 16-byte array and fills it using SecureRandom.nextBytes, and the relevant generation paths pass salts returned by that method. However, the supplied specification does not define the detector's recognized producers or exact semantics for the CrySL randomized[salt] predicate.

### `The PBEKeySpec instance constructed in getKeyFromPassphrase is cleared by invoking clearPassword() after its use.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. getKeyFromPassphrase constructs a PBEKeySpec, supplies it to SecretKeyFactory.generateSecret, and returns the generated key without a clearPassword invocation. The PBEKeySpec protocol specifies clearPassword() as its terminal lifecycle event.

### `The SecretKeyFactory algorithm argument is a member of the SecretKeyFactorySpec allowlist.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-002. The source passes the concrete string PBEWITHSHA1AND128BITAES-CBC-BC to SecretKeyFactory.getInstance. That string is absent from the verified rule's explicit allowlist.

### `SecretKeyFactory acquisition occurs before generateSecret on the reviewed factory instance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-002. getKeyFromPassphrase assigns the result of SecretKeyFactory.getInstance to skf and then returns skf.generateSecret(keyspec). This matches the Get-before-Gen order required by SecretKeyFactorySpec.

### `The PBEKeySpec passed to SecretKeyFactory.generateSecret carries the required speccedKey predicate.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, SPEC-002. The exact PBEKeySpec instance passed to generateSecret is created with the forbidden three-argument constructor. PBEKeySpecSpec states that its speccedKey predicate is ensured after accepted four-argument construction, while observing the forbidden three-argument constructor does not satisfy construct4.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **PBEKeySpec constructions governed by PBEKeySpecSpec use the required four-argument constructor.**
  MasterSecretUtil constructs PBEKeySpec with passphrase.toCharArray(), salt, and iterations, which is a three-argument invocation. The verified specification requires construct4(password, salt, iterationCount, keyLength) and identifies the three-argument overload as forbidden.

- **No governed PBEKeySpec construction invokes the fixed-size three-argument constructor.**
  The target method invokes new PBEKeySpec(passphrase.toCharArray(), salt, iterations), and the benchmarking method in the same source invokes the same three-argument form. PBEKeySpecSpec explicitly identifies javax.crypto.spec.PBEKeySpec(char[], byte[], int) as a forbidden constructor.

- **The PBEKeySpec instance constructed in getKeyFromPassphrase is cleared by invoking clearPassword() after its use.**
  getKeyFromPassphrase constructs a PBEKeySpec, supplies it to SecretKeyFactory.generateSecret, and returns the generated key without a clearPassword invocation. The PBEKeySpec protocol specifies clearPassword() as its terminal lifecycle event.

- **The SecretKeyFactory algorithm argument is a member of the SecretKeyFactorySpec allowlist.**
  The source passes the concrete string PBEWITHSHA1AND128BITAES-CBC-BC to SecretKeyFactory.getInstance. That string is absent from the verified rule's explicit allowlist.

- **The PBEKeySpec passed to SecretKeyFactory.generateSecret carries the required speccedKey predicate.**
  The exact PBEKeySpec instance passed to generateSecret is created with the forbidden three-argument constructor. PBEKeySpecSpec states that its speccedKey predicate is ensured after accepted four-argument construction, while observing the forbidden three-argument constructor does not satisfy construct4.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Use a versioned persisted derivation format: retain a legacy read/verification path for records created with the existing PBEWITHSHA1AND128BITAES-CBC-BC derivation, and write new records only with an allowlisted KDF and an explicitly selected key length/key representation compatible with the Cipher and MAC consumers. The migration must not overwrite a legacy record until it has been successfully read, verified, and reprotected under the new format. Clear each newly constructed PBEKeySpec password in a finally-style cleanup after generateSecret completes.

- The reviewed target method constructs javax.crypto.spec.PBEKeySpec with three arguments: a char[] derived from the passphrase, salt, and iterations.
- The verified PBEKeySpecSpec contract requires an accepted four-argument construction and identifies the three-argument PBEKeySpec(char[], byte[], int) constructor as forbidden.
- The reviewed source contains no clearPassword() invocation for the PBEKeySpec instance created in getKeyFromPassphrase.
- The reviewed SecretKeyFactory algorithm string is PBEWITHSHA1AND128BITAES-CBC-BC, which is not in the verified SecretKeyFactorySpec allowlist.
- The passphrase-derived key participates in local master-secret encryption/decryption and MAC generation/verification, with salts and iteration count stored in SharedPreferences.
- The supplied test source defines tests for preserving stored master-secret material, decryptability, and passphrase-change behavior, but does not directly invoke the private getKeyFromPassphrase method.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-005, CLM-006, CLM-007, CLM-008

**Strategy:** Use a versioned persisted derivation format: retain a legacy read/verification path for records created with the existing PBEWITHSHA1AND128BITAES-CBC-BC derivation, and write new records only with an allowlisted KDF and an explicitly selected key length/key representation compatible with the Cipher and MAC consumers. The migration must not overwrite a legacy record until it has been successfully read, verified, and reprotected under the new format. Clear each newly constructed PBEKeySpec password in a finally-style cleanup after generateSecret completes.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/PBEKeySpec.html) — Documents the three-argument overload for fixed-key-size PBE ciphers and the four-argument overload for variable-key-size PBE ciphers; documents char[] password handling and clearPassword().
- [official](https://docs.oracle.com/en/java/javase/8/docs/api/javax/crypto/spec/PBEKeySpec.html) — Provides historical platform API documentation for PBEKeySpec and its constructors.
- [official](https://docs.oracle.com/en/java/javase/23/security/java-cryptography-architecture-jca-reference-guide.html) — States that the salt and iteration count used for PBE encryption are needed for decryption and that AlgorithmParameters may be encoded and retained.
- [official](https://docs.oracle.com/en/java/javase/8/docs/api/javax/crypto/SecretKeyFactory.html) — Directs users to provider documentation for supported key specifications.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/PBEKeySpec.crysl) — Contains `SPEC javax.crypto.spec.PBEKeySpec` and the verbatim clause `PBEKeySpec(char[],byte[],int) => Con;`.
