<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `macWithPassphrase`

**Project:** `org.jimvixx.smsecure.debug_10400.apk`  
**Class:** `org.jimvixx.smsecure.crypto.MasterSecretUtil`  
**Specification:** `MacSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_CAUSE_ONLY_NO_SAFE_FIX`

## Interpretation

Repository behavior and a root cause were confirmed, but the detector violation itself remains unconfirmed or unknown. No safe automatic code change is authorized.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `not_confirmed`
- **Runtime security impact:** `unknown`
- **Scope:** `complete`
- **Generation:** `blocked`
- **Publication:** `eligible_after_validation`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the observed call sequence is not one MacSpec accepts, after a creation the specification refused

## Confirmed cause

The reported order violation is a documented interprocedural-lifecycle false-positive shape: the reviewed source establishes the permitted Get, Init, FinalWU lifecycle across getMacForPassphrase and macWithPassphrase. No source-level order defect exists. Separately, HmacSHA1 violates MacSpec's algorithm-list constraint, which is not the reported order requirement.

## Confirmed facts

- MacSpec governs javax.crypto.Mac and defines the required order Get, Init, (FinalWU | (Update+, Final))+.
- The Mac used by macWithPassphrase is created with the literal algorithm HmacSHA1, initialized with hmacKey, and finalized with hmac.doFinal(data).
- The source-level lifecycle that reaches macWithPassphrase finalization satisfies the rule's permitted Get, Init, FinalWU sequence, so the supplied source does not substantiate the reported order condition.
- The exact HmacSHA1 literal used by the governed factory call is outside MacSpec's declared algorithm whitelist.
- The returned data-and-MAC value is persisted and later split and MAC-checked before the encrypted portion is returned by verifyMac.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the detector operationally treats any algorithm aliases or alternate spellings as satisfying its exact declared whitelist.
- Whether hmacKey satisfies the abstract generatedKey[key,_] predicate, whose semantics and propagation are not defined by the supplied rule.
- Whether the output mac satisfies the abstract !encrypted[output2,_] predicate, whose semantics and propagation are not defined by the supplied rule.
- Which provider is selected at runtime and whether it supports the requested algorithm in the deployed environment.
- Whether the persisted data-and-MAC representation must remain compatible with data produced by other application versions or implementations.

## Predicate assessment

### `The resolved javax.crypto.Mac lifecycle reaching macWithPassphrase finalization follows the MacSpec order Get, Init, FinalWU.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. getMacForPassphrase creates a javax.crypto.Mac with Mac.getInstance("HmacSHA1"), initializes that same local hmac with hmacKey, and returns it. macWithPassphrase receives that returned object and invokes hmac.doFinal(data), which is the one-argument FinalWU event permitted directly after Init by the specified order.

### `The algorithm supplied to the governed Mac.getInstance call is one of the nine exact algorithm strings allowed by MacSpec.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The governed factory call uses the literal "HmacSHA1". MacSpec's declared constraint lists nine allowed strings and does not include "HmacSHA1".

### `The key passed to Mac.init satisfies MacSpec's abstract generatedKey[key,_] predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source derives hmacKey from bytes returned by a SecretKeyFactory-derived key and passes it to hmac.init(hmacKey), but the supplied specification does not define the meaning or propagation rules of generatedKey. The source therefore does not establish that rule-specific predicate.

### `The output of the one-argument Mac.doFinal call satisfies MacSpec's required !encrypted[output2,_] predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The finalization output is assigned to mac, but MacSpec does not define the encrypted predicate or how it is established. The source does not provide a rule-defined predicate fact for mac.

### `The observed one-argument finalization establishes MacSpec's declared macced[output2,input] postcondition for its returned MAC output and data argument.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The target invokes hmac.doFinal(data), which is the specified f2/FinalWU event. MacSpec declares that f2 ensures macced[output2,input]; this confirms the rule-level postcondition, without establishing any concrete meaning for the abstract macced predicate beyond the rule.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The algorithm supplied to the governed Mac.getInstance call is one of the nine exact algorithm strings allowed by MacSpec.**
  The governed factory call uses the literal "HmacSHA1". MacSpec's declared constraint lists nine allowed strings and does not include "HmacSHA1".

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Make no source or persistence-format change for the reported order finding. Preserving the existing Get, Init, FinalWU lifecycle and HmacSHA1-backed persisted representation avoids introducing a compatibility change on the basis of an order defect the reviewed source does not exhibit.

- The source-level lifecycle that reaches macWithPassphrase finalization satisfies the rule's permitted Get, Init, FinalWU sequence, so the supplied source does not substantiate the reported order condition.
- The exact HmacSHA1 literal used by the governed factory call is outside MacSpec's declared algorithm whitelist.
- The returned data-and-MAC value is persisted and later split and MAC-checked before the encrypted portion is returned by verifyMac.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C-003, C-004, C-005

**Strategy:** Make no source or persistence-format change for the reported order finding. Preserving the existing Get, Init, FinalWU lifecycle and HmacSHA1-backed persisted representation avoids introducing a compatibility change on the basis of an order defect the reviewed source does not exhibit.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Mac.html) — `Mac` implements message-authentication-code functionality; it must be initialized before update/finalization; `doFinal` resets to the post-initialization state; and the class does not specify application storage or transport formats.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Java documents standard names for MAC algorithms; algorithm support beyond the required platform algorithms is provider/runtime dependent.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Mac.crysl) — The rule declares `SPEC javax.crypto.Mac`, defines the `getInstance`, `init`, `update`, and `doFinal` event patterns, and evaluates the ORDER expression `Get, Init, (FinalWU | (Update+, Final))+`.
