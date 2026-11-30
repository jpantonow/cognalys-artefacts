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
- **Runtime security impact:** `confirmed`
- **Scope:** `incomplete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of HmacSHA256,HmacSHA384,HmacSHA512,HmacPBESHA1,PBEWithHmacSHA1,PBEWithHmacSHA224,PBEWithHmacSHA256,PBEWithHmacSHA384,PBEWithHmacSHA512,HMAC-SHA256,HMAC/SHA256,HMAC-SHA384,HMAC/SHA384,HMAC/SHA512,HMAC-SHA512 but found HmacSHA1

## Confirmed cause

The constructor's resolved one-argument javax.crypto.Mac.getInstance call supplies the literal HmacSHA1, which violates MacSpec's explicit algorithm allow-list [C1, C2, C3].

## Confirmed facts

- MacSpec is scoped to javax.crypto.Mac and constrains the algorithm argument of its getInstance events to nine specified literal values.
- MasterCipher imports javax.crypto.Mac and its constructor invokes the one-argument factory with the literal "HmacSHA1".
- The source establishes a MacSpec algorithm-allow-list defect for MasterCipher's HmacSHA1 factory acquisition.
- The source structurally initializes the hmac field in getMac before returning it to the three resolved callers, which then reach one-argument Mac finalization paths.
- The source uses computed MasterCipher MAC values for comparisons and rejects an encrypted-record MAC mismatch during decryption.
- HmacSHA1 is a recognized Java standard MAC algorithm name, although its recognition by Java SE does not make it permitted by MacSpec's explicit allow-list.
- The available evidence does not establish the concrete meaning or satisfaction of the MacSpec generatedKey, encrypted, or macced abstract predicates for this code.

## Unsupported hypotheses

None reported.

## Missing evidence

- What concrete semantics and propagation rules define generatedKey, encrypted, and macced for the detector rule?
- Which provider is selected at runtime for MasterCipher's one-argument Mac.getInstance call, and does it accept each actual key?
- Whether all persisted MasterCipher records are intended to remain readable across algorithm changes is not established.
- Whether any external peer or storage format identifies the MAC algorithm or assumes a particular tag length is not established.
- Whether the reporting detector used a rule revision or alias-normalization behavior different from the verified raw MacSpec source remains unresolved; the detector report itself is not decision evidence.

## Predicate assessment

### `The one-argument javax.crypto.Mac.getInstance factory acquisition uses an algorithm in the MacSpec allow-list.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. MasterCipher's constructor resolves Mac.getInstance("HmacSHA1") to javax.crypto.Mac. HmacSHA1 is not one of the nine literal algorithm values permitted by the verified MacSpec constraint.

### `The governed factory acquisition is a one-argument getInstance call on javax.crypto.Mac.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The constructor imports javax.crypto.Mac and assigns the result of Mac.getInstance("HmacSHA1") to the hmac field. The specification's g1 event governs the one-argument factory overload on javax.crypto.Mac.

### `The key supplied to hmac.init(key) satisfies the abstract generatedKey[key,_] predicate required by MacSpec.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. getMac calls hmac.init(key), but the supplied specification does not define the meaning or propagation rules of generatedKey, and the supplied source does not establish that abstract predicate for the SecretKeySpec parameter.

### `On the source paths from getMac to the observed one-argument doFinal calls, the same returned Mac object is initialized before finalization.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, CALL-001, CALL-002, CALL-003, SPEC-001. getMac invokes hmac.init(key) before returning hmac. The resolved callers assign that return value to a local Mac and either call doFinal directly in getMacFor or pass it to helpers that call doFinal(byte[]). These are FinalWU paths permitted directly after Init by the stated protocol.

### `The outputs of the observed one-argument doFinal calls satisfy the MacSpec abstract !encrypted[output2,_] requirement.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The specification identifies !encrypted[output2,_] as an abstract predicate but does not define its concrete meaning or propagation. Source identifiers such as encrypted do not establish this predicate.

### `The outputs of the observed one-argument doFinal calls satisfy the MacSpec macced[output2,input] abstract postcondition.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source establishes calls to doFinal(byte[]) and captures their byte-array outputs, but neither the specification nor the source defines or proves the rule-specific macced predicate.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Replace the reported HmacSHA1 acquisition with an allow-listed algorithm, preferably HmacSHA256, for all newly produced and verified MasterCipher MACs. This removes the reported predicate but may change the MAC representation used by persisted records and peers. Publication therefore requires an approved compatibility decision: either authorize a coordinated format/protocol transition or establish that legacy records and peers need not remain interoperable. A legacy HmacSHA1 verification path would retain the reported forbidden acquisition and would not pass the deterministic source recheck.

- MacSpec is scoped to javax.crypto.Mac and constrains the algorithm argument of its getInstance events to nine specified literal values.
- MasterCipher imports javax.crypto.Mac and its constructor invokes the one-argument factory with the literal "HmacSHA1".
- The source establishes a MacSpec algorithm-allow-list defect for MasterCipher's HmacSHA1 factory acquisition.
- The source uses computed MasterCipher MAC values for comparisons and rejects an encrypted-record MAC mismatch during decryption.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C3, C5

**Strategy:** Replace the reported HmacSHA1 acquisition with an allow-listed algorithm, preferably HmacSHA256, for all newly produced and verified MasterCipher MACs. This removes the reported predicate but may change the MAC representation used by persisted records and peers. Publication therefore requires an approved compatibility decision: either authorize a coordinated format/protocol transition or establish that legacy records and peers need not remain interoperable. A legacy HmacSHA1 verification path would retain the reported forbidden acquisition and would not pass the deterministic source recheck.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Mac.html) — `Mac` computes message authentication codes and defines `getInstance`, `init`, `update`, `doFinal`, and `getMacLength` semantics.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Java SE standard names include `HmacSHA1` and `HmacSHA256` among required MAC algorithms.
- [official](https://docs.oracle.com/en/java/javase/26/security/java-cryptography-architecture-jca-reference-guide.html) — Use standard algorithm names rather than provider-specific aliases because aliases may not be consistent across providers.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Mac.crysl) — The rule declares `SPEC javax.crypto.Mac`, event patterns including `getInstance(algorithm)` and `getInstance(algorithm, _)`, and its nine-literal algorithm constraint.
- [primary](https://www.rfc-editor.org/rfc/rfc2104.html) — HMAC uses the full underlying hash output unless an output length is specified, and can use another suitable underlying hash function.
- [official](https://developer.android.com/reference/javax/crypto/Mac) — Android documents `javax.crypto.Mac` algorithm availability by API level.
