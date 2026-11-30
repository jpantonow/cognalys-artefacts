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

The static initializer invokes the governed SecureRandom(byte[]) constructor with UTF-8 bytes derived exclusively from the fixed literal "75rgu86gr59ht86". That seed is not randomized or unpredictable, violating c2's required randomized[seed] predicate; the official SecureRandom contract independently requires caller-supplied seed material to be unpredictable.

## Confirmed facts

- MainViewModel imports java.security.SecureRandom and initializes its companion-object random property with a one-argument SecureRandom call whose argument is UTF-8 bytes of a string literal.
- The source-level seed argument is derived from the fixed literal "75rgu86gr59ht86" and not from a source-visible random-producing expression.
- The SecureRandom CrySL specification requires randomized[seed] before its SecureRandom(byte[]) c2 event and ensures randomized[this] after an Ins event.
- The supplied specification does not define how randomized facts are initially established or propagated outside the rule.
- The constructed random property is used for nextInt(FILE_NAME_ALPHABET.length) while generating a filename and is also supplied to an imported nextLong extension for a file modification-time value.
- Official Java API documentation requires caller-supplied SecureRandom seed material to be unpredictable.

## Unsupported hypotheses

None reported.

## Missing evidence

- What source or propagation model the applicable CrySL analysis uses to establish randomized[seed].
- Whether the unresolved imported nextLong extension invokes a rule-governed SecureRandom operation and, if so, which overload.
- Which SecureRandom provider and implementation are selected at runtime.
- Whether the filename and timestamp uses require any particular unpredictability, uniqueness, compatibility, or cryptographic-security property beyond the supplied specification.

## Predicate assessment

### `The byte-array argument supplied to the SecureRandom(byte[]) construction satisfies the CrySL randomized[seed] predicate before construction.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source establishes that the argument is obtained by converting the hard-coded string literal "75rgu86gr59ht86" to UTF-8 bytes. The supplied CrySL specification requires randomized[seed] for the one-argument constructor, but does not define how that predicate originates or propagates. The supplied evidence therefore does not establish whether the rule-specific predicate holds.

### `Seed material supplied to SecureRandom(byte[]) is unpredictable.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, WEB-001. The source passes UTF-8 bytes derived exclusively from a fixed string literal to the constructor. Official API documentation requires caller-supplied seed material to be unpredictable. A fixed application-source literal does not meet that requirement.

### `The explicit construction at the reported location resolves to the one-argument java.security.SecureRandom(byte[]) constructor governed by the specification.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The target imports java.security.SecureRandom and initializes the companion-object random property with SecureRandom("75rgu86gr59ht86".toByteArray(Charsets.UTF_8)). The specification defines c2 as the one-argument SecureRandom(byte[]) constructor event.

### `The bound passed to SecureRandom.nextInt(int) is positive.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The nextInt argument is FILE_NAME_ALPHABET.length, where FILE_NAME_ALPHABET is a nonempty literal containing alphanumeric characters. The Java API requires a positive nextInt(int) bound.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **Seed material supplied to SecureRandom(byte[]) is unpredictable.**
  The source passes UTF-8 bytes derived exclusively from a fixed string literal to the constructor. Official API documentation requires caller-supplied seed material to be unpredictable. A fixed application-source literal does not meet that requirement.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Replace the explicit literal-derived seed initialization with the rule-supported automatically seeded SecureRandom initialization. This removes the deterministic caller-supplied seed while preserving the existing SecureRandom receiver, filename alphabet, bounded nextInt-based filename generation, and callers of the shared random property.

- MainViewModel imports java.security.SecureRandom and initializes its companion-object random property with a one-argument SecureRandom call whose argument is UTF-8 bytes of a string literal.
- The source-level seed argument is derived from the fixed literal "75rgu86gr59ht86" and not from a source-visible random-producing expression.
- The SecureRandom CrySL specification requires randomized[seed] before its SecureRandom(byte[]) c2 event and ensures randomized[this] after an Ins event.
- Official Java API documentation requires caller-supplied SecureRandom seed material to be unpredictable.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-006

**Strategy:** Replace the explicit literal-derived seed initialization with the rule-supported automatically seeded SecureRandom initialization. This removes the deterministic caller-supplied seed while preserving the existing SecureRandom receiver, filename alphabet, bounded nextInt-based filename generation, and callers of the shared random property.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/SecureRandom.html) — Documents `SecureRandom` as a cryptographically strong RNG; requires caller-supplied seed material to be unpredictable; describes automatic seeding, seed supplementation, factory methods, and API availability.
- [official](https://developer.android.com/reference/java/security/SecureRandom) — Documents basic constructors, `getInstance` overloads, and `nextBytes` from API level 1; `getInstanceStrong` from API 26; and `reseed`/parameterized APIs from API 35.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SecureRandom.crysl) — Scopes the rule to `java.security.SecureRandom`; declares the constructor, factory, seed, and random-output events; requires `randomized[seed]` and `randomized[lSeed]`; and constrains the listed algorithm names.
