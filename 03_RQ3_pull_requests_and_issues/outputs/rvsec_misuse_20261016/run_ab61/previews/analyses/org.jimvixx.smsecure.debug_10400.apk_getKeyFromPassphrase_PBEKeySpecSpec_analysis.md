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

getKeyFromPassphrase constructs PBEKeySpec with the expressly forbidden three-argument overload (C-001, SRC-001, SPEC-001). The joined SecretKeyFactory finding is also confirmed: its PBEWITHSHA1AND128BITAES-CBC-BC algorithm is outside that rule's allowlist (SRC-001, SPEC-002).

## Confirmed facts

- The reported forbidden-overload condition is established by the resolved source call and the supplied rule, independently of the reported iteration count.
- The runtime detector recorded the finding at the target location in two application runs; it did not record an argument value in the supplied measurement.
- The Java API documents the three-argument constructor; its prohibition here is a CrySL rule requirement rather than an API prohibition.
- generateMasterSecret returns null before creating keys when the initialized flag or any listed existing or partial key-material preference is present.
- The supplied test source contains compatibility and initialization assertions; no test execution result is supplied.

## Unsupported hypotheses

None reported.

## Missing evidence

- What iteration values and salt provenance occur for existing stored master secrets?
- How does the applicable rule ecosystem evaluate the String-to-char[] password provenance and speccedKey predicate?
- Which provider is selected at runtime, and what compatibility requirements apply to existing or externally consumed data?

## Predicate assessment

### `getKeyFromPassphrase uses an allowed PBEKeySpec constructor.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The imported javax.crypto.spec.PBEKeySpec is constructed with char[], byte[] and int. The rule expressly forbids that overload.

### `getKeyFromPassphrase constructs the specification with the required four arguments.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. Its only PBEKeySpec construction has three arguments and supplies no key length.

### `getKeyFromPassphrase calls clearPassword on its PBEKeySpec after construction.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The local specification is passed to generateSecret, and the method returns without calling clearPassword. The observed construction also cannot satisfy the rule's accepted four-argument protocol.

### `The iteration value supplied by newly generated iteration counts is at least 10000.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. generateIterationCount returns at least 10000, including its exception fallback. Its benchmark call uses 100000.

### `Every iteration value reaching getKeyFromPassphrase is at least 10000.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The read path retrieves the stored iteration count with a default of 100 and does not enforce the rule's floor. The effective stored values at runtime are not supplied. The rule attaches the numeric constraint to its four-argument event.

### `The salt supplied on every relevant path has randomized provenance.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. New salts are filled by SecureRandom.nextBytes, but the read path retrieves previously stored salts whose original provenance is not established.

### `The password satisfies the rule's non-String provenance constraint.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The constructor receives a char[] produced by calling toCharArray on a String parameter. The supplied rule evidence does not establish how its provenance predicate treats that conversion.

### `The password material on every relevant path is not hard-coded.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, TEST-001, SPEC-001. The target receives a String parameter, and its production callers' complete passphrase provenance is not supplied. The test source exercises literal passphrases but does not establish all production inputs.

### `The SecretKeyFactory algorithm is in the rule's explicit allowlist.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-002. The target passes PBEWITHSHA1AND128BITAES-CBC-BC, which is not one of the listed algorithm names. This is a rule-policy assessment, not a conclusion about provider support or compatibility.

### `The SecretKeyFactory is obtained before generateSecret is invoked on it.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-002. The target assigns the result of getInstance to skf and then invokes skf.generateSecret(keyspec).

### `The key specification passed to generateSecret carries speccedKey.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SPEC-002. The supplied PBEKeySpec rule produces that predicate after accepted four-argument construction; the target uses three arguments. Whether another rule can establish the predicate is not settled by the supplied rule ecosystem.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **getKeyFromPassphrase uses an allowed PBEKeySpec constructor.**
  The imported javax.crypto.spec.PBEKeySpec is constructed with char[], byte[] and int. The rule expressly forbids that overload.

- **getKeyFromPassphrase constructs the specification with the required four arguments.**
  Its only PBEKeySpec construction has three arguments and supplies no key length.

- **getKeyFromPassphrase calls clearPassword on its PBEKeySpec after construction.**
  The local specification is passed to generateSecret, and the method returns without calling clearPassword. The observed construction also cannot satisfy the rule's accepted four-argument protocol.

- **The SecretKeyFactory algorithm is in the rule's explicit allowlist.**
  The target passes PBEWITHSHA1AND128BITAES-CBC-BC, which is not one of the listed algorithm names. This is a rule-policy assessment, not a conclusion about provider support or compatibility.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Any new derivation format must preserve access to existing encrypted master secrets and provide a way to distinguish its parameters from legacy records. The supplied evidence does not establish the stored format or a migration mechanism.

- The reported forbidden-overload condition is established by the resolved source call and the supplied rule, independently of the reported iteration count.
- The runtime detector recorded the finding at the target location in two application runs; it did not record an argument value in the supplied measurement.
- generateMasterSecret returns null before creating keys when the initialized flag or any listed existing or partial key-material preference is present.
- The supplied test source contains compatibility and initialization assertions; no test execution result is supplied.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C-001, C-002, C-004, C-005

**Strategy:** Any new derivation format must preserve access to existing encrypted master secrets and provide a way to distinguish its parameters from legacy records. The supplied evidence does not establish the stored format or a migration mechanism.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/PBEKeySpec.html) — PBEKeySpec documents both constructor usages, parameter validation, password-copy handling and the class's Java version history.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/PBEKeySpec.crysl) — The rule declares PBEKeySpec, forbids the one- and three-argument constructor signatures, and separately specifies the four-argument event, constraints and clearing order.
- [primary](https://crossingtud.github.io/CryptoAnalysis/5.0.2-SNAPSHOT/error-types/) — A forbidden-method error concerns a call to an entry in a rule's FORBIDDEN section.
- [primary](https://www.rfc-editor.org/rfc/rfc8018.html) — RFC 8018 describes PBKDF2 and PBES2 parameters and recommends PBKDF2 for new applications.
- [official](https://developer.android.com/reference/javax/crypto/spec/PBEKeySpec) — Android documents the relevant constructors and clearPassword() from API level 1.
