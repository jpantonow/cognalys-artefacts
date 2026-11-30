<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `generateIterationCount`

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
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

PBEKeySpec(char[], byte[], int) is forbidden by the expert PBEKeySpec.crysl

## Confirmed cause

The reviewed class constructs javax.crypto.spec.PBEKeySpec twice with the forbidden char[], byte[], int overload, including the construction in generateIterationCount named by the finding. The governing CrySL contract explicitly forbids that overload and instead accepts the four-argument construction. [C-001; C-002]

## Confirmed facts

- MasterSecretUtil imports javax.crypto.spec.PBEKeySpec and contains two three-argument PBEKeySpec constructions: one in generateIterationCount and one in getKeyFromPassphrase.
- The verified PBEKeySpecSpec contract governs javax.crypto.spec.PBEKeySpec, accepts a four-argument construction followed by clearPassword(), and lists the three-argument char[], byte[], int constructor as forbidden.
- The PBEKeySpec construction in generateIterationCount receives the literal benchmark count 100000, which is above the contract's 10000 floor.
- The reviewed code permits a retrieved default iteration count of 100 to flow to the PBEKeySpec construction in getKeyFromPassphrase without an intervening lower-bound validation.
- The reviewed source does not invoke clearPassword() after either local PBEKeySpec construction.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the relevant CrySL analyzer revision recognizes SecureRandom.nextBytes in generateSalt as satisfying randomized[salt].
- Whether all effective passphrase origins satisfy the analyzer-specific notHardCoded predicate.
- Which provider is selected at runtime for PBEWITHSHA1AND128BITAES-CBC-BC and whether it supports the supplied PBEKeySpec usage.
- Whether persisted or restored application state can omit passphrase_iterations in deployed environments and thus exercise the default count of 100.

## Predicate assessment

### `Each PBEKeySpec construction in MasterSecretUtil uses a constructor allowed by the PBEKeySpecSpec contract.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, WEB-004. MasterSecretUtil imports javax.crypto.spec.PBEKeySpec and constructs it twice with three arguments: passphrase.toCharArray(), salt, and an int iteration count. The verified contract forbids the javax.crypto.spec.PBEKeySpec(char[], byte[], int) signature and accepts the four-argument construction instead.

### `The PBEKeySpec construction in generateIterationCount uses the required four-argument constructor with a requested key length.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The construction in generateIterationCount has three arguments, with no requested key-length argument. The contract's accepted construction event requires four arguments.

### `The benchmark iteration count passed to PBEKeySpec in generateIterationCount is at least 10000.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. generateIterationCount defines BENCHMARK_ITERATION_COUNT as 100000 and passes that value as the third constructor argument. This meets the CrySL numeric floor, although the construction still uses the forbidden three-argument overload.

### `The password argument passed to the PBEKeySpec construction in generateIterationCount has a type other than java.lang.String.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, WEB-001. The source declares passphrase as String and passes passphrase.toCharArray() to the PBEKeySpec constructor. The documented three-argument PBEKeySpec overload accepts char[] as its first parameter, rather than String.

### `The password material passed to each reviewed PBEKeySpec construction satisfies the CrySL notHardCoded predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. Both constructions derive their first argument from a String method parameter through toCharArray(), but the supplied evidence does not define the analyzer's notHardCoded predicate semantics or establish every origin of those parameters under that predicate.

### `The salt passed to the PBEKeySpec construction in generateIterationCount satisfies the CrySL randomized[salt] predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, CALL-001, CALL-002, SPEC-001. All resolved calls to generateIterationCount pass generateSalt(), and generateSalt allocates a 16-byte array and invokes SecureRandom.nextBytes on it. However, the supplied contract does not define whether or how the relevant CrySL analyzer recognizes this provenance as randomized[salt].

### `The salt passed to PBEKeySpec in generateIterationCount is non-empty on the resolved in-source call paths.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, CALL-001, CALL-002. The two resolved calls to generateIterationCount pass generateSalt(). That method creates a byte[16] before returning it, so the salt has length 16 on those paths.

### `The iteration count passed to PBEKeySpec in getKeyFromPassphrase is guaranteed by the reviewed code to be at least 10000.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. getKeyFromPassphrase passes its iterations parameter directly to the three-argument PBEKeySpec constructor without a lower-bound check. getMasterSecret obtains iterations through retrieve(context, "passphrase_iterations", 100) and forwards it through verifyMac/getMacForPassphrase and decryptWithPassphrase/getCipherFromPassphrase to getKeyFromPassphrase. The reviewed code therefore permits the value 100 to reach that constructor.

### `Each PBEKeySpec object constructed in MasterSecretUtil is subsequently cleared with clearPassword().` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, WEB-004. The two PBEKeySpec objects are local variables passed to SecretKeyFactory.generateSecret, and the complete supplied target source contains no clearPassword() invocation. The contract requires clearPassword() after the accepted construction event.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **Each PBEKeySpec construction in MasterSecretUtil uses a constructor allowed by the PBEKeySpecSpec contract.**
  MasterSecretUtil imports javax.crypto.spec.PBEKeySpec and constructs it twice with three arguments: passphrase.toCharArray(), salt, and an int iteration count. The verified contract forbids the javax.crypto.spec.PBEKeySpec(char[], byte[], int) signature and accepts the four-argument construction instead.

- **The PBEKeySpec construction in generateIterationCount uses the required four-argument constructor with a requested key length.**
  The construction in generateIterationCount has three arguments, with no requested key-length argument. The contract's accepted construction event requires four arguments.

- **The iteration count passed to PBEKeySpec in getKeyFromPassphrase is guaranteed by the reviewed code to be at least 10000.**
  getKeyFromPassphrase passes its iterations parameter directly to the three-argument PBEKeySpec constructor without a lower-bound check. getMasterSecret obtains iterations through retrieve(context, "passphrase_iterations", 100) and forwards it through verifyMac/getMacForPassphrase and decryptWithPassphrase/getCipherFromPassphrase to getKeyFromPassphrase. The reviewed code therefore permits the value 100 to reach that constructor.

- **Each PBEKeySpec object constructed in MasterSecretUtil is subsequently cleared with clearPassword().**
  The two PBEKeySpec objects are local variables passed to SecretKeyFactory.generateSecret, and the complete supplied target source contains no clearPassword() invocation. The contract requires clearPassword() after the accepted construction event.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** In MasterSecretUtil, replace both resolved forbidden three-argument javax.crypto.spec.PBEKeySpec constructions with the rule-required four-argument construction, using the 128-bit requested key length indicated by the configured PBE algorithm, and ensure each locally owned PBEKeySpec is cleared in exception-safe cleanup after generateSecret. Also address the separately established path that permits an iteration value of 100 by enforcing the 10000 minimum while preserving readability or providing an approved migration path for previously persisted values.

- MasterSecretUtil imports javax.crypto.spec.PBEKeySpec and contains two three-argument PBEKeySpec constructions: one in generateIterationCount and one in getKeyFromPassphrase.
- The verified PBEKeySpecSpec contract governs javax.crypto.spec.PBEKeySpec, accepts a four-argument construction followed by clearPassword(), and lists the three-argument char[], byte[], int constructor as forbidden.
- The reviewed code permits a retrieved default iteration count of 100 to flow to the PBEKeySpec construction in getKeyFromPassphrase without an intervening lower-bound validation.
- The reviewed source does not invoke clearPassword() after either local PBEKeySpec construction.
- The runtime cryptographic provider selected by SecretKeyFactory.getInstance and its compatibility with the supplied PBEKeySpec are not established by the supplied evidence.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C-001, C-002, C-004, C-005, C-006

**Strategy:** In MasterSecretUtil, replace both resolved forbidden three-argument javax.crypto.spec.PBEKeySpec constructions with the rule-required four-argument construction, using the 128-bit requested key length indicated by the configured PBE algorithm, and ensure each locally owned PBEKeySpec is cleared in exception-safe cleanup after generateSecret. Also address the separately established path that permits an iteration value of 100 by enforcing the 10000 minimum while preserving readability or providing an approved migration path for previously persisted values.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/PBEKeySpec.html) — Documents the three-argument constructor for fixed-key-size PBE ciphers, the four-argument constructor for variable-key-size PBE ciphers, positive-input requirements, `char[]` password rationale, and `clearPassword()` behavior.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/SecretKeyFactory.html) — Documents that applications must consult provider documentation for supported key specifications and that an inappropriate key specification can cause `InvalidKeySpecException`.
- [official](https://developer.android.com/reference/javax/crypto/spec/PBEKeySpec) — Records `PBEKeySpec` and the listed constructor overloads as added in Android API level 1.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/PBEKeySpec.crysl) — Declares `SPEC javax.crypto.spec.PBEKeySpec`, the accepted four-argument construction and `clearPassword()` events, the `Con, ClearPass` order, the separate constraints/requirements, and forbidden `PBEKeySpec(char[])` and `PBEKeySpec(char[],byte[],int)` signatures.
