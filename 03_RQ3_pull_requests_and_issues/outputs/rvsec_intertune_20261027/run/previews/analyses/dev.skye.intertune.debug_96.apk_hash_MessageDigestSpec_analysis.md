<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `hash`

**Project:** `dev.skye.intertune.debug_96.apk`  
**Class:** `com.dd3boh.outertune.widget.WidgetStore`  
**Specification:** `MessageDigestSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `non_security`
- **Scope:** `incomplete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA-1

## Confirmed cause

WidgetStore.hash directly supplies literal "SHA-1" to java.security.MessageDigest.getInstance, while MessageDigestSpec requires SHA-256, SHA-384, or SHA-512 for the reported algorithm constraint. The resulting truncated hexadecimal digest is used in persisted artwork-file names, so changing the current derivation requires migration of existing names. [CLM-001, CLM-002, CLM-003]

## Confirmed facts

- WidgetStore.hash requests SHA-1 from java.security.MessageDigest and immediately computes a digest over id.toByteArray().
- The governed MessageDigest algorithm requirement is not met because the selected literal is SHA-1 rather than one of the specification's admitted SHA-2 literals.
- The digest output is truncated hexadecimal text used as part of persisted widget artwork file names.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether any external, backup, export, restore, packaged, reflective, or other application consumer depends on the current SHA-1-derived artwork filenames.
- Whether previously persisted artwork files under the current hash-derived names must remain reachable across application releases.
- Whether the id input has any security-sensitive provenance or whether collision resistance is required for artwork-file identification.
- Whether runtime providers and deployment configuration support a particular governed replacement algorithm; the supplied evidence does not establish the deployed provider configuration.

## Predicate assessment

### `The MessageDigest factory call is resolved to the governed type java.security.MessageDigest.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. WidgetStore imports java.security.MessageDigest and invokes MessageDigest.getInstance in hash; the reviewed source establishes the governed API use.

### `The MessageDigest factory algorithm is one of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source supplies the literal "SHA-1" to MessageDigest.getInstance, while the verified specification admits only SHA-256, SHA-384, and SHA-512. The runtime measurement also recorded SHA-1 reaching this governed call in one observed run.

### `The digest(byte[]) computation is invoked after MessageDigest acquisition.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The hash method chains MessageDigest.getInstance("SHA-1") directly to digest(id.toByteArray()). The specification permits a digest(byte[]) branch after Get without a separate update call.

### `The digest-derived value forms the names of stored artwork files.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, CALL-001, CALL-002, FLOW-001. artFile and lesserArtFile interpolate hash(id) into File names under artDir; the derived-consumer evidence classifies both resolved uses as persistence sinks.

### `No external contract relies on the digest-derived artwork file names.` — unknown (the evidence does not decide)

Evidence IDs: . The supplied source establishes local file-name construction and use, but the overall scope explicitly leaves external-contract coverage unknown. It does not settle backup, export, other-application, or other external reliance on these names.

### `The digest use serves a security-sensitive integrity, authentication, password, signature, or key-derivation purpose.` — unknown (the evidence does not decide)

Evidence IDs: . The examined evidence establishes persisted artwork file-name use, but does not establish a security-sensitive purpose for this digest.

## Migration assessment

**Usage kind:** `identifier`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Use SHA-256 for newly generated artwork-file name prefixes. Preserve SHA-1 only in an explicitly legacy-named derivation used to calculate prior filenames, and, before normal artwork-file lookup/opening, rename existing files from legacy SHA-1-derived names to their SHA-256-derived names. The migration must preserve both identified artwork filename variants and file content; it must not delete or silently abandon legacy files.

- WidgetStore.hash requests SHA-1 from java.security.MessageDigest and immediately computes a digest over id.toByteArray().
- The governed MessageDigest algorithm requirement is not met because the selected literal is SHA-1 rather than one of the specification's admitted SHA-2 literals.
- The digest output is truncated hexadecimal text used as part of persisted widget artwork file names.
- The supplied evidence does not establish whether an external consumer, backup/export representation, or other cross-release contract relies on the current artwork filenames.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-005

**Strategy:** Use SHA-256 for newly generated artwork-file name prefixes. Preserve SHA-1 only in an explicitly legacy-named derivation used to calculate prior filenames, and, before normal artwork-file lookup/opening, rename existing files from legacy SHA-1-derived names to their SHA-256-derived names. The migration must preserve both identified artwork filename variants and file content; it must not delete or silently abandon legacy files.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/MessageDigest.html) — MessageDigest computes digests; getInstance selects an algorithm/provider; update and digest implement the documented digest lifecycle; digest(byte[]) performs final update plus completion; and current Java SE documentation specifies platform-support information.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html) — SHA-1, SHA-256, SHA-384, and SHA-512 are standard MessageDigest names; standard names are case-insensitive; the listed digest lengths differ; and additional provider aliases are provider-specific.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — NIST states that federal agencies should transition from SHA-1 to SHA-2 or SHA-3 and identifies a planned SHA-1 transition completion date of December 31, 2030.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is declared for `java.security.MessageDigest`, models the stated getInstance/update/digest signatures and ordering, and contains the literal condition `algorithm in {"SHA-256", "SHA-384", "SHA-512"};`.
