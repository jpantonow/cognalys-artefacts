<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `compute`

**Project:** `org.openhab.habdroid_589.apk`  
**Class:** `com.google.crypto.tink.subtle.PrfAesCmac`  
**Specification:** `CipherSpec`  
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

expecting a transformation admitted by CipherTransformationUtil (expert Cipher.crysl) but found AES/ECB/NoPadding

## Confirmed cause

No source-level cause for the reported AES/ECB/NoPadding constraint violation is established. The only observed implementation is unaligned cached Tink bytecode, and its transformation-selecting factory is absent; consequently the reported class, version, and unsafe transformation cannot be attributed to this project.

## Confirmed facts

- The supplied repository target-source entry for `compute` contains no source content, so it establishes no repository-source Cipher calls or event sequence.
- The supplied cached `com.google.crypto.tink:tink-android:1.8.0` bytecode contains `PrfAesCmac.compute(byte[], int)`, which initializes a `javax.crypto.Cipher` and invokes `Cipher.doFinal(byte[])` on it.
- The cited CrySL rule is scoped to `javax.crypto.Cipher` and its quoted AES condition permits only GCM, CTR, CTS, CFB, and OFB modes for AES transformations.
- The supplied evidence does not establish that the cached `tink-android:1.8.0` artifact is the artifact or exact version resolved by this project or packaged in the analyzed APK.
- The repository declares `androidx.security:security-crypto` with version expression `1.0.0`, while the only cached metadata path mentioning Tink was read from a different cached `security-crypto` version and is explicitly not confirmed for the declaration.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the analyzed APK contains the supplied cached `com.google.crypto.tink:tink-android:1.8.0` class implementation.
- Which direct dependency and resolved dependency path provide `PrfAesCmac` for the relevant build variant.
- Whether `PrfAesCmac.instance()` calls `Cipher.getInstance`, and the exact transformation associated with the Cipher returned to `compute`.
- Whether the actual Cipher transformation satisfies the cited CipherSpec AES mode condition.
- Which algorithm, provenance, and applicable key predicates hold for `keySpec`.
- Whether the cached artifact's Cipher call sequence has a preceding modeled `Get` event and satisfies all remaining CrySL protocol and predicate requirements.

## Predicate assessment

### `The cached `PrfAesCmac.compute(byte[], int)` implementation performs its observed `javax.crypto.Cipher.init(int, Key)` call on a `javax.crypto.Cipher` object, which is within CipherSpec's governed API type.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-004. The cached bytecode stores the `javax.crypto.Cipher` result of `instance()` in local 3 and invokes `javax.crypto.Cipher.init:(ILjava/security/Key;)V` on that local. The CrySL source is scoped to `javax.crypto.Cipher`. This establishes governed Cipher use in the cached artifact only, not that this artifact is the analyzed APK's resolved dependency.

### `The Cipher object used by the cached `compute` implementation has a modeled `Get` event before its observed initialization.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001. `compute` calls an unexamined `instance(): javax.crypto.Cipher` method, but the supplied disassembly does not include that method's implementation. Therefore the evidence does not establish a `javax.crypto.Cipher.getInstance(...)` call or its relation to the returned object.

### `The cached `compute` implementation initializes its local Cipher object before every observed `doFinal(byte[])` invocation on that same local object.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. Local 3 receives the result of `instance()`, receives `Cipher.init` at bytecode offsets 20–26, and is then the receiver of every displayed `Cipher.doFinal(byte[])` call at offsets 150–153 and 173–176. The local is not reassigned between initialization and those calls.

### `The cached Cipher initialization uses operation-mode argument integer constant `1`.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. Immediately before the `Cipher.init:(ILjava/security/Key;)V` invocation, the bytecode pushes `iconst_1` as the first argument.

### `The Cipher object initialized in cached `compute` is acquired with an AES transformation whose mode is admitted by the cited CipherSpec AES-mode condition.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-004. The cited rule admits AES only with GCM, CTR, CTS, CFB, or OFB modes. The supplied `compute` bytecode does not reveal the implementation of `instance()` or any transformation argument passed to `Cipher.getInstance`. The detector report's reported value is informational only and is not used as evidence.

### `The `keySpec` value passed to cached `compute`'s Cipher initialization satisfies the applicable CipherSpec key algorithm and origin predicates.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001. The bytecode establishes that field `keySpec` has declared type `javax.crypto.SecretKey` and is passed to `Cipher.init`, but does not establish its concrete algorithm, construction, provenance, or any predicate-producing flow.

### `The reported external class is mapped to a dependency artifact and exact resolved version for this project.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, DEP-001. The repository's declared dependency list contains no direct declaration matching the reported `com.google.crypto.tink` class. Cached metadata and bytecode identify a cached `com.google.crypto.tink:tink-android:1.8.0`, but both sources expressly state that this is not confirmed as the project's requested or resolved version, and no resolved dependency graph was supplied.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not upgrade or constrain any dependency from this finding. First establish the relevant variant's resolved dependency graph and the APK/artifact alignment for `com.google.crypto.tink.subtle.PrfAesCmac`; then inspect the resolved `instance()` factory and key construction to establish the actual transformation and applicable key predicates. A dependency change would be supportable only if an authoritative Tink advisory, release note, or fix commit identifies the resolved version as defective and a later version as fixed. If Tink is transitive, any later proposal must upgrade its resolved parent rather than force a standalone Tink version.

- The supplied repository target-source entry for `compute` contains no source content, so it establishes no repository-source Cipher calls or event sequence.
- The supplied cached `com.google.crypto.tink:tink-android:1.8.0` bytecode contains `PrfAesCmac.compute(byte[], int)`, which initializes a `javax.crypto.Cipher` and invokes `Cipher.doFinal(byte[])` on it.
- The cited CrySL rule is scoped to `javax.crypto.Cipher` and its quoted AES condition permits only GCM, CTR, CTS, CFB, and OFB modes for AES transformations.
- The supplied evidence does not establish that the cached `tink-android:1.8.0` artifact is the artifact or exact version resolved by this project or packaged in the analyzed APK.
- The repository declares `androidx.security:security-crypto` with version expression `1.0.0`, while the only cached metadata path mentioning Tink was read from a different cached `security-crypto` version and is explicitly not confirmed for the declaration.
- The reported transformation's compliance with the cited AES-mode condition is not established from non-diagnostic evidence because the factory implementation and transformation argument are absent.

## Forward compatibility

**Status:** `unknown`

Claim IDs: C-001, C-002, C-003, C-004, C-005, C-006

**Strategy:** Do not upgrade or constrain any dependency from this finding. First establish the relevant variant's resolved dependency graph and the APK/artifact alignment for `com.google.crypto.tink.subtle.PrfAesCmac`; then inspect the resolved `instance()` factory and key construction to establish the actual transformation and applicable key predicates. A dependency change would be supportable only if an authoritative Tink advisory, release note, or fix commit identifies the resolved version as defective and a later version as fixed. If Tink is transitive, any later proposal must upgrade its resolved parent rather than force a standalone Tink version.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Cipher.html) — `Cipher` is the cryptographic cipher engine; transformations identify algorithm/mode/padding; callers should fully specify components; GCM has IV, reinitialization, and AAD-order requirements; AES/ECB/NoPadding and AES/GCM/NoPadding are Java SE 25 required transformations.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — ECB has documented risks for multiple blocks; the same encryption parameters are needed for decryption; `AlgorithmParameters` can be encoded and retained; matching algorithm/key/padding-related configuration is required for a supplied Cipher used with a SealedObject.
- [official](https://docs.oracle.com/javase/8/docs/api/javax/crypto/Cipher.html) — Java SE 8 lists AES ECB transformations in its required standard transformations table but does not list AES-GCM there.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Cipher.crysl) — The file declares `SPEC javax.crypto.Cipher`, declares `getInstance` event forms for one and two arguments, and applies the quoted AES mode condition that excludes ECB.
