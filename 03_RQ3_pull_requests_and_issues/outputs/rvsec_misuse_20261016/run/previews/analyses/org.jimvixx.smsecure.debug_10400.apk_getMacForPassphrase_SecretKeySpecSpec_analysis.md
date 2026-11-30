<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `getMacForPassphrase`

**Project:** `org.jimvixx.smsecure.debug_10400.apk`  
**Class:** `org.jimvixx.smsecure.crypto.MasterSecretUtil`  
**Specification:** `SecretKeySpecSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `UNCONFIRMED_FINDING`

## Interpretation

No root cause was confirmed. This may be a false positive, but it can also mean that required runtime or source evidence is missing.

## Evidence status

- **Cause:** `unknown`
- **Detector violation:** `not_confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `complete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of AES,HMACSHA256,HMACSHA384,HMACSHA512,HMAC-SHA256,HMAC/SHA256,HMAC-SHA384,HMAC/SHA384,HMAC/SHA512,HMAC-SHA512 but found HmacSHA1

## Confirmed cause

Matched documented false-positive shape: a SecretKeySpec construction uses the standard HmacSHA1 Mac algorithm outside the rule's narrow four-value allow-list; no source-level cause exists to repair for the reported constraint.

## Confirmed facts

- `getMacForPassphrase` constructs a `javax.crypto.spec.SecretKeySpec` from `pbkdf2` and the literal algorithm string `"HmacSHA1"`.
- The verified `SecretKeySpecSpec` rule restricts `keyAlgorithm` to `AES`, `HmacSHA256`, `HmacSHA384`, or `HmacSHA512`; the target literal `HmacSHA1` is absent from that rule-defined set.
- The constructed key is used to initialize an `HmacSHA1` `Mac`, and the returned `Mac` supports both stored-MAC generation and verification flows in `MasterSecretUtil`.
- The target source establishes a Java source-level rule-constraint defect for the algorithm argument, but it does not establish that `HmacSHA1` is invalid at the `SecretKeySpec` API boundary or rejected by the runtime provider.

## Unsupported hypotheses

None reported.

## Missing evidence

- What detector semantics establish `preparedKeyMaterial` or `randomized` for the exact `pbkdf2` array?
- How does the rule evaluate `length[keyMaterial] >= offset + len` for the two-argument `c1` event, whose `offset` and `len` variables are not bound?
- Which Android runtime and JCA provider execute these code paths, and do they accept the exact configured algorithm/key combination?
- What persisted data or protocol compatibility requirements depend on retaining verification of existing `HmacSHA1` MACs?
- What are the actual runtime key-material length and provenance properties for `pbkdf2` across all callers and stored inputs?

## Predicate assessment

### `The `getMacForPassphrase` constructor invocation resolves to `javax.crypto.spec.SecretKeySpec`.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The target source imports `javax.crypto.spec.SecretKeySpec` and invokes `new SecretKeySpec(pbkdf2, "HmacSHA1")` in `getMacForPassphrase`.

### `The `getMacForPassphrase` invocation has the two-argument `SecretKeySpec(keyMaterial, keyAlgorithm)` constructor shape governed by event `c1`.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The invocation supplies `pbkdf2` and the string literal `"HmacSHA1"`, matching the two-argument constructor shape named by event `c1`.

### `The `SecretKeySpec` algorithm argument in `getMacForPassphrase` belongs to the rule's listed algorithm set `{AES, HmacSHA256, HmacSHA384, HmacSHA512}`.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The governed constructor is passed the literal `"HmacSHA1"`, while the verified rule lists only `AES`, `HmacSHA256`, `HmacSHA384`, and `HmacSHA512` for this predicate. `HmacSHA1` is not one of those listed values.

### `The `pbkdf2` constructor argument is not a `java.lang.String`.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. `pbkdf2` is declared as `byte[] pbkdf2 = key.getEncoded();` before the constructor invocation.

### `The `pbkdf2` key-material array satisfies the rule's `length[keyMaterial] >= offset + len` predicate for the two-argument constructor event.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The rule declares `offset` and `len` but does not bind them for `c1`, and the supplied specification explicitly leaves evaluation of this predicate for the two-argument form unresolved. The source also does not establish the runtime length of `pbkdf2`.

### `The `pbkdf2` key material satisfies the detector-recognized predicate `preparedKeyMaterial[keyMaterial] || randomized[keyMaterial]`.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source shows that `pbkdf2` is obtained from `key.getEncoded()`, where `key` comes from `SecretKeyFactory.generateSecret`. However, the verified rule does not define the producers or evidence semantics of `preparedKeyMaterial` or `randomized`, so this source flow cannot establish either detector predicate.

### `Each execution of `getMacForPassphrase` performs exactly one governed `SecretKeySpec` construction event before returning its `Mac`.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The method contains one unconditional `new SecretKeySpec(pbkdf2, "HmacSHA1")` invocation and no other `SecretKeySpec` construction. The rule's protocol permits one construction event using either `c1` or `c2`.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not alter the HmacSHA1 configuration for this finding. Any future algorithm migration must be separately authorized and must preserve verification of existing MAC-protected values or introduce an explicitly reviewed versioning/migration strategy.

- `getMacForPassphrase` constructs a `javax.crypto.spec.SecretKeySpec` from `pbkdf2` and the literal algorithm string `"HmacSHA1"`.
- The verified `SecretKeySpecSpec` rule restricts `keyAlgorithm` to `AES`, `HmacSHA256`, `HmacSHA384`, or `HmacSHA512`; the target literal `HmacSHA1` is absent from that rule-defined set.
- The target source establishes a Java source-level rule-constraint defect for the algorithm argument, but it does not establish that `HmacSHA1` is invalid at the `SecretKeySpec` API boundary or rejected by the runtime provider.

## Forward compatibility

**Status:** `preserved`

Claim IDs: CLM-001, CLM-002, CLM-004

**Strategy:** Do not alter the HmacSHA1 configuration for this finding. Any future algorithm migration must be separately authorized and must preserve verification of existing MAC-protected values or introduce an explicitly reviewed versioning/migration strategy.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/SecretKeySpec.html) — Oracle documents `SecretKeySpec` as a raw-key specification with two constructors, copies input bytes, does not validate algorithm-specific key suitability, and directs use of an algorithm-specific key-specification class where such validation is required.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — The Java Security Standard Algorithm Names specification lists `HmacSHA1`, `HmacSHA256`, `HmacSHA384`, and `HmacSHA512` as `Mac` names; standard names are case-insensitive; Java SE mandatory support includes `HmacSHA1` and `HmacSHA256` in the cited tables.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/serialized-form.html) — The documented serialized form for `SecretKeySpec` contains `algorithm` and `key` fields.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SecretKeySpec.crysl) — The rule specifies `javax.crypto.spec.SecretKeySpec`; matches the two listed `SecretKeySpec(...)` events; and applies its stated allow-list, length, type, and provenance predicates.
