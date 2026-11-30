<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `<clinit>`

**Project:** `rocks.poopjournal.metadataremover_20020.apk`  
**Class:** `rocks.poopjournal.metadataremover.viewmodel.MainViewModel`  
**Specification:** `SecureRandomSpec`  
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

the constructor expects a byte array observed to come from a randomized source

## Confirmed cause

The companion-object initializer invokes java.security.SecureRandom(byte[]) with UTF-8 bytes derived from the compiled literal "75rgu86gr59ht86". That argument is not randomized material, while the governing rule requires randomized[seed] before this constructor event.

## Confirmed facts

- MainViewModel imports java.security.SecureRandom and initializes companion-object random with a one-argument constructor call whose argument is "75rgu86gr59ht86".toByteArray(Charsets.UTF_8).
- The constructor argument is byte material built from a literal compiled into the application, rather than randomized material.
- The SecureRandom CrySL specification requires randomized[seed] before its SecureRandom(byte[]) constructor event.
- The source uses random.nextInt(FILE_NAME_ALPHABET.length) while generating filenames and random.nextLong(System.currentTimeMillis()) while setting an output file's last-modified time.
- During 99 measured reporting runs, the byte-array material reaching the reported call location had one distinct fingerprint.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which provider and SecureRandom algorithm are selected at runtime is not established.
- Whether uses of MainViewModel.random outside the supplied target source reach a cryptographic or security-sensitive sink is not established.
- The CrySL specification does not define general operational rules for initially establishing or propagating randomized[...] facts; this does not affect the established literal-derived seed violation.
- The source and runtime evidence do not establish a real-world security impact beyond the unmet explicit-seed requirement.

## Predicate assessment

### `The byte-array seed passed to the one-argument SecureRandom constructor is randomized before the constructor call.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, CONST-001, SPEC-001. The constructor argument is built by converting the literal "75rgu86gr59ht86" to UTF-8 bytes. CONST-001 establishes that this material is compiled into the application and is not randomized material. The SecureRandom specification requires randomized[seed] before SecureRandom(byte[]).

### `Seed material supplied to the SecureRandom byte-array constructor is unpredictable.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, CONST-001, SPEC-001, WEB-001. The supplied seed bytes originate from a literal compiled into the application. Such compiled material is constant rather than unpredictable seed material. The documented SecureRandom contract requires caller-supplied seed material to be unpredictable.

### `The bound supplied to SecureRandom.nextInt(int) is positive when generateRandomFilename executes.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The bound is FILE_NAME_ALPHABET.length. FILE_NAME_ALPHABET is the nonempty literal "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz", so its length is positive. The Java API requires a positive nextInt(int) bound.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The byte-array seed passed to the one-argument SecureRandom constructor is randomized before the constructor call.**
  The constructor argument is built by converting the literal "75rgu86gr59ht86" to UTF-8 bytes. CONST-001 establishes that this material is compiled into the application and is not randomized material. The SecureRandom specification requires randomized[seed] before SecureRandom(byte[]).

- **Seed material supplied to the SecureRandom byte-array constructor is unpredictable.**
  The supplied seed bytes originate from a literal compiled into the application. Such compiled material is constant rather than unpredictable seed material. The documented SecureRandom contract requires caller-supplied seed material to be unpredictable.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Replace the literal-seeded SecureRandom(byte[]) construction with the no-argument SecureRandom() constructor, preserving provider-default selection while allowing the implementation to self-seed rather than permanently introducing predictable caller seed material.

- MainViewModel imports java.security.SecureRandom and initializes companion-object random with a one-argument constructor call whose argument is "75rgu86gr59ht86".toByteArray(Charsets.UTF_8).
- The constructor argument is byte material built from a literal compiled into the application, rather than randomized material.
- The SecureRandom CrySL specification requires randomized[seed] before its SecureRandom(byte[]) constructor event.
- The source uses random.nextInt(FILE_NAME_ALPHABET.length) while generating filenames and random.nextLong(System.currentTimeMillis()) while setting an output file's last-modified time.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004

**Strategy:** Replace the literal-seeded SecureRandom(byte[]) construction with the no-argument SecureRandom() constructor, preserving provider-default selection while allowing the implementation to self-seed rather than permanently introducing predictable caller seed material.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/SecureRandom.html) — `SecureRandom` is a cryptographically strong random-number-generator API; seed material must be unpredictable; unseeded PRNG instances self-seed on first `nextBytes` unless seeded first; manually supplied seed before that point must have sufficient entropy; and `getInstanceStrong()` is available since Java 8.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Provider-supported `SecureRandom` algorithm names and provider availability are relevant when selecting named algorithms; Java SE does not require a single particular default algorithm.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/serialized-form.html) — `SecureRandom` serialized form includes metadata and state-related fields, including algorithm, provider, provider implementation, state, and thread-safety metadata.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SecureRandom.crysl) — The rule declares `SPEC java.security.SecureRandom`, declares `c2: SecureRandom(seed);`, and requires `randomized[seed];`; it has no textual declaration permitting same-named methods on another API type to match.
