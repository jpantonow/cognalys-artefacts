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

The benchmark constructs PBEKeySpec with the expressly forbidden three-argument overload. Its jointly reported SecretKeyFactory call also uses PBEWITHSHA1AND128BITAES-CBC-BC, which is outside that rule's allowlist [C1, SRC-001, SPEC-001, SPEC-002].

## Confirmed facts

- The reported forbidden-overload finding is established by the source and the supplied CrySL rule.
- The three-argument overload is documented by the Java API; its prohibition here is a CrySL rule requirement.
- Initialization returns null before generating new material when the specified initialized or partial-key preferences exist.
- The supplied initialization tests express expectations for preserving keys and messages across repeated initialization, password change, and preference restoration; their execution results are not supplied.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which provider is selected at runtime, and what compatibility behavior does it apply to existing protected data?
- Can any rule other than the supplied four-argument PBEKeySpec event establish speccedKey for the benchmark object?
- Do production callers supply hard-coded passphrases, and do external systems depend on the derivation or stored preferences?
- What were the outcomes of the supplied tests, and do they cover existing data from deployed versions?

## Predicate assessment

### `The benchmark uses an allowed PBEKeySpec constructor.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, WEB-002. The call resolves to the three-argument javax.crypto.spec.PBEKeySpec constructor, which the supplied CrySL rule forbids.

### `The benchmark constructs the specification with four arguments and subsequently calls clearPassword() on it.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The benchmark constructs it with three arguments and contains no clearPassword() call. The required terminal event follows accepted four-argument construction.

### `The benchmark iteration-count argument is at least 10000.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The argument is BENCHMARK_ITERATION_COUNT, set to 100000. This does not make the three-argument constructor an accepted four-argument event.

### `The benchmark salt has randomized source provenance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, CALL-001, CALL-002, SPEC-001. Both supplied call sites pass a salt returned by generateSalt(), which fills a new array using SecureRandom.nextBytes(). This does not establish runtime uniqueness or entropy.

### `The benchmark password material is not represented as a String before construction.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The constructor receives a char array, but it is produced by toCharArray() from the String parameter passphrase.

### `Production benchmark passphrases are not hard-coded.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, TEST-001, SPEC-001. The method receives passphrases through parameters; the supplied source does not establish all production origins. The supplied test does pass literal test passwords.

### `The benchmark SecretKeyFactory algorithm literal belongs to the rule's allowlist.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-002. PBEWITHSHA1AND128BITAES-CBC-BC is not one of the listed literals. Provider aliases and detector normalization are separate unresolved questions.

### `The benchmark obtains its SecretKeyFactory before invoking generateSecret on that factory.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-002. The source assigns the result of getInstance to skf before calling skf.generateSecret(keyspec), on the path reaching that call.

### `The benchmark key specification carries the speccedKey predicate required by SecretKeyFactorySpec.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SPEC-002. The supplied PBEKeySpec rule produces that predicate after accepted four-argument construction, which this call does not use. The supplied evidence does not establish whether another rule can produce it.

### `The separate getKeyFromPassphrase use employs an allowed PBEKeySpec constructor.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. That method also uses the forbidden three-argument constructor; it is distinct from the reported benchmark call.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The benchmark uses an allowed PBEKeySpec constructor.**
  The call resolves to the three-argument javax.crypto.spec.PBEKeySpec constructor, which the supplied CrySL rule forbids.

- **The benchmark constructs the specification with four arguments and subsequently calls clearPassword() on it.**
  The benchmark constructs it with three arguments and contains no clearPassword() call. The required terminal event follows accepted four-argument construction.

- **The benchmark password material is not represented as a String before construction.**
  The constructor receives a char array, but it is produced by toCharArray() from the String parameter passphrase.

- **The benchmark SecretKeyFactory algorithm literal belongs to the rule's allowlist.**
  PBEWITHSHA1AND128BITAES-CBC-BC is not one of the listed literals. Provider aliases and detector normalization are separate unresolved questions.

- **The separate getKeyFromPassphrase use employs an allowed PBEKeySpec constructor.**
  That method also uses the forbidden three-argument constructor; it is distinct from the reported benchmark call.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Keep the persisted iteration-count representation and the existing production derivation unchanged. The proposed benchmark-only replacement must not make existing protected data unreadable.

- The reported forbidden-overload finding is established by the source and the supplied CrySL rule.
- Initialization returns null before generating new material when the specified initialized or partial-key preferences exist.
- The supplied initialization tests express expectations for preserving keys and messages across repeated initialization, password change, and preference restoration; their execution results are not supplied.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C1, C3, C4

**Strategy:** Keep the persisted iteration-count representation and the existing production derivation unchanged. The proposed benchmark-only replacement must not make existing protected data unreadable.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/PBEKeySpec.html) — PBEKeySpec documents both constructor usages, parameter validation, password-copy handling and the class's Java version history.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/PBEKeySpec.crysl) — The rule declares PBEKeySpec, forbids the one- and three-argument constructor signatures, and separately specifies the four-argument event, constraints and clearing order.
- [primary](https://crossingtud.github.io/CryptoAnalysis/5.0.2-SNAPSHOT/error-types/) — A forbidden-method error concerns a call to an entry in a rule's FORBIDDEN section.
- [primary](https://www.rfc-editor.org/rfc/rfc8018.html) — RFC 8018 describes PBKDF2 and PBES2 parameters and recommends PBKDF2 for new applications.
- [official](https://developer.android.com/reference/javax/crypto/spec/PBEKeySpec) — Android documents the relevant constructors and clearPassword() from API level 1.
