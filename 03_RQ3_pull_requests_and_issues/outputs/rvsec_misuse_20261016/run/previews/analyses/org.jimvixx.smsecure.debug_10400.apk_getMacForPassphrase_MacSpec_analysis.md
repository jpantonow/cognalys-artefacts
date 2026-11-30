<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `getMacForPassphrase`

**Project:** `org.jimvixx.smsecure.debug_10400.apk`  
**Class:** `org.jimvixx.smsecure.crypto.MasterSecretUtil`  
**Specification:** `MacSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_FALSE_POSITIVE`

## Interpretation

This finding is classified as a confirmed false positive, not an unresolved unknown, because the reviewed source matches a shape the rule's own verified specification documents as one it reports wrongly. The literal violation may well hold: that is what the documented shape predicts, and the reported code may be the recommended practice for its platform. No change is proposed: A policy-only report for `HmacSHA1`: Java SE documents it as a required supported Mac algorithm, while this particular rule intentionally excludes it. Whether that is a false positive depends on the governing security policy, not on API availability.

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

expecting one of HmacSHA256,HmacSHA384,HmacSHA512,HmacPBESHA1,PBEWithHmacSHA1,PBEWithHmacSHA224,PBEWithHmacSHA256,PBEWithHmacSHA384,PBEWithHmacSHA512,HMAC-SHA256,HMAC/SHA256,HMAC-SHA384,HMAC/SHA384,HMAC/SHA512,HMAC-SHA512 but found HmacSHA1

## Confirmed cause

The reported literal HmacSHA1 use matches MacSpec's documented known-false-positive shape: a policy-only HmacSHA1 exclusion whose validity depends on a governing security policy not established for this repository.

## Confirmed facts

- The reviewed factory call is a resolved call to javax.crypto.Mac.getInstance with one String argument, and that argument is the literal "HmacSHA1".
- MacSpec governs javax.crypto.Mac and requires the algorithm bound by its getInstance event to belong to its stated nine-value whitelist, which excludes "HmacSHA1".
- The source-level algorithm constraint violation is established independently of whether a runtime provider successfully supplies a HmacSHA1 implementation.
- The two resolved callers of getMacForPassphrase directly finalize the returned initialized Mac using doFinal(byte[]).
- The supplied evidence does not establish the rule-specific generatedKey predicate for hmacKey or define the abstract encrypted predicate applied to FinalWU outputs.
- The MacSpec whitelist exclusion of HmacSHA1 is a detector-rule policy condition and does not establish that HmacSHA1 is unavailable in Java or that replacing it preserves this application's stored MAC format.

## Unsupported hypotheses

None reported.

## Missing evidence

- What producer/provenance conditions the detector uses to establish generatedKey[key,_].
- What concrete state or dataflow establishes the abstract encrypted predicate for MacSpec FinalWU output.
- Which exact detector artifact or normalization behavior explains the diagnostic's longer expected-algorithm list than the nine-literal list in the verified rule source.
- Whether persisted MAC-bearing values require compatibility with previously stored values under a changed algorithm; the supplied Java API documentation does not define a wire-format or migration contract.

## Predicate assessment

### `The algorithm argument supplied to the resolved javax.crypto.Mac.getInstance(String) call belongs to the MacSpec whitelist.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The target source passes the literal "HmacSHA1" to the resolved javax.crypto.Mac.getInstance(String) call. The verified specification's whitelist contains nine named values and does not contain "HmacSHA1".

### `Each successful use of the javax.crypto.Mac object returned by getMacForPassphrase follows the MacSpec order Get, Init, FinalWU.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, CALL-001, CALL-002, SPEC-001. getMacForPassphrase obtains a Mac instance and initializes it before returning it. Each resolved caller assigns that returned object and invokes doFinal with one byte-array argument, which is the specification's FinalWU event and is permitted directly after Init.

### `The key passed to javax.crypto.Mac.init in getMacForPassphrase satisfies the MacSpec generatedKey[key,_] requirement.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source shows hmac.init(hmacKey), where hmacKey is constructed from bytes returned by key.getEncoded(). The specification identifies generatedKey as an abstract required predicate but does not define its concrete meaning or propagation rules, and the supplied evidence does not establish that predicate for hmacKey.

### `The outputs of the observed javax.crypto.Mac.doFinal(byte[]) calls satisfy the MacSpec !encrypted[output2,_] requirement.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The specification attaches this abstract requirement to FinalWU. The source establishes the calls and their output bindings, but the specification does not define the encrypted predicate or establish how it is proven for these outputs.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `False`

**Safe strategy:** Retain the existing HmacSHA1 use. A migration to a stronger MAC must only be considered if a governing project security policy authorizes it and a separately reviewed stored-value compatibility strategy preserves verification of existing master_secret values.

- The reviewed factory call is a resolved call to javax.crypto.Mac.getInstance with one String argument, and that argument is the literal "HmacSHA1".
- MacSpec governs javax.crypto.Mac and requires the algorithm bound by its getInstance event to belong to its stated nine-value whitelist, which excludes "HmacSHA1".
- The MacSpec whitelist exclusion of HmacSHA1 is a detector-rule policy condition and does not establish that HmacSHA1 is unavailable in Java or that replacing it preserves this application's stored MAC format.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C-001, C-002, C-006

**Strategy:** Retain the existing HmacSHA1 use. A migration to a stronger MAC must only be considered if a governing project security policy authorizes it and a separately reviewed stored-value compatibility strategy preserves verification of existing master_secret values.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Mac.html) — `Mac` is a keyed message-authentication-code API; callers obtain it through `getInstance`, initialize it, process input, and finalize it. Java SE 25 lists `HmacSHA1` and `HmacSHA256` among required supported MAC algorithms.
- [official](https://docs.oracle.com/javase/8/docs/api/javax/crypto/Mac.html) — Java SE 8 lists `HmacSHA1` and `HmacSHA256` among required `Mac` algorithms.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — The required-algorithm list is for interoperability rather than a measurement of algorithm strength; applications retain responsibility for their security requirements.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Mac.crysl) — The rule declares `SPEC javax.crypto.Mac`; matches textual `getInstance(algorithm)` and `getInstance(algorithm, _)` events; and tests whether `algorithm` belongs to its stated nine-name set.
- [official](https://developer.android.com/reference/javax/crypto/Mac) — Android documents `HmacSHA1`, `HmacSHA256`, `HmacSHA384`, and `HmacSHA512` as available from API level 1, while listed `PBEwithHmacSHA*` entries have narrower API-level availability.
