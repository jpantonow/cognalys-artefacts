<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `getHashedPin`

**Project:** `org.fossify.notes_13.apk`  
**Class:** `org.fossify.commons.views.PinTab`  
**Specification:** `MessageDigestSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_FINDING_NO_SAFE_FIX`

## Interpretation

The detector violation was confirmed, but the available evidence does not support a safe automatic code change. This is not classified as a false positive.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `unknown`
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA-1

## Confirmed cause

The reviewed cached third-party org.fossify:commons:6.1.6 PinTab.getHashedPin implementation invokes java.security.MessageDigest.getInstance with the literal "SHA-1", which violates the reported MessageDigest algorithm allow-list constraint.

## Confirmed facts

- The reviewed cached org.fossify:commons:6.1.6 PinTab.getHashedPin method passes the literal "SHA-1" to java.security.MessageDigest.getInstance(String).
- The reviewed cached method performs MessageDigest.update(byte[]) with UTF-8 bytes of its pin field and then completes the digest with digest().
- The checked primary CrySL MessageDigest rule applies to java.security.MessageDigest and permits SHA-256, SHA-384, and SHA-512 as factory algorithm literals.
- The application directly declares the org.fossify:commons dependency through implementation(libs.fossify.commons), with version-catalog evidence identifying version 6.1.6.
- The cached method returns a lowercased formatted String derived from the digest byte array.
- The supplied checkout caller inventory reported no source file calling PinTab.getHashedPin, but this bounded inventory does not establish absence of callers or consumers in dependency bytecode, packaged variants, reflective paths, or external code.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the cached org.fossify:commons:6.1.6 AAR is the artifact packaged in the application variant that produced the finding.
- Whether the returned digest String is persisted, transmitted, used as a key or identifier, compared against values from another program or release, or used in a security-sensitive operation.
- Whether the detector used the checked master-branch CrySL rule revision; the reported allow-list includes unhyphenated aliases not present in the checked rule source.
- Which Android runtime and security providers are deployed, and whether they provide a candidate governed MessageDigest algorithm.
- Whether callers or consumers inside unexamined dependency bytecode, packaged artifacts, reflective paths, or external integrations impose a digest-format compatibility contract.

## Predicate assessment

### `The reviewed cached getHashedPin method invokes java.security.MessageDigest.getInstance with an algorithm permitted by the checked CrySL allow-list.` — violated (the requirement does not hold)

Evidence IDs: BYTE-001, WEB-004. The cached bytecode loads the literal "SHA-1" immediately before invoking java.security.MessageDigest.getInstance(String). The checked CrySL rule permits only the hyphenated literals SHA-256, SHA-384, and SHA-512.

### `The reviewed cached getHashedPin method follows the checked rule's modeled acquisition-update-digest order.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-004. The bytecode invokes MessageDigest.getInstance(String), stores that receiver, invokes update(byte[]) on it, then invokes digest() on the same stored receiver. This matches the Get, Update+, Digest branch of the checked rule's order expression.

### `The MessageDigest receiver used by the reviewed cached method is java.security.MessageDigest.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-004. The bytecode invocation targets java/security/MessageDigest.getInstance, java/security/MessageDigest.update, and java/security/MessageDigest.digest.

### `The algorithm requested by the reviewed cached method is available from a security provider in the deployed Android runtime.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-001. The bytecode establishes the requested literal but does not establish the deployed runtime, provider configuration, or runtime factory outcome.

### `The digest value returned by getHashedPin has no persistence, network, protocol, identity, or security consumer.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, SUP-004. The bytecode establishes only construction and return of a formatted digest string. The supplied repository inventory does not establish all consumers within the dependency or outside the examined checkout.

### `The cached org.fossify:commons:6.1.6 bytecode is the version packaged into the analyzed application variant.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, DEP-001, SUP-002. The repository declares version 6.1.6 and the cached AAR is version 6.1.6, but the bytecode evidence explicitly bounds itself as a local Gradle-cache artifact and does not establish the analyzed APK's shipped version.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** Do not change the declared org.fossify:commons version or force a replacement based solely on this finding. First obtain an authoritative upstream advisory, changelog, or fix commit establishing that org.fossify:commons 6.1.6 is affected and naming a later fixed release. Then resolve the application variant to confirm the packaged artifact, inspect the upstream implementation and its digest consumers, and—only if the conditional case-policy classification is established—upgrade the directly declared dependency to that supported release. If no such upstream release exists, an upstream-maintainer decision and source patch would be required rather than an application-side dependency change.

- The reviewed cached org.fossify:commons:6.1.6 PinTab.getHashedPin method passes the literal "SHA-1" to java.security.MessageDigest.getInstance(String).
- The checked primary CrySL MessageDigest rule applies to java.security.MessageDigest and permits SHA-256, SHA-384, and SHA-512 as factory algorithm literals.
- The application directly declares the org.fossify:commons dependency through implementation(libs.fossify.commons), with version-catalog evidence identifying version 6.1.6.
- The supplied checkout caller inventory reported no source file calling PinTab.getHashedPin, but this bounded inventory does not establish absence of callers or consumers in dependency bytecode, packaged variants, reflective paths, or external code.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-003, CLM-004, CLM-006

**Strategy:** Do not change the declared org.fossify:commons version or force a replacement based solely on this finding. First obtain an authoritative upstream advisory, changelog, or fix commit establishing that org.fossify:commons 6.1.6 is affected and naming a later fixed release. Then resolve the application variant to confirm the packaged artifact, inspect the upstream implementation and its digest consumers, and—only if the conditional case-policy classification is established—upgrade the directly declared dependency to that supported release. If no such upstream release exists, an upstream-maintainer decision and source patch would be required rather than an application-side dependency change.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` governs acquisition and use of message-digest implementations; it does not supply a persisted-format or SHA-1-to-SHA-2 migration procedure.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — SHA-1, SHA-256, SHA-384, and SHA-512 have distinct named algorithms and documented output lengths; standard names are case-insensitive.
- [official](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-131Ar2.pdf) — SHA-1 restrictions depend on use; SHA-2 functions are acceptable for the hash-function applications covered by the publication.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is declared for `java.security.MessageDigest`, matches the listed `getInstance`, `update`, and `digest` forms, and constrains `algorithm` to the three hyphenated SHA-2 names.
