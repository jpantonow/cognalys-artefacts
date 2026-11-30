<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `zzb`

**Project:** `com.tananaev.passportreader_22.apk`  
**Class:** `com.google.android.gms.internal.ads.zzbbe`  
**Specification:** `SecretKeySpecSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `UNCONFIRMED_FINDING`

## Interpretation

No root cause was confirmed. This may be a false positive, but it can also mean that required runtime or source evidence is missing.

## Evidence status

- **Cause:** `unknown`
- **Detector violation:** `unknown`
- **Runtime security impact:** `unknown`
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the keyMaterial given to SecretKeySpec(byte[], String) was not observed to have been prepared by a Key.getEncoded()

## Confirmed cause

No source-level cause is established: the supplied target evidence contains no zzb source or imports, so it cannot establish a governed SecretKeySpec construction or the reported key-material provenance condition.

## Confirmed facts

- SecretKeySpecSpec is declared for javax.crypto.spec.SecretKeySpec and defines c1 as a two-argument constructor event and c2 as a four-argument offset-and-length constructor event.
- The CrySL rule requires a governed construction to meet its algorithm, length, non-String key-material, and prepared-or-randomized key-material conditions.
- The supplied target-method evidence contains no source text or imports for zzb, so it does not establish the actual constructor call, arguments, or local key-material flow.
- The exact artifact ownership and resolved version for com.google.android.gms.internal.ads.zzbbe are not established by the supplied dependency evidence.
- The repository evidence records app versionCode 23 while the analyzed APK is identified with version code 22, so repository-to-APK correspondence is not established.
- The documented SecretKeySpec API accepts raw byte-array material and does not document Key.getEncoded() provenance as a constructor precondition.

## Unsupported hypotheses

None reported.

## Missing evidence

- Does zzb invoke javax.crypto.spec.SecretKeySpec, and if so, which constructor overload is invoked?
- What are the byte-array, algorithm, offset, and len values at the actual constructor call?
- How is the actual key material generated, derived, imported, or read before the constructor call?
- Which producers and propagation rules establish preparedKeyMaterial or randomized for the detector?
- Which resolved artifact and version contain com.google.android.gms.internal.ads.zzbbe?
- Does the repository revision correspond to the APK revision that produced the report?

## Predicate assessment

### `The reviewed zzb method invokes a constructor resolved to javax.crypto.spec.SecretKeySpec.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-006. The supplied target-method evidence has empty content and imports, so it does not establish any invocation or receiver type in zzb. The rule governs javax.crypto.spec.SecretKeySpec rather than a name-only occurrence.

### `The reviewed governed SecretKeySpec construction uses exactly one permitted constructor event, either the two-argument c1 event or the four-argument c2 event.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-006. The CrySL rule permits c1 or c2 as exactly one construction event, but the target source does not establish that zzb contains a governed construction or which overload it uses.

### `The keyAlgorithm argument of the reviewed governed SecretKeySpec construction is one of AES, HmacSHA256, HmacSHA384, or HmacSHA512.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-006. These are the four strings constrained by the CrySL rule. No target call or algorithm argument value is supplied.

### `The key material of the reviewed governed SecretKeySpec construction satisfies the rule's required length condition.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-006. No byte-array, offset, or len argument is available. In addition, the rule source does not state how offset and len are bound for its two-argument c1 event.

### `The key material of the reviewed governed SecretKeySpec construction is not a java.lang.String.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-006. The rule requires neverTypeOf[keyMaterial, java.lang.String], but the supplied target source does not expose the key-material expression or its type.

### `The key material of the reviewed governed SecretKeySpec construction satisfies preparedKeyMaterial[keyMaterial] or randomized[keyMaterial].` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-006. The CrySL rule requires this disjunction, but neither the target key-material flow nor definitions and propagation rules for these predicates are supplied. The rule source does not identify either predicate with Key.getEncoded().

### `The reported external class is owned by one declared and resolved Maven artifact at a known version.` — unknown (the evidence does not decide)

Evidence IDs: DEP-001, SUP-002. Artifact ownership is explicitly unresolved: candidate Firebase declarations are ambiguous, no dependency tree was available, and cached metadata paths are marked unconfirmed. The build file declares a play-services-ads alias, but the supplied evidence does not resolve that alias to a coordinate or version and does not connect it to zzbbe.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not select a dependency upgrade, replacement, or source edit. First establish the exact resolved artifact/version and obtain the corresponding zzbbe#zzb source or decompiled artifact; verify that it contains a governed javax.crypto.spec.SecretKeySpec construction and its key-material flow. Also establish that the checkout revision corresponds to the analyzed APK before considering an upstream change.

- The supplied target-method evidence contains no source text or imports for zzb, so it does not establish the actual constructor call, arguments, or local key-material flow.
- The exact artifact ownership and resolved version for com.google.android.gms.internal.ads.zzbbe are not established by the supplied dependency evidence.
- The repository evidence records app versionCode 23 while the analyzed APK is identified with version code 22, so repository-to-APK correspondence is not established.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-003, CLM-004, CLM-005

**Strategy:** Do not select a dependency upgrade, replacement, or source edit. First establish the exact resolved artifact/version and obtain the corresponding zzbbe#zzb source or decompiled artifact; verify that it contains a governed javax.crypto.spec.SecretKeySpec construction and its key-material flow. Also establish that the checkout revision corresponds to the analyzed APK before considering an upstream change.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/SecretKeySpec.html) — SecretKeySpec accepts raw secret-key material, returns RAW encoding, copies constructor input, and does not perform algorithm-specific validity checks; for the DES example it directs callers requiring such checks to DESKeySpec.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/Key.html) — `Key.getEncoded()` returns a key's primary encoding or null if unsupported; the documentation also cautions that serialized keys may contain sensitive information.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/KeyGenerator.html) — KeyGenerator documentation recommends explicit initialization rather than depending on provider-specific defaults.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/SecretKeyFactory.html) — SecretKeyFactory is the documented provider-based facility for converting between secret keys and key specifications, subject to provider support.
- [official](https://developer.android.com/reference/javax/crypto/spec/SecretKeySpec) — Both SecretKeySpec constructors are documented as available since Android API level 1.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SecretKeySpec.crysl) — The rule is declared for `javax.crypto.spec.SecretKeySpec`, matches the two listed constructor event shapes, applies the listed constraints, and requires `preparedKeyMaterial[keyMaterial] || randomized[keyMaterial]`.
