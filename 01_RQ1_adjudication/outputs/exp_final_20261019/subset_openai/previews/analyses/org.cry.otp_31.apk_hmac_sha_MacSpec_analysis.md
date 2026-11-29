<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `hmac_sha`

**Project:** `org.cry.otp_31.apk`  
**Class:** `org.cry.otp.TOTP`  
**Specification:** `MacSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `non_security`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of HmacSHA256,HmacSHA384,HmacSHA512,HmacPBESHA1,PBEWithHmacSHA1,PBEWithHmacSHA224,PBEWithHmacSHA256,PBEWithHmacSHA384,PBEWithHmacSHA512,HMAC-SHA256,HMAC/SHA256,HMAC-SHA384,HMAC/SHA384,HMAC/SHA512,HMAC-SHA512 but found HmacSHA1

## Confirmed cause

The resolved one-argument `javax.crypto.Mac.getInstance(String)` event in `TOTP.hmac_sha` receives `HmacSHA1` through the `shaType == 0` selection path. `HmacSHA1` is not one of MacSpec's permitted algorithm literals.

## Confirmed facts

- MacSpec governs resolved calls on `javax.crypto.Mac` and requires the algorithm argument of the one-argument factory event to be one of its nine listed literals.
- `TOTP.hmac_sha` invokes resolved `javax.crypto.Mac.getInstance(String)`, `Mac.init(Key)`, and `Mac.doFinal(byte[])` calls.
- The source selects `HmacSHA1` for `shaType == 0`, selects `HmacSHA256` for `shaType == 1`, and otherwise selects `HmacSHA512`.
- The supplied test source exercises `TOTP.gen` with `shaType` values 0, 1, and 2, including the source branch selecting `HmacSHA1`.
- In the recorded application run, `HmacSHA1` reached the governed factory call at the reported TOTP source location.
- The reviewed source establishes a `getInstance` → `init` → `doFinal(byte[])` sequence on the local `hmac` object.
- The `doFinal` result is used to derive the OTP string returned by `TOTP.gen`; the Home TOTP listener displays that returned string and conditionally copies it to the clipboard.
- The supplied evidence does not establish the rule-specific provenance predicate for the key, the rule's abstract encryption predicate for the output, or the meaning of the rule's `macced` predicate.
- The evidence does not establish that the rule violation proves a cryptographic exploit, lack of interoperability, or failure of Java API availability.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which security provider is selected by `Mac.getInstance(crypto)` in each deployed runtime, and whether it supports every configured algorithm value.
- What concrete conditions satisfy MacSpec's abstract `generatedKey`, `encrypted`, and `macced` predicates.
- Whether external peers, stored values, protocol configuration, or user migration requirements constrain algorithm selection or acceptance.
- Whether executions outside the recorded run can reach additional algorithm values beyond the three source branches in `TOTP.gen`.
- Why the runtime report's displayed expected list contains spellings beyond the verified rule's nine literal algorithm values, and how the detector handles aliases or alternate spellings.

## Predicate assessment

### `The `Mac.getInstance` factory call uses an algorithm value in the MacSpec whitelist.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The governed one-argument factory call received `HmacSHA1` in the recorded execution. The verified rule whitelist contains nine literals and excludes `HmacSHA1`; source also selects `HmacSHA1` when `shaType == 0`.

### `The governed `Mac` object is acquired before it is initialized.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The same local `hmac` is assigned from `Mac.getInstance(crypto)` and then passed to `hmac.init(macKey)` in source order. Resolved call bindings identify both calls as `javax.crypto.Mac` calls.

### `The governed `Mac` object is initialized before its one-argument `doFinal(byte[])` operation.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source invokes `hmac.init(macKey)` before `hmac.doFinal(text)` on the same local receiver. The resolved bindings establish the selected `javax.crypto.Mac` overloads; MacSpec permits `FinalWU` directly after `Init`.

### `The key supplied to `Mac.init` satisfies the rule's `generatedKey[key,_]` predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. Source constructs `macKey` from the `keyBytes` parameter using `SecretKeySpec`, but the verified specification does not define the concrete meaning or propagation rules of `generatedKey`. The supplied evidence therefore does not establish the abstract predicate.

### `The result of `doFinal(text)` satisfies the rule's `!encrypted[output2,_]` predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The call is the one-argument finalization form governed as `f2`, but the rule does not define the concrete meaning or evidence required for its abstract `encrypted` predicate.

### `The result of `doFinal(text)` satisfies the rule's `macced[output2,input]` predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The specification declares `macced[output2,input]` as an ensured abstract predicate for `f2`, but does not define its operational meaning or propagation. The source establishes the API call and its argument binding, not this abstract predicate's formal satisfaction.

### `The requested algorithm is supported by the provider selected at runtime.` — unknown (the evidence does not decide)

Evidence IDs: RUN-001, WEB-001. `Mac.getInstance(String)` relies on registered provider availability. The supplied runtime measurement records the algorithm value reaching the call but does not identify the selected provider or establish provider support independently.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Remove the `HmacSHA1` selection reachable through `shaType == 0` and use a MacSpec-whitelisted algorithm already used by the application, subject to reviewer approval of the resulting TOTP algorithm/migration behavior. Update affected TOTP test expectations so the permitted algorithm selections remain covered.

- MacSpec governs resolved calls on `javax.crypto.Mac` and requires the algorithm argument of the one-argument factory event to be one of its nine listed literals.
- `TOTP.hmac_sha` invokes resolved `javax.crypto.Mac.getInstance(String)`, `Mac.init(Key)`, and `Mac.doFinal(byte[])` calls.
- The source selects `HmacSHA1` for `shaType == 0`, selects `HmacSHA256` for `shaType == 1`, and otherwise selects `HmacSHA512`.
- The supplied test source exercises `TOTP.gen` with `shaType` values 0, 1, and 2, including the source branch selecting `HmacSHA1`.
- In the recorded application run, `HmacSHA1` reached the governed factory call at the reported TOTP source location.
- The `doFinal` result is used to derive the OTP string returned by `TOTP.gen`; the Home TOTP listener displays that returned string and conditionally copies it to the clipboard.
- The evidence does not establish that the rule violation proves a cryptographic exploit, lack of interoperability, or failure of Java API availability.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005, CLM-007, CLM-009

**Strategy:** Remove the `HmacSHA1` selection reachable through `shaType == 0` and use a MacSpec-whitelisted algorithm already used by the application, subject to reviewer approval of the resulting TOTP algorithm/migration behavior. Update affected TOTP test expectations so the permitted algorithm selections remain covered.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Mac.html) — `Mac` governs message authentication codes and its `getInstance` algorithm parameter names the requested MAC algorithm; it documents lifecycle requirements and required platform algorithm support.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Standard algorithm names are case-insensitive and include Java-defined HMAC algorithm names.
- [official](https://docs.oracle.com/javase/8/docs/api/javax/crypto/Mac.html) — Java SE 8 documents both `HmacSHA1` and `HmacSHA256` as required supported `Mac` algorithms.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Mac.crysl) — The rule is scoped by `SPEC javax.crypto.Mac`, matches `getInstance(algorithm)` and `getInstance(algorithm, _)`, and constrains `algorithm` to the stated nine literals.
- [official](https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html) — A single-type import imports a type's simple name and does not declare a value identifier such as `crypto`.
