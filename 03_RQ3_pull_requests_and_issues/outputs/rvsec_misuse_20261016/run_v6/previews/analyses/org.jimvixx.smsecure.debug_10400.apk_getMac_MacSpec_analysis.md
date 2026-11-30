<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `getMac`

**Project:** `org.jimvixx.smsecure.debug_10400.apk`  
**Class:** `org.jimvixx.smsecure.crypto.MasterCipher`  
**Specification:** `MacSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `non_security`
- **Scope:** `incomplete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of HmacSHA256,HmacSHA384,HmacSHA512,HmacPBESHA1,PBEWithHmacSHA1,PBEWithHmacSHA224,PBEWithHmacSHA256,PBEWithHmacSHA384,PBEWithHmacSHA512,HMAC-SHA256,HMAC/SHA256,HMAC-SHA384,HMAC/SHA384,HMAC/SHA512,HMAC-SHA512 but found HmacSHA1

## Confirmed cause

The constructor creates the reused javax.crypto.Mac with HmacSHA1, which is excluded by MacSpec and by the detector's rendered accepted-value list. The policy-only HmacSHA1 shape applies; the reported rule violation remains confirmed (C1, C2, SRC-001, SPEC-001, RUN-001).

## Confirmed facts

- MacSpec governs javax.crypto.Mac and excludes the exact HmacSHA1 algorithm literal from its nine-value list.
- Java SE documentation lists HmacSHA1 and HmacSHA256 as required Mac algorithms; API support is distinct from compliance with the supplied rule.
- The source includes a test expecting empty encrypted input to raise InvalidMessageException, but the test source does not establish that it was run.
- The source separately uses HmacSHA1 for encrypted part streams and HmacSHA256 for attachment verification; these are distinct Mac instances from the reported field.
- The established rule violation alone does not establish an exploitable vulnerability or the security impact.

## Unsupported hypotheses

None reported.

## Missing evidence

- What complete same-object sequence occurred for the co-reported getMacBody order finding?
- Which concrete provenance and propagation conditions satisfy generatedKey and !encrypted under the relevant rule set?
- Which additional persistent consumers and readers depend on these protected values?
- What provider, key acceptance and external interoperability requirements apply in the deployed environment?

## Predicate assessment

### `The algorithm passed to the governed Mac factory is one of the nine algorithms permitted by MacSpec.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The active constructor call passes HmacSHA1, which is not in the rule's list. The getInstance occurrence inside getMac is commented out.

### `An isolated successful operation that reaches finalization follows factory acquisition, initialization, and byte-array finalization in that order.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The constructor creates the field, getMac initializes and returns it, and the examined encryption, decryption and content-MAC paths finalize that returned object with a byte array. This does not establish the sequence over a reused object's entire lifetime.

### `The complete lifetime sequence of the reused Mac field satisfies the MacSpec order.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The field is reused and getMac calls init on every invocation. If an object is initialized again after a completed finalization, that additional init is not in the stated order. The supplied evidence does not establish the complete runtime sequence for the co-reported order finding.

### `Each key passed to Mac.init satisfies generatedKey[key,_].` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-002, SRC-006, SUP-001, SPEC-001. The source shows generated, retrieved, parcel-restored and derived key paths, but does not establish the rule predicate and its propagation for every possible MasterSecret. The rule does not define its operational meaning.

### `The output of each applicable doFinal(byte[]) satisfies the rule's !encrypted[output2,_] predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The rule states this abstract requirement but does not define its operational semantics or establish it for these outputs.

### `verifyMacBody rejects input shorter than the MAC length before splitting it.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The method checks the input length and throws InvalidMessageException before allocating and copying the split arrays.

### `decryptBytes rejects a MAC mismatch before decrypting the encrypted body.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. verifyMacBody compares the supplied and computed MACs and throws on mismatch; decryptBytes obtains the decrypting cipher only after that method returns.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** A compliant change must preserve verification of existing encrypted values and stored identity MACs without merely moving the HmacSHA1 finding. The available evidence does not establish all affected readers or a safe migration path.

- MacSpec governs javax.crypto.Mac and excludes the exact HmacSHA1 algorithm literal from its nine-value list.
- Java SE documentation lists HmacSHA1 and HmacSHA256 as required Mac algorithms; API support is distinct from compliance with the supplied rule.
- The established rule violation alone does not establish an exploitable vulnerability or the security impact.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C5

**Strategy:** A compliant change must preserve verification of existing encrypted values and stored identity MACs without merely moving the HmacSHA1 finding. The available evidence does not establish all affected readers or a safe migration path.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/crypto/Mac.html) — Describes Mac and documents HmacSHA1 and HmacSHA256 support.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Mac.html) — Documents initialization, data processing, finalization, reset behavior, and output-buffer requirements.
- [primary](https://datatracker.ietf.org/doc/rfc2104/) — Defines HMAC in terms of an underlying hash and discusses key selection and management.
- [official](https://csrc.nist.gov/news/2022/nist-transitioning-away-from-sha-1-for-all-apps) — Announces a transition away from SHA-1 for applying cryptographic protection by December 31, 2030.
- [official](https://docs.oracle.com/javase/7/docs/api/javax/crypto/Mac.html) — Documents HmacSHA1 and HmacSHA256 as required Mac algorithms.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Mac.crysl) — Declares javax.crypto.Mac, the getInstance event clauses, and the nine-literal algorithm constraint.
