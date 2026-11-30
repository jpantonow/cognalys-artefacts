<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `getParams`

**Project:** `de.jepfa.yapm.debug_202006.apk`  
**Class:** `com.google.crypto.tink.aead.internal.InsecureNonceAesGcmJce`  
**Specification:** `GCMParameterSpecSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `UNCONFIRMED_FINDING`

## Interpretation

No root cause was confirmed. This may be a false positive, but it can also mean that required runtime or source evidence is missing.

## Evidence status

- **Cause:** `unknown`
- **Detector violation:** `unknown`
- **Runtime security impact:** `not_established`
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the IV material was not observed to come from a randomized source

## Confirmed cause

No source-level cause is confirmed for the reported required_predicate: the governed constructor call is present, but the record does not establish that its IV argument lacks randomized provenance or that its eventual GCM use violates per-key IV uniqueness.

## Confirmed facts

- The shipped APK contains two private static getParams overloads: getParams([B), which delegates using offset 0 and the array length, and getParams([BII), which conditionally constructs IvParameterSpec or GCMParameterSpec.
- On its GCM branch, getParams([BII) invokes javax.crypto.spec.GCMParameterSpec.<init>(int, byte[], int, int) with tag length 128 and its three incoming byte-array/range parameters.
- The published GCMParameterSpecSpec rule is scoped to javax.crypto.spec.GCMParameterSpec constructor events and requires randomized[src] in addition to its declared constraints.
- The repository directly declares androidx.security:security-crypto version 1.1.0.
- The supplied rule does not model Cipher initialization, encryption, decryption, or IV reuse, so constructor recognition alone does not establish those operations.
- NIST permits deterministic and random-bit-generator-based GCM IV constructions, subject to its requirements; randomized source bytes are not the sole documented construction.

## Unsupported hypotheses

- The dependency analysis identifies com.google.crypto.tink:tink-android version 1.8.0 as the likely transitive dependency associated with the reported external class, reached through androidx.security:security-crypto.

## Missing evidence

- What byte-array values, offsets, and lengths reach getParams([BII) across all actual executions?
- What source provenance and evidence semantics would establish randomized[src] for the constructor's byte-array argument?
- Whether the constructed GCMParameterSpec reaches a Cipher, and if so which cipher transformation and JCA provider receive it.
- Whether IVs are unique for every GCM encryption under a given key.
- Whether com.google.crypto.tink:tink-android is the definitive owning artifact for the packaged class, rather than only the dependency graph's likely attribution.
- Which official advisory, release note, or migration guide identifies a compatible target version or replacement for the candidate Tink dependency.

## Predicate assessment

### `A recognized four-argument javax.crypto.spec.GCMParameterSpec constructor event is present in the shipped getParams([BII) method.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-003. The APK bytecode constructs javax.crypto.spec.GCMParameterSpec and invokes its (int, byte[], int, int) constructor on one branch.

### `The tag length supplied to the recognized GCMParameterSpec constructor is in the rule's allowed set {96, 104, 112, 120, 128}.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-003. The shipped constructor call supplies the constant 128, and the rule allows 128.

### `The supplied source array has length at least offset plus len at the recognized four-argument constructor call.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-003. The constructor receives the helper method's byte-array, offset, and length parameters. Their values are not established for all invocations of getParams([BII). The one-argument overload forwards offset 0 and the array length, but the supplied evidence does not establish that it is the only route to the helper.

### `The offset supplied to the recognized four-argument constructor is nonnegative.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-003. The constructor receives the helper method's offset parameter. Its runtime value is not established by the supplied bytecode.

### `The len value supplied to the recognized four-argument constructor is greater than zero.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-003. The constructor receives the helper method's len parameter. The one-argument wrapper can forward an array length of zero, and no evidence establishes a positive length for all helper invocations.

### `The byte-array source supplied to the recognized GCMParameterSpec constructor satisfies the rule's randomized[src] provenance predicate.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, SUP-001, WEB-003. The byte-array argument is a getParams parameter, not material generated within the supplied method bytecode. The supplied CrySL source does not define what provenance evidence establishes randomized[src], and no complete origin or caller evidence is supplied.

### `The recognized constructor event completes the rule's modeled constructor-event sequence.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-003. The rule models either constructor invocation as Con and orders only Con. The APK contains the four-argument constructor event.

### `The constructed GCMParameterSpec instance satisfies the rule's preparedGCM[this] postcondition.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-003. The rule ensures this postcondition only after its event and required predicates hold. The event and tag-length condition are established, but the source-randomization and runtime argument predicates are not all established.

### `IV values used for GCM encryption are unique for each encryption key.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-002. NIST identifies per-key IV uniqueness as the relevant GCM requirement, but the supplied evidence does not establish whether this returned parameter object reaches encryption, which key is used, or the IV lifecycle across encryptions.

### `The cryptographic provider used at runtime supports the constructed 128-bit tag length for the eventual cipher transformation.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-001. The parameter object is constructed with 128, but the supplied evidence does not identify the eventual cipher transformation or provider. The Java API documentation cautions that provider support can vary.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not propose an upgrade or replacement. Retain this as an unremediated third-party finding for com.google.crypto.tink:tink-android 1.8.0 only as a likely attribution, reached through the directly declared androidx.security:security-crypto 1.1.0. A dependency change would require conclusive artifact ownership plus an authoritative advisory, release note, or fix commit identifying an affected version and a compatible fixed parent/version.

- The shipped APK contains two private static getParams overloads: getParams([B), which delegates using offset 0 and the array length, and getParams([BII), which conditionally constructs IvParameterSpec or GCMParameterSpec.
- On its GCM branch, getParams([BII) invokes javax.crypto.spec.GCMParameterSpec.<init>(int, byte[], int, int) with tag length 128 and its three incoming byte-array/range parameters.
- The published GCMParameterSpecSpec rule is scoped to javax.crypto.spec.GCMParameterSpec constructor events and requires randomized[src] in addition to its declared constraints.
- The repository directly declares androidx.security:security-crypto version 1.1.0.
- The dependency analysis identifies com.google.crypto.tink:tink-android version 1.8.0 as the likely transitive dependency associated with the reported external class, reached through androidx.security:security-crypto.
- The supplied rule does not model Cipher initialization, encryption, decryption, or IV reuse, so constructor recognition alone does not establish those operations.
- NIST permits deterministic and random-bit-generator-based GCM IV constructions, subject to its requirements; randomized source bytes are not the sole documented construction.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005, CLM-006, CLM-007

**Strategy:** Do not propose an upgrade or replacement. Retain this as an unremediated third-party finding for com.google.crypto.tink:tink-android 1.8.0 only as a likely attribution, reached through the directly declared androidx.security:security-crypto 1.1.0. A dependency change would require conclusive artifact ownership plus an authoritative advisory, release note, or fix commit identifying an affected version and a compatible fixed parent/version.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/GCMParameterSpec.html) — `GCMParameterSpec` holds GCM IV and tag-length parameters; it has been available since Java 7; and its API documentation does not prescribe random IV generation or a remediation for a static-analysis provenance finding.
- [official](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf) — GCM permits both deterministic and RBG-based IV construction subject to its requirements; random material is not the sole documented IV construction.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/GCMParameterSpec.crysl) — The rule is scoped to `javax.crypto.spec.GCMParameterSpec` and recognizes only the listed two- and four-argument `GCMParameterSpec(...)` events; it requires `randomized[src]`.
