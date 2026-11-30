<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `<init>`

**Project:** `com.vitorpamplona.amethyst.debug_464.apk`  
**Class:** `com.vitorpamplona.quartz.utils.mac.MacInstance`  
**Specification:** `MacSpec`  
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

the key given to Mac.init was not observed coming from a key generator, a key store or a key specification

## Confirmed cause

The wrapper definitely passes caller-provided bytes through FixedKey to a resolved javax.crypto.Mac.init call, but no supplied source establishes whether those bytes satisfy generatedKey[key,_]. The joint detector messages additionally report reinitialization after completion in the same rule sequence; however, the missing key-origin cause prevents selecting a single safe remediation for the grouped finding.

## Confirmed facts

- The reviewed Android/JVM `MacInstance` implementation wraps a `javax.crypto.Mac` obtained through `Mac.getInstance(algorithm)`.
- The implementation initializes the wrapped JCA MAC with a `FixedKey` constructed from caller-provided key bytes and the algorithm string.
- The MacSpec rule governs `javax.crypto.Mac` and requires `generatedKey[key,_]` for its initialization events.
- In the measured runs, the runtime detector recorded `HmacSHA256` at the governed call location in two runs.
- The implementation delegates byte-array update, byte update, no-argument finalization, and output-buffer finalization to the wrapped JCA MAC object.

## Unsupported hypotheses

None reported.

## Missing evidence

- What concrete sources produce the constructor and public-init key byte arrays before they are wrapped in `FixedKey`?
- What is the implementation of `FixedKey`, and does it preserve the supplied byte array as the JCA key material?
- Under what conditions does a key source satisfy MacSpec's undefined abstract `generatedKey[key,_]` predicate?
- Which resolved caller paths invoke the constructor or public `init` method on the Android/JVM implementation?
- What ordered calls occur on each logical `javax.crypto.Mac` instance, especially around finalization and reinitialization?
- Can algorithm values other than the runtime-observed `HmacSHA256` reach `Mac.getInstance`?
- What output-array lengths and offsets reach `MacInstance.doFinal(output, offset)` at runtime?
- Do finalization outputs satisfy the specification's abstract `encrypted` and `macced` predicates?

## Predicate assessment

### `The platform implementation uses a resolved `javax.crypto.Mac` receiver for its factory, initialization, update, and finalization delegations.` — confirmed (the requirement holds)

Evidence IDs: SUP-001. The Android/JVM actual class imports `javax.crypto.Mac`, stores `Mac.getInstance(algorithm)` in `mac`, and delegates its methods to that property.

### `The runtime algorithm value observed at the governed call is one of the MacSpec allowlisted algorithm names.` — confirmed (the requirement holds)

Evidence IDs: RUN-001, SPEC-001. The runtime measurement recorded `HmacSHA256`, which is in the specification's explicit allowlist.

### `The algorithm value used by every execution of the platform implementation belongs to the MacSpec allowlist.` — unknown (the evidence does not decide)

Evidence IDs: SUP-001, RUN-001, SPEC-001. The implementation receives `algorithm` as a constructor parameter and passes it to `Mac.getInstance`; no source-level value restriction is supplied. RUN-001 establishes only the value observed in two runs, not all possible executions.

### `Each key supplied to a governed `Mac.init` call satisfies the MacSpec `generatedKey[key,_]` predicate.` — unknown (the evidence does not decide)

Evidence IDs: SUP-001, SPEC-001, RUN-001. The constructor passes `FixedKey(key, algorithm)` to `Mac.init`, and the public `init` method similarly wraps its caller-provided `ByteArray`. The supplied material does not establish the origins of those byte arrays or define how those origins satisfy the abstract `generatedKey` predicate. The runtime not-observed measurement does not establish a defective origin.

### `The two-argument `Mac.init(key, params)` event has a parameter value satisfying `preparedHMAC[params]` when that event occurs.` — unknown (the evidence does not decide)

Evidence IDs: SUP-001, SPEC-001. The supplied Android/JVM implementation invokes only the one-argument JCA `Mac.init` overload. It contains no two-argument JCA initialization call or parameter object flow to assess.

### `Each governed MAC lifecycle follows the MacSpec order `Get, Init, (FinalWU | (Update+, Final))+`.` — unknown (the evidence does not decide)

Evidence IDs: SUP-001, SUP-002, SPEC-001. The constructor source establishes factory acquisition followed by one-argument initialization, and the implementation exposes update, finalization, and reinitialization methods. The supplied evidence does not establish per-object call order across callers or executions. In particular, the runtime trace records method execution but not ordered receiver/object identities sufficient to establish the full rule lifecycle.

### `For each output-buffer finalization, the output array length is greater than the supplied offset.` — unknown (the evidence does not decide)

Evidence IDs: SUP-001, SPEC-001. The implementation delegates `doFinal(output, offset)` to the JCA output-buffer overload, but `output` and `offset` are caller-provided values and no values or bounds evidence is supplied.

### `Each MAC output used in the specification's finalization events satisfies the applicable abstract output predicates.` — unknown (the evidence does not decide)

Evidence IDs: SUP-001, SPEC-001. MacSpec attaches abstract `encrypted` and `macced` predicates to finalization events. The source shows delegation to `Mac.doFinal`, but neither the abstract predicate semantics nor output-use/value flows are established.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** No source-derived compatible change can be selected yet. First establish every supported origin and consumer contract for the caller-provided key bytes, including the omitted FixedKey implementation. Any eventual change must preserve interoperable MAC key material where callers require it and must handle the joint lifecycle reports consistently across the public wrapper/API surface rather than changing only the Android/JVM delegation.

- The reviewed Android/JVM `MacInstance` implementation wraps a `javax.crypto.Mac` obtained through `Mac.getInstance(algorithm)`.
- The implementation initializes the wrapped JCA MAC with a `FixedKey` constructed from caller-provided key bytes and the algorithm string.
- The MacSpec rule governs `javax.crypto.Mac` and requires `generatedKey[key,_]` for its initialization events.
- The origin of the byte arrays that reach `FixedKey` and then `Mac.init` is not established by the supplied target or platform implementation source.
- The supplied evidence does not establish that the runtime detector's not-observed report corresponds to a MacSpec violation, because it does not establish a constant or otherwise defective key-byte origin.
- The implementation delegates byte-array update, byte update, no-argument finalization, and output-buffer finalization to the wrapped JCA MAC object.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-006, CLM-007

**Strategy:** No source-derived compatible change can be selected yet. First establish every supported origin and consumer contract for the caller-provided key bytes, including the omitted FixedKey implementation. Any eventual change must preserve interoperable MAC key material where callers require it and must handle the joint lifecycle reports consistently across the public wrapper/API surface rather than changing only the Android/JVM delegation.

## External sources

- [official](https://docs.oracle.com/en/java/javase/27/docs/api/java.base/javax/crypto/Mac.html) — `Mac` computes message authentication codes; initialization is required before update/finalization; an inappropriate key can cause `InvalidKeyException`; platform-required algorithms and API version information are documented here.
- [official](https://docs.oracle.com/en/java/javase/27/security/java-cryptography-architecture-jca-reference-guide.html) — A `Mac` is initialized with a `SecretKey`; documented example sources include `KeyGenerator`, `KeyAgreement`, and `SecretKeySpec`; the guide separately documents keystore compatibility and `keytool -importkeystore` migration.
- [official](https://docs.oracle.com/en/java/javase/27/docs/api/java.base/javax/crypto/KeyGenerator.html) — Explicit `KeyGenerator` initialization is recommended because provider defaults may vary or change.
- [official](https://docs.oracle.com/en/java/javase/27/docs/api/java.base/javax/crypto/spec/SecretKeySpec.html) — `SecretKeySpec` represents raw byte-based secret keys without associated key parameters; generic construction does not validate algorithm-specific key validity.
- [official](https://docs.oracle.com/en/java/javase/27/docs/api/java.base/java/security/KeyStore.html) — `KeyStore.SecretKeyEntry` is a keystore entry that holds a `SecretKey`.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Mac.crysl) — The rule declares `SPEC javax.crypto.Mac`, enumerates the cited method event signatures, and contains the requirement `generatedKey[key,_];`.
- [official](https://docs.oracle.com/en/java/javase/24/docs/api/java.base/javax/crypto/Mac.html) — `javax.crypto.Mac` provides `getInstance(String algorithm)`, where the string identifies the requested MAC algorithm.
- [official](https://docs.oracle.com/en/java/javase/24/docs/specs/security/standard-names.html) — The Java Security Standard Algorithm Names specification includes standard MAC names such as `HmacSHA256`.
