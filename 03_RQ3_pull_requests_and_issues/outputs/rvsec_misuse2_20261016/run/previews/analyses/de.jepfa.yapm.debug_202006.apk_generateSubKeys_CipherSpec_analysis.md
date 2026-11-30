<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `generateSubKeys`

**Project:** `de.jepfa.yapm.debug_202006.apk`  
**Class:** `com.google.crypto.tink.subtle.PrfAesCmac`  
**Specification:** `CipherSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_CAUSE_ONLY_NO_SAFE_FIX`

## Interpretation

Repository behavior and a root cause were confirmed, but the detector violation itself remains unconfirmed or unknown. No safe automatic code change is authorized.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `not_confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the observed call sequence is not one CipherSpec accepts, after a creation the specification refused

## Confirmed cause

Known false-positive shape: a partial program/dependency view omits the factory, initialization, finalization, or predicate-producing code from the available call graph. Here the required preceding `Cipher.getInstance`/`Get` event may be inside `PrfAesCmac.instance()`, whose implementation is absent; consequently no source-level invalid order is established.

## Confirmed facts

- The supplied APK bytecode for `PrfAesCmac.generateSubKeys()` invokes `Cipher.init(1, keySpec)` and then `Cipher.doFinal` with a newly allocated 16-byte array on the same Cipher receiver.
- The reviewed method's visible sequence is an initialization followed by an input-taking finalization; it does not visibly contain a direct `Cipher.getInstance`, `updateAAD`, `update`, or `wrap` invocation.
- The consulted CipherSpec is scoped to `javax.crypto.Cipher` and its documented order expression requires a `Get` event before one or more `Init` events and modeled subsequent operations.
- The supplied dependency context identifies the reported class as originating from an external dependency and reports `com.google.crypto.tink:tink-android:1.8.0` as the likely transitive artifact through `androidx.security:security-crypto`.

## Unsupported hypotheses

None reported.

## Missing evidence

- Does `PrfAesCmac.instance()` invoke a modeled `Cipher.getInstance` overload and return the same object used by the visible `init` and `doFinal` calls?
- What transformation, provider, key algorithm, and any initialization parameters are used for this Cipher object?
- Which required CrySL key, parameter, randomness, and input predicates are produced for this invocation?
- Which immutable CrySL rule revision and detector trace produced the reported order finding?
- Is `com.google.crypto.tink:tink-android:1.8.0` the precise packaged artifact/version for the reported class rather than only the supplied dependency context's likely mapping?
- Is there an official Tink advisory, release note, or migration guide selecting a compatible target version or replacement?

## Predicate assessment

### `The target method contains resolved operations on a `javax.crypto.Cipher` receiver within CipherSpec's governed receiver type.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-002. The bytecode invokes `javax.crypto.Cipher.init` and `javax.crypto.Cipher.doFinal`; the consulted CrySL rule is scoped to `SPEC javax.crypto.Cipher`.

### `The Cipher receiver used for finalization is initialized before that finalization in the supplied `generateSubKeys` bytecode.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. `v0` receives the result of `PrfAesCmac.instance()`, then receives `Cipher.init(1, keySpec)`, followed by `Cipher.doFinal(byte[])` on the same register.

### `The Cipher object used by `generateSubKeys` is obtained through a modeled `Cipher.getInstance` event before its initialization.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-002. The supplied method calls `PrfAesCmac.instance()` rather than a visible `Cipher.getInstance` overload. The body and return behavior of that callee are not supplied, so its relationship to a modeled `Get` event is unresolved.

### `The complete event sequence for the Cipher object conforms to the applicable CipherSpec order expression.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-002. The local `Init` followed by input-taking `doFinal` sequence is visible, but a required preceding modeled `Get` event and any relevant interprocedural object history are not established. The exact immutable rule revision used by the detector is also unavailable.

### `The initialization mode value supplied by `generateSubKeys` is within CipherSpec's permitted `encmode` values.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-002. The bytecode passes integer constant `1` to `Cipher.init`; the consulted rule permits mode values 1, 2, 3, and 4.

### `The finalization call uses a modeled byte-array input form after initialization.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-002. The bytecode invokes `javax.crypto.Cipher.doFinal([B)[B` after `Cipher.init` on `v0`. CipherSpec models input-taking `doFinal` forms as its one-shot finalization subset.

### `The key supplied to `Cipher.init` satisfies the CrySL key-provenance predicate required for this initialization.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-002. The bytecode establishes only that `keySpec`, declared as `javax.crypto.SecretKey`, is passed to `Cipher.init`. It does not establish a producer for the rule's required generated-key or other key predicates, nor the key algorithm.

### `The Cipher transformation, key algorithm, and parameter requirements applicable to this invocation satisfy CipherSpec constraints.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-002. The target method has no visible transformation, key-algorithm, parameter, IV, or provider information. Those facts may be determined by `PrfAesCmac.instance()` or other unavailable code.

### `Any required CrySL predicate concerning the finalization input is established for the newly allocated byte array.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-002. The bytecode shows creation of a 16-byte array and its flow to `doFinal`, but does not establish the consulted rule's predicate facts for that input, including the rule's plaintext-related predicate where applicable.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not modify or force `com.google.crypto.tink:tink-android:1.8.0`. If a later review obtains an authoritative Tink advisory, release note, or fix commit for this specific defect, confirm the resolved dependency graph first; because the available context says Tink is transitive through `androidx.security:security-crypto`, any supported remediation would be an upgrade of that parent rather than a standalone transitive-version constraint.

- The supplied APK bytecode for `PrfAesCmac.generateSubKeys()` invokes `Cipher.init(1, keySpec)` and then `Cipher.doFinal` with a newly allocated 16-byte array on the same Cipher receiver.
- The reviewed method's visible sequence is an initialization followed by an input-taking finalization; it does not visibly contain a direct `Cipher.getInstance`, `updateAAD`, `update`, or `wrap` invocation.
- The consulted CipherSpec is scoped to `javax.crypto.Cipher` and its documented order expression requires a `Get` event before one or more `Init` events and modeled subsequent operations.
- The available evidence does not establish whether `PrfAesCmac.instance()` performs a modeled `Cipher.getInstance` call or returns the same Cipher object later initialized and finalized by `generateSubKeys`.
- The supplied dependency context identifies the reported class as originating from an external dependency and reports `com.google.crypto.tink:tink-android:1.8.0` as the likely transitive artifact through `androidx.security:security-crypto`.

## Forward compatibility

**Status:** `preserved`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005

**Strategy:** Do not modify or force `com.google.crypto.tink:tink-android:1.8.0`. If a later review obtains an authoritative Tink advisory, release note, or fix commit for this specific defect, confirm the resolved dependency graph first; because the available context says Tink is transitive through `androidx.security:security-crypto`, any supported remediation would be an upgrade of that parent rather than a standalone transitive-version constraint.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Cipher.html) — The documented `Cipher` contract requires appropriate initialization and operation ordering; provider defaults and implementation-specific transformation support matter; no application-level format or migration contract is defined.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Cipher.crysl) — The rule is bound by `SPEC javax.crypto.Cipher`, declares the listed API event forms, and evaluates `Get, Init+, AADUpdate*, WKB+ | (FINWOU | (Update+, DoFinal))+`.
