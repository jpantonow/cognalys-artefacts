<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `getMacBody`

**Project:** `org.jimvixx.smsecure.debug_10400.apk`  
**Class:** `org.jimvixx.smsecure.crypto.MasterCipher`  
**Specification:** `MacSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_CAUSE_ONLY_NO_SAFE_FIX`

## Interpretation

Repository behavior and a root cause were confirmed, but the detector violation itself remains unconfirmed or unknown. No safe automatic code change is authorized.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `not_confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `complete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the observed call sequence is not one MacSpec accepts, after a creation the specification refused

## Confirmed cause

Matched documented false-positive shape: a protocol report at a wrapper/interprocedural lifecycle boundary. `getMac` initializes and returns the `Mac` instance that the direct caller passes to `getMacBody`, whose `doFinal(byte[])` is the rule's permitted FinalWU event after Init.

## Confirmed facts

- `getMacBody` invokes `hmac.doFinal(encryptedBody)` on a `javax.crypto.Mac` parameter and returns an array containing `encryptedBody` followed by the resulting `mac` bytes.
- On the direct `encryptBytes` path, the `Mac` passed to `getMacBody` is initialized by `getMac` before `getMacBody` is called.
- The class creates its shared `Mac` field with the literal algorithm value `HmacSHA1`, which is not among the exact algorithm values permitted by the verified MacSpec rule.
- The verified MacSpec protocol requires `Get, Init, (FinalWU | (Update+, Final))+`, and its f2 event is the one-argument `doFinal(input)` form.
- The source does not establish the rule-specific `generatedKey` or `encrypted` abstract predicates because the supplied specification does not define their operational meaning or propagation rules.

## Unsupported hypotheses

None reported.

## Missing evidence

- How many times a given `MasterCipher` instance is used at runtime, and whether its shared `hmac` field has prior or interleaved `init`, `update`, or `doFinal` events before a target invocation.
- Whether the detector defines the repeated initialization of a reused, post-`doFinal` `Mac` instance as conforming to its exact order expression.
- What provenance is required to satisfy the rule-specific `generatedKey[key,_]` predicate for `masterSecret.getMacKey()`.
- What formal meaning and propagation rules the detector assigns to `encrypted[output2,_]` for the f2 result.
- Which provider is selected at runtime and whether it supports the requested `HmacSHA1` algorithm on deployed devices.

## Predicate assessment

### `The target finalization call is a one-argument `doFinal(byte[])` invocation on a resolved `javax.crypto.Mac` receiver.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. `getMacBody(Mac hmac, byte[] encryptedBody)` invokes `hmac.doFinal(encryptedBody)`. The receiver parameter is declared as `Mac`, and the source resolves `Mac` to `javax.crypto.Mac`; the argument is a `byte[]`. This matches rule event f2 rather than f3.

### `The direct `encryptBytes` path initializes the same `Mac` instance before passing it to `getMacBody` for finalization.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, CALL-001. `encryptBytes` obtains `mac` by calling `getMac(masterSecret.getMacKey())` and directly passes that returned value to `getMacBody(mac, encryptedBody)`. `getMac` calls `hmac.init(key)` on the class field and returns that same field. Therefore, on this direct path, normal return from `getMac` precedes the target finalization on the same instance.

### `Every runtime lifecycle of the shared `MasterCipher.hmac` object conforms to `Get, Init, (FinalWU | (Update+, Final))+`.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The constructor creates one shared `hmac` field, while several public methods can initialize and finalize that field. The supplied source establishes selected local paths but does not establish the runtime invocation history, reuse count, ordering among public calls, or concurrent access to the shared instance. Consequently, it does not settle all complete object lifecycles against the rule expression.

### `The algorithm supplied to the `javax.crypto.Mac.getInstance(String)` call that creates the shared `hmac` field belongs to the MacSpec algorithm allowlist.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The constructor calls `Mac.getInstance("HmacSHA1")`. The verified rule allowlist contains nine explicit values and does not include `HmacSHA1`.

### `The key passed to `hmac.init(key)` satisfies the rule-specific `generatedKey[key,_]` predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source shows that `masterSecret.getMacKey()` is passed to `getMac`, then to `hmac.init(key)`, but the rule does not define the formal meaning or propagation conditions of `generatedKey`. The supplied evidence therefore cannot establish the abstract predicate.

### `The f2 result satisfies the rule-specific `!encrypted[output2,_]` predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The target assigns the `doFinal(encryptedBody)` result to `mac`, but the specification does not define the formal meaning or evaluation of the abstract `encrypted` predicate. Source text alone cannot establish this predicate.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The algorithm supplied to the `javax.crypto.Mac.getInstance(String)` call that creates the shared `hmac` field belongs to the MacSpec algorithm allowlist.**
  The constructor calls `Mac.getInstance("HmacSHA1")`. The verified rule allowlist contains nine explicit values and does not include `HmacSHA1`.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not alter the MAC lifecycle for this order finding. Preserve the established init-then-one-shot-finalization path. Treat any HmacSHA1 algorithm-policy change as a separate remediation requiring an authorized algorithm choice and compatibility review of existing MAC-bearing data.

- `getMacBody` invokes `hmac.doFinal(encryptedBody)` on a `javax.crypto.Mac` parameter and returns an array containing `encryptedBody` followed by the resulting `mac` bytes.
- On the direct `encryptBytes` path, the `Mac` passed to `getMacBody` is initialized by `getMac` before `getMacBody` is called.
- The class creates its shared `Mac` field with the literal algorithm value `HmacSHA1`, which is not among the exact algorithm values permitted by the verified MacSpec rule.
- The verified MacSpec protocol requires `Get, Init, (FinalWU | (Update+, Final))+`, and its f2 event is the one-argument `doFinal(input)` form.
- Whether all runtime uses of the shared `hmac` field satisfy the complete MacSpec lifecycle is not established by the supplied source because runtime reuse and ordering are not observed.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C-001, C-002, C-003, C-004, C-005

**Strategy:** Do not alter the MAC lifecycle for this order finding. Preserve the established init-then-one-shot-finalization path. Treat any HmacSHA1 algorithm-policy change as a separate remediation requiring an authorized algorithm choice and compatibility review of existing MAC-bearing data.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Mac.html) — `Mac` computes message authentication codes; it must be initialized before update/finalization; documented finalization forms and exception contracts govern safe API use.
- [official](https://docs.oracle.com/en/java/javase/26/security/java-cryptography-architecture-jca-reference-guide.html) — A `Mac` is initialized with a secret key, can optionally use parameters, supports one-shot and update/final forms, and is reset to its initialized state after finalization.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Standard algorithm names and mandatory support are release-dependent; implementations may support additional algorithms.
- [official](https://docs.oracle.com/javase/1.5.0/docs/api/javax/crypto/Mac.html) — `Mac` exists since Java 1.4 and `update(ByteBuffer)` is since Java 1.5.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Mac.crysl) — The rule declares `SPEC javax.crypto.Mac`, lists the named `getInstance`, `init`, `update`, and `doFinal` event forms, and requires `Get, Init, (FinalWU | (Update+, Final))+`.
