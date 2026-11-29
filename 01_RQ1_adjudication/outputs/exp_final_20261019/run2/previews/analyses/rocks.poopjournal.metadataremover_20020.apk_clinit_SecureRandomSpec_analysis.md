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

The companion-object initializer passes UTF-8 bytes derived from the literal "75rgu86gr59ht86" to the governed java.security.SecureRandom(byte[]) constructor. Those compiled constant bytes do not satisfy SecureRandomSpec's required randomized[seed] predicate.

## Confirmed facts

- MainViewModel defines companion-object property random by calling SecureRandom with a UTF-8 byte array derived from the literal "75rgu86gr59ht86".
- The seed bytes passed to the construction call are compiled constant material rather than material generated or prepared at runtime.
- SecureRandomSpec requires randomized[seed] before SecureRandom(byte[]) and ensures randomized[this] after the construction event.
- The constant seed material fails the specification's randomized[seed] requirement at this construction call.
- The runtime detector measurement observed a single byte-material fingerprint at the reported call site across 99 reporting runs.
- The random instance is used for bounded nextInt output while generating filenames.
- The specification violation does not by itself establish predictability, attacker control, a particular entropy quantity, or a security-sensitive downstream use of the seed or generated values.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which SecureRandom provider and algorithm are selected at runtime for the constructor call.
- Whether the random instance's generated values reach a cryptographic or otherwise security-sensitive artifact beyond the filename and timestamp-related uses visible in the supplied target source.
- The runtime entropy, freshness, and cryptographic strength of the selected provider implementation.

## Predicate assessment

### `The construction call targets the one-argument java.security.SecureRandom(byte[]) constructor governed by the SecureRandomSpec rule.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The target source imports java.security.SecureRandom and initializes random with SecureRandom("75rgu86gr59ht86".toByteArray(Charsets.UTF_8)). The specification defines the one-argument constructor event c2 for a byte[] seed.

### `The byte-array seed supplied to SecureRandom(byte[]) satisfies randomized[seed] before construction.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, CONST-001, SPEC-001. SecureRandomSpec requires randomized[seed] for its c2 byte-array constructor event. The supplied seed is derived directly from a string literal compiled into the application; constant material is not randomized material for this requirement.

### `The SecureRandom lifecycle begins with an Ins event before the specified nextInt(int) End event on random.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source initializes random through the one-argument SecureRandom construction call and later invokes random.nextInt(FILE_NAME_ALPHABET.length). The specification permits Ins followed by End events and recognizes nextInt(int) as an End event.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The byte-array seed supplied to SecureRandom(byte[]) satisfies randomized[seed] before construction.**
  SecureRandomSpec requires randomized[seed] for its c2 byte-array constructor event. The supplied seed is derived directly from a string literal compiled into the application; constant material is not randomized material for this requirement.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Replace the literal-seeded SecureRandom(byte[]) initialization with the rule-permitted unseeded SecureRandom() initialization, retaining the existing nextInt(int) filename-selection use. This removes the constant seed while preserving platform-selected SecureRandom negotiation and the filename format/alphabet behavior.

- MainViewModel defines companion-object property random by calling SecureRandom with a UTF-8 byte array derived from the literal "75rgu86gr59ht86".
- The seed bytes passed to the construction call are compiled constant material rather than material generated or prepared at runtime.
- SecureRandomSpec requires randomized[seed] before SecureRandom(byte[]) and ensures randomized[this] after the construction event.
- The constant seed material fails the specification's randomized[seed] requirement at this construction call.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004

**Strategy:** Replace the literal-seeded SecureRandom(byte[]) initialization with the rule-permitted unseeded SecureRandom() initialization, retaining the existing nextInt(int) filename-selection use. This removes the constant seed while preserving platform-selected SecureRandom negotiation and the filename format/alphabet behavior.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/SecureRandom.html) — `SecureRandom` is a cryptographically strong random-number-generator API; seed material must be unpredictable; unseeded PRNG instances self-seed on first `nextBytes` unless seeded first; manually supplied seed before that point must have sufficient entropy; and `getInstanceStrong()` is available since Java 8.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Provider-supported `SecureRandom` algorithm names and provider availability are relevant when selecting named algorithms; Java SE does not require a single particular default algorithm.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/serialized-form.html) — `SecureRandom` serialized form includes metadata and state-related fields, including algorithm, provider, provider implementation, state, and thread-safety metadata.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SecureRandom.crysl) — The rule declares `SPEC java.security.SecureRandom`, declares `c2: SecureRandom(seed);`, and requires `randomized[seed];`; it has no textual declaration permitting same-named methods on another API type to match.
