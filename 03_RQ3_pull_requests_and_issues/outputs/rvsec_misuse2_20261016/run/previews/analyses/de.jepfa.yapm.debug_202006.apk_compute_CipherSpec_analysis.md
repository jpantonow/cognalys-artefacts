<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `compute`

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
- **Runtime security impact:** `unknown`
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the observed call sequence is not one CipherSpec accepts, after a creation the specification refused

## Confirmed cause

The finding matches the Cipher rule's documented false-positive shape for a partial dependency/program view: compute's bytecode proves Init and input-bearing DoFinal on one Cipher receiver, but does not include the helper implementation needed to establish the required Get event or its alias to that receiver. [CLM-001, CLM-002, CLM-003, CLM-004, CLM-007]

## Confirmed facts

- The supplied target Java source contains no compute method body.
- The analyzed APK contains a complete bytecode body for com.google.crypto.tink.subtle.PrfAesCmac.compute(byte[], int) returning byte[].
- The supplied bytecode establishes direct Cipher.init(int, Key) and Cipher.doFinal(byte[]) invocations on the same local Cipher receiver in compute.
- The consulted CipherSpec rule governs javax.crypto.Cipher and defines an accepted order that begins with Get and has one or more Init events before its permitted finalization, streaming, or wrapping paths.
- The project directly declares androidx.security:security-crypto:1.1.0, and the recorded resolved dependency graph lists a transitive com.google.crypto.tink:tink-android:1.8.0 candidate beneath it.

## Unsupported hypotheses

- com.google.crypto.tink:tink-android:1.8.0 is likely the dependency family associated with the reported PrfAesCmac class, but the supplied evidence does not establish exact artifact-to-class ownership.

## Missing evidence

- Whether PrfAesCmac.instance() contains a modeled javax.crypto.Cipher.getInstance invocation and returns the Cipher instance represented by v1 in compute.
- Which transformation, provider, mode-specific parameters, IV/nonce inputs, and padding are selected for the Cipher object.
- Whether keySpec meets the consulted rule's required key-provenance predicate and algorithm restrictions.
- Whether the analyzed complete per-object Cipher trace has events outside compute that satisfy or violate the full CrySL order expression.
- Which immutable CrySL rule revision, analyzer version, alias/call-graph facts, and violation trace produced the diagnostic.
- Which exact resolved artifact and packaged version supplies PrfAesCmac in the analyzed APK.

## Predicate assessment

### `The Cipher object used by compute is obtained through a modeled javax.crypto.Cipher.getInstance event before its initialization and finalization events.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-003. compute invokes PrfAesCmac.instance() and receives a javax.crypto.Cipher in v1, but the supplied evidence does not include instance()'s implementation. Therefore it does not establish whether that helper invokes a modeled getInstance overload or returns the same object created by such an event.

### `The Cipher initialization in compute uses an operation-mode value accepted by the consulted CrySL rule.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-003. The supplied bytecode passes constant integer 1 to Cipher.init(int, Key). The consulted rule's documented allowed encmode values include 1.

### `The Cipher initialization invocation in compute uses a modeled init overload.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-003. The bytecode invokes javax.crypto.Cipher.init(int, java.security.Key) on v1. The consulted rule documents initialization forms using an operation mode and a key.

### `Each direct Cipher finalization invocation in compute occurs after the direct Cipher initialization invocation on the same receiver.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. v1 receives the Cipher object, is initialized at bytecode offset 000b, and is subsequently the receiver of doFinal(byte[]) at offsets 004f and 005a. These finalization calls occur only after the initialization instruction on the normal-return path.

### `The direct Cipher doFinal invocations in compute use a modeled input-bearing byte-array finalization overload.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-003. Both direct finalization calls have descriptor javax.crypto.Cipher.doFinal([B)[B. The consulted rule documents modeled byte-array doFinal forms, including one-shot input-bearing finalization.

### `The key supplied to Cipher.init satisfies a required CrySL key-provenance predicate for the selected transformation.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-003. compute loads keySpec from a SecretKey field, but no evidence establishes its producer, algorithm, or any generatedKey, generatedPubkey, or generatedPrivkey predicate. The transformation is also only available inside the unavailable helper or other omitted code.

### `The Cipher transformation, mode, and padding used for the Cipher object comply with the consulted rule's transformation constraints.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-003. The transformation argument and any provider selection would be supplied by the unavailable implementation of PrfAesCmac.instance(). They are not present in compute's supplied bytecode.

### `The complete event trace for the Cipher object used by compute satisfies the consulted CrySL order expression.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-003. The local bytecode establishes Init followed by input-bearing DoFinal calls on v1, but it does not establish the prerequisite modeled Get event, the factory-to-v1 alias relation, or the complete per-object event trace. Consequently, the reported order defect is neither confirmed nor refuted by the supplied admissible evidence.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not upgrade, override, or constrain the candidate transitive Tink version. A dependency change would require authoritative evidence that the exact artifact owning PrfAesCmac is defective at its packaged version and fixed in a later compatible release; neither ownership nor such a defect/fix relationship is established here.

- The supplied target Java source contains no compute method body.
- The analyzed APK contains a complete bytecode body for com.google.crypto.tink.subtle.PrfAesCmac.compute(byte[], int) returning byte[].
- The supplied bytecode establishes direct Cipher.init(int, Key) and Cipher.doFinal(byte[]) invocations on the same local Cipher receiver in compute.
- The consulted CipherSpec rule governs javax.crypto.Cipher and defines an accepted order that begins with Get and has one or more Init events before its permitted finalization, streaming, or wrapping paths.
- The project directly declares androidx.security:security-crypto:1.1.0, and the recorded resolved dependency graph lists a transitive com.google.crypto.tink:tink-android:1.8.0 candidate beneath it.
- com.google.crypto.tink:tink-android:1.8.0 is likely the dependency family associated with the reported PrfAesCmac class, but the supplied evidence does not establish exact artifact-to-class ownership.
- The supplied evidence does not establish the particular CrySL event trace or immutable rule revision used by the reporting detector.

## Forward compatibility

**Status:** `preserved`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005, CLM-006, CLM-007

**Strategy:** Do not upgrade, override, or constrain the candidate transitive Tink version. A dependency change would require authoritative evidence that the exact artifact owning PrfAesCmac is defective at its packaged version and fixed in a later compatible release; neither ownership nor such a defect/fix relationship is established here.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/crypto/Cipher.html) — Documents the JCA `Cipher` contract and safe usage semantics discussed above.
- [official](https://docs.oracle.com/en/java/javase/27/security/java-cryptography-architecture-jca-reference-guide.html) — Documents the JCA lifecycle and interoperability guidance discussed above.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Cipher.crysl) — The exact quoted clauses are `SPEC javax.crypto.Cipher` and `Get, Init+, AADUpdate*, WKB+ | (FINWOU | (Update+, DoFinal))+`; the declared event method names and constrained event forms are as stated above.
