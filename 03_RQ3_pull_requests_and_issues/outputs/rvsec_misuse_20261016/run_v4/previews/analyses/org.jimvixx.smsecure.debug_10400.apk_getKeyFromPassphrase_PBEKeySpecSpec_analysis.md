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
- **Runtime security impact:** `confirmed`
- **Scope:** `incomplete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

PBEKeySpec(char[], byte[], int) is forbidden by the expert PBEKeySpec.crysl

## Confirmed cause

The reported getKeyFromPassphrase path constructs resolved javax.crypto.spec.PBEKeySpec(char[], byte[], int), which PBEKeySpecSpec explicitly forbids rather than accepting as its required four-argument construction. Independently, the joined SecretKeyFactory finding passes the literal PBEWITHSHA1AND128BITAES-CBC-BC to SecretKeyFactory.getInstance, which is outside that rule's explicit allowlist. [CLM-001, CLM-002, CLM-003]

## Confirmed facts

- MasterSecretUtil contains two resolved constructions of javax.crypto.spec.PBEKeySpec using the three-argument password, salt, iteration-count overload.
- The three-argument PBEKeySpec overload used by MasterSecretUtil is forbidden by PBEKeySpecSpec, whose accepted construction requires four arguments.
- MasterSecretUtil supplies the literal PBEWITHSHA1AND128BITAES-CBC-BC to SecretKeyFactory.getInstance, and that literal is outside the SecretKeyFactorySpec allowlist.
- The target derivation participates in protection of locally stored master-secret material: generated encrypted data, salt values, and iteration count are saved in SharedPreferences and later used to verify and decrypt the stored master secret.
- The supplied runtime measurement establishes that the governed PBEKeySpec location was reported during two application runs, without recording a governed-call argument value.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which provider and provider version are selected for PBEWITHSHA1AND128BITAES-CBC-BC on deployed Android devices?
- Whether all existing persisted master-secret records can be recovered after any change to constructor form, algorithm identifier, key length, salt handling, or iteration count.
- Whether the detector recognizes the SecureRandom-generated salt and its persisted/retrieved flows as satisfying randomized[salt].
- Whether any production call path supplies hard-coded passphrase material; test paths do, but supplied evidence does not characterize all production passphrase origins.
- Whether an external protocol, backup format, or interoperability requirement constrains the current derivation parameters or provider-specific algorithm name.

## Predicate assessment

### `PBEKeySpec construction uses the required four-argument constructor with password, salt, iteration count, and key length.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The two resolved PBEKeySpec constructions in MasterSecretUtil use three arguments: passphrase.toCharArray(), salt, and an iteration count. The verified PBEKeySpec rule requires the four-argument construction as its accepted construction event and identifies the three-argument overload as forbidden.

### `No PBEKeySpec construction uses a constructor forbidden by the PBEKeySpec rule.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. MasterSecretUtil invokes the resolved javax.crypto.spec.PBEKeySpec(char[], byte[], int) overload in generateIterationCount and getKeyFromPassphrase. The verified rule explicitly identifies that overload as forbidden.

### `The PBEKeySpec lifecycle follows the required accepted-construction-then-clearPassword sequence.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The accepted construction is absent because the source uses the forbidden three-argument overload, and no clearPassword() invocation occurs on either locally created PBEKeySpec instance in the supplied complete target source.

### `Each PBEKeySpec construction receives an iteration count of at least 10000.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The normal generation calculation returns at least 10000, but getMasterSecret reads passphrase_iterations with a default of 100 and forwards that value through verifyMac, getMacForPassphrase, getKeyFromPassphrase, and then the PBEKeySpec constructor. Thus a source-defined path reaching the governed construction supplies 100.

### `The password argument supplied to PBEKeySpec is not of type java.lang.String.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. Both PBEKeySpec calls pass passphrase.toCharArray(), rather than the String parameter itself. The rule's accepted-construction constraint requires that the password argument not have type java.lang.String.

### `The password material supplied to PBEKeySpec is not hard-coded.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, TEST-001, SPEC-001. The Android test invokes public MasterSecretUtil flows with string literals such as "unencrypted", "first password", and "backup password". Those flows generate or retrieve a MasterSecret through the passphrase derivation path, so hard-coded test password material can reach the PBEKeySpec construction.

### `The salt supplied to PBEKeySpec carries the rule's randomized[salt] predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source generates new salts with SecureRandom.nextBytes before creation and passphrase change, and persists salts for later retrieval. However, the verified rule states that recognition of randomized[salt] depends on detector predicate semantics not defined by the CrySL file; the supplied evidence also does not establish that every retrieved persisted salt has the required predicate provenance.

### `The SecretKeyFactory algorithm is a member of the SecretKeyFactory rule allowlist.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-002. The source supplies the literal PBEWITHSHA1AND128BITAES-CBC-BC to SecretKeyFactory.getInstance. That literal is not among the allowlisted PBKDF2WithHmacSHA* and PBEWithHmacSHA*AndAES_* values in the verified rule.

### `SecretKeyFactory acquisition precedes generateSecret on the same local factory value.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-002. In both relevant methods, the source assigns SecretKeyFactory.getInstance(...) to skf before invoking skf.generateSecret(keyspec). This matches the Get-then-Gen ordering required by the SecretKeyFactory rule.

### `The KeySpec passed to SecretKeyFactory.generateSecret carries the required speccedKey predicate.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, SPEC-002. The generated secret uses the local keyspec built immediately by the forbidden three-argument PBEKeySpec construction. The PBEKeySpec rule only ensures speccedKey after its accepted four-argument construction, and explicitly states that the forbidden three-argument constructor does not satisfy that construction event.

### `The selected SecretKeyFactory provider supports the requested algorithm and processes the supplied KeySpec successfully at runtime.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, RUN-001, SPEC-002. The source does not select a provider explicitly, and getInstance(String) and generateSecret can throw. The supplied runtime measurement establishes that the governed PBEKeySpec call was reached in two runs, but does not establish the provider selected or normal completion of SecretKeyFactory operations.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **PBEKeySpec construction uses the required four-argument constructor with password, salt, iteration count, and key length.**
  The two resolved PBEKeySpec constructions in MasterSecretUtil use three arguments: passphrase.toCharArray(), salt, and an iteration count. The verified PBEKeySpec rule requires the four-argument construction as its accepted construction event and identifies the three-argument overload as forbidden.

- **No PBEKeySpec construction uses a constructor forbidden by the PBEKeySpec rule.**
  MasterSecretUtil invokes the resolved javax.crypto.spec.PBEKeySpec(char[], byte[], int) overload in generateIterationCount and getKeyFromPassphrase. The verified rule explicitly identifies that overload as forbidden.

- **The PBEKeySpec lifecycle follows the required accepted-construction-then-clearPassword sequence.**
  The accepted construction is absent because the source uses the forbidden three-argument overload, and no clearPassword() invocation occurs on either locally created PBEKeySpec instance in the supplied complete target source.

- **Each PBEKeySpec construction receives an iteration count of at least 10000.**
  The normal generation calculation returns at least 10000, but getMasterSecret reads passphrase_iterations with a default of 100 and forwards that value through verifyMac, getMacForPassphrase, getKeyFromPassphrase, and then the PBEKeySpec constructor. Thus a source-defined path reaching the governed construction supplies 100.

- **The password material supplied to PBEKeySpec is not hard-coded.**
  The Android test invokes public MasterSecretUtil flows with string literals such as "unencrypted", "first password", and "backup password". Those flows generate or retrieve a MasterSecret through the passphrase derivation path, so hard-coded test password material can reach the PBEKeySpec construction.

- **The SecretKeyFactory algorithm is a member of the SecretKeyFactory rule allowlist.**
  The source supplies the literal PBEWITHSHA1AND128BITAES-CBC-BC to SecretKeyFactory.getInstance. That literal is not among the allowlisted PBKDF2WithHmacSHA* and PBEWithHmacSHA*AndAES_* values in the verified rule.

- **The KeySpec passed to SecretKeyFactory.generateSecret carries the required speccedKey predicate.**
  The generated secret uses the local keyspec built immediately by the forbidden three-argument PBEKeySpec construction. The PBEKeySpec rule only ensures speccedKey after its accepted four-argument construction, and explicitly states that the forbidden three-argument constructor does not satisfy that construction event.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Replace the reported derivation path with a four-argument PBEKeySpec and an allowlisted SecretKeyFactory algorithm (for example PBKDF2WithHmacSHA256), with an explicit key length appropriate for the Cipher use. Treat this as a versioned derivation-format migration: new records must persist a derivation-format/version marker together with the KDF parameters, while recovery of existing records must remain supported through a compatibility path that does not leave the reported forbidden constructor or excluded SecretKeyFactory algorithm in the patched source. The migration must enforce an iteration count of at least 10000 for newly written records and preserve the existing salt/iteration values needed to recover legacy records.

- MasterSecretUtil contains two resolved constructions of javax.crypto.spec.PBEKeySpec using the three-argument password, salt, iteration-count overload.
- The three-argument PBEKeySpec overload used by MasterSecretUtil is forbidden by PBEKeySpecSpec, whose accepted construction requires four arguments.
- MasterSecretUtil supplies the literal PBEWITHSHA1AND128BITAES-CBC-BC to SecretKeyFactory.getInstance, and that literal is outside the SecretKeyFactorySpec allowlist.
- The target derivation participates in protection of locally stored master-secret material: generated encrypted data, salt values, and iteration count are saved in SharedPreferences and later used to verify and decrypt the stored master secret.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004

**Strategy:** Replace the reported derivation path with a four-argument PBEKeySpec and an allowlisted SecretKeyFactory algorithm (for example PBKDF2WithHmacSHA256), with an explicit key length appropriate for the Cipher use. Treat this as a versioned derivation-format migration: new records must persist a derivation-format/version marker together with the KDF parameters, while recovery of existing records must remain supported through a compatibility path that does not leave the reported forbidden constructor or excluded SecretKeyFactory algorithm in the patched source. The migration must enforce an iteration count of at least 10000 for newly written records and preserve the existing salt/iteration values needed to recover legacy records.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/PBEKeySpec.html) — Documents the three-argument overload for fixed-key-size PBE ciphers and the four-argument overload for variable-key-size PBE ciphers; documents char[] password handling and clearPassword().
- [official](https://docs.oracle.com/en/java/javase/8/docs/api/javax/crypto/spec/PBEKeySpec.html) — Provides historical platform API documentation for PBEKeySpec and its constructors.
- [official](https://docs.oracle.com/en/java/javase/23/security/java-cryptography-architecture-jca-reference-guide.html) — States that the salt and iteration count used for PBE encryption are needed for decryption and that AlgorithmParameters may be encoded and retained.
- [official](https://docs.oracle.com/en/java/javase/8/docs/api/javax/crypto/SecretKeyFactory.html) — Directs users to provider documentation for supported key specifications.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/PBEKeySpec.crysl) — Contains `SPEC javax.crypto.spec.PBEKeySpec` and the verbatim clause `PBEKeySpec(char[],byte[],int) => Con;`.
