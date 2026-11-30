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

The reported getKeyFromPassphrase method invokes javax.crypto.spec.PBEKeySpec(char[], byte[], int), an overload explicitly forbidden by the governing CrySL rule (C1, C2, C3). The same source also contains another forbidden three-argument construction and no clearPassword() lifecycle cleanup (C1, C5).

## Confirmed facts

- MasterSecretUtil imports javax.crypto.spec.PBEKeySpec and contains two invocations of its three-argument constructor.
- The three-argument PBEKeySpec(char[], byte[], int) constructor is forbidden by the verified PBEKeySpec CrySL specification, which instead defines a four-argument accepted construction event.
- getKeyFromPassphrase constructs PBEKeySpec from passphrase.toCharArray(), salt, and iterations, then passes that object to SecretKeyFactory.generateSecret and returns the resulting SecretKey.
- The supplied source establishes two direct internal callers of getKeyFromPassphrase: getCipherFromPassphrase and getMacForPassphrase.
- The complete supplied MasterSecretUtil source contains no clearPassword() invocation despite its local PBEKeySpec constructions.
- generateIterationCount returns at least 10000 on its explicit normal and caught-exception return paths.
- The source does not establish that every iteration value reaching getKeyFromPassphrase is at least 10000 because getMasterSecret retrieves passphrase_iterations with a default value of 100.
- The Java API's support for the three-argument constructor does not make that use compliant with the separate CrySL prohibition.

## Unsupported hypotheses

None reported.

## Missing evidence

- What effective SharedPreferences values of passphrase_iterations occur on deployed paths reaching getKeyFromPassphrase?
- Whether every persisted or restored encryption_salt and mac_salt value reaching the target has CrySL-recognized randomized provenance.
- Whether all upstream passphrase values satisfy CrySL's notHardCoded predicate semantics.
- Which provider services PBEWITHSHA1AND128BITAES-CBC-BC and whether it supports an alternative PBEKeySpec overload while preserving the application's derivation behavior.
- What exact detector version and predicate implementation produced the original diagnostic.

## Predicate assessment

### `No invocation of the forbidden javax.crypto.spec.PBEKeySpec(char[], byte[], int) constructor occurs in MasterSecretUtil.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. MasterSecretUtil imports javax.crypto.spec.PBEKeySpec and contains two three-argument constructions: one in generateIterationCount using BENCHMARK_ITERATION_COUNT and one in getKeyFromPassphrase using iterations. The verified CrySL specification forbids this overload.

### `The PBEKeySpec construction in getKeyFromPassphrase uses the required four-argument constructor.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source constructs PBEKeySpec with passphrase.toCharArray(), salt, and iterations: three arguments rather than the required four arguments specified by the CrySL construct4 event.

### `A clearPassword() invocation occurs on each PBEKeySpec instance after its construction in MasterSecretUtil.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The complete supplied MasterSecretUtil source contains the two local PBEKeySpec constructions but no clearPassword() invocation. In getKeyFromPassphrase, the local keyspec is passed to generateSecret and is not returned or otherwise exposed for a caller to clear.

### `The iteration count passed to the PBEKeySpec construction in getKeyFromPassphrase is at least 10000.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. getKeyFromPassphrase passes its iterations parameter directly to the three-argument constructor. Some source paths derive iterations through generateIterationCount, whose return logic has a 10000 minimum, but getMasterSecret also reads passphrase_iterations from SharedPreferences with a default of 100. The supplied evidence does not establish the effective value on every path reaching getKeyFromPassphrase.

### `The benchmark PBEKeySpec construction in generateIterationCount receives an iteration count of at least 10000.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The benchmark construction receives BENCHMARK_ITERATION_COUNT, which the source declares as 100000.

### `The password argument passed by getKeyFromPassphrase to PBEKeySpec is not a java.lang.String.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The PBEKeySpec password argument is passphrase.toCharArray(), which is a char[] conversion of the String method parameter rather than the String object itself.

### `The password material passed by getKeyFromPassphrase to PBEKeySpec is not hard-coded under the CrySL predicate semantics.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The immediate constructor argument is derived from the passphrase parameter, but the supplied evidence does not establish all upstream values or the detector's operational semantics for notHardCoded[password].

### `The salt passed by getKeyFromPassphrase to PBEKeySpec has recognized randomized provenance under the CrySL predicate semantics.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The target receives salt as a byte[] parameter. MasterSecretUtil generates some salts with SecureRandom, but it also retrieves salts from SharedPreferences, and the supplied evidence does not establish CrySL randomized[salt] recognition or provenance for every path reaching the target.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **No invocation of the forbidden javax.crypto.spec.PBEKeySpec(char[], byte[], int) constructor occurs in MasterSecretUtil.**
  MasterSecretUtil imports javax.crypto.spec.PBEKeySpec and contains two three-argument constructions: one in generateIterationCount using BENCHMARK_ITERATION_COUNT and one in getKeyFromPassphrase using iterations. The verified CrySL specification forbids this overload.

- **The PBEKeySpec construction in getKeyFromPassphrase uses the required four-argument constructor.**
  The source constructs PBEKeySpec with passphrase.toCharArray(), salt, and iterations: three arguments rather than the required four arguments specified by the CrySL construct4 event.

- **A clearPassword() invocation occurs on each PBEKeySpec instance after its construction in MasterSecretUtil.**
  The complete supplied MasterSecretUtil source contains the two local PBEKeySpec constructions but no clearPassword() invocation. In getKeyFromPassphrase, the local keyspec is passed to generateSecret and is not returned or otherwise exposed for a caller to clear.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Replace the identified forbidden three-argument PBEKeySpec constructions with the required four-argument form only after selecting an explicit key length that preserves the application's existing derivation and stored-data contract; apply that choice consistently to the reported derivation and benchmark paths. Preserve the password, salt, and iteration inputs, and clear each local PBEKeySpec in exception-safe cleanup after SecretKeyFactory.generateSecret completes or fails.

- MasterSecretUtil imports javax.crypto.spec.PBEKeySpec and contains two invocations of its three-argument constructor.
- The three-argument PBEKeySpec(char[], byte[], int) constructor is forbidden by the verified PBEKeySpec CrySL specification, which instead defines a four-argument accepted construction event.
- getKeyFromPassphrase constructs PBEKeySpec from passphrase.toCharArray(), salt, and iterations, then passes that object to SecretKeyFactory.generateSecret and returns the resulting SecretKey.
- The supplied source establishes two direct internal callers of getKeyFromPassphrase: getCipherFromPassphrase and getMacForPassphrase.
- The complete supplied MasterSecretUtil source contains no clearPassword() invocation despite its local PBEKeySpec constructions.
- The source does not establish that every iteration value reaching getKeyFromPassphrase is at least 10000 because getMasterSecret retrieves passphrase_iterations with a default value of 100.
- The Java API's support for the three-argument constructor does not make that use compliant with the separate CrySL prohibition.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C3, C4, C5, C7, C8

**Strategy:** Replace the identified forbidden three-argument PBEKeySpec constructions with the required four-argument form only after selecting an explicit key length that preserves the application's existing derivation and stored-data contract; apply that choice consistently to the reported derivation and benchmark paths. Preserve the password, salt, and iteration inputs, and clear each local PBEKeySpec in exception-safe cleanup after SecretKeyFactory.generateSecret completes or fails.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/PBEKeySpec.html) — `PBEKeySpec` governs a user-password PBE key specification; the three-argument constructor is a supported fixed-key-size PBE constructor; the four-argument constructor includes requested key length; arrays are cloned; `clearPassword()` clears the internal password; and its parameter-validity requirements are positive iteration count, non-empty salt, and positive key length for the four-argument overload.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/SecretKeyFactory.html) — Whether a key specification can be used to generate a secret key is determined by the selected `SecretKeyFactory` and provider support.
- [official](https://docs.oracle.com/javase/8/docs/api/javax/crypto/spec/PBEKeySpec.html) — Both the three- and four-argument `PBEKeySpec` constructors are documented in Java SE 8, and the class is documented since Java 1.4.
- [official](https://developer.android.com/reference/javax/crypto/spec/PBEKeySpec) — Android lists `PBEKeySpec` and both relevant constructors as added in API level 1.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/PBEKeySpec.crysl) — The rule declares `SPEC javax.crypto.spec.PBEKeySpec`, forbids `PBEKeySpec(char[],byte[],int) => Con;`, identifies the four-argument construction and `clearPassword()` events, and separately lists constraints and requirements.
