<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `decrypt`

**Project:** `org.fedorahosted.freeotp_48.apk`  
**Class:** `org.fedorahosted.freeotp.encryptor.EncryptedKey`  
**Specification:** `AlgorithmParametersSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `UNCONFIRMED_FINDING`

## Interpretation

No root cause was confirmed. This may be a false positive, but it can also mean that required runtime or source evidence is missing.

## Evidence status

- **Cause:** `unknown`
- **Detector violation:** `not_confirmed`
- **Runtime security impact:** `unknown`
- **Scope:** `complete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of AES,DiffieHellman,DH,OAEP,PBEWithHmacSHA224AndAES_128,PBEWithHmacSHA256AndAES_128,PBEWithHmacSHA384AndAES_128,PBEWithHmacSHA512AndAES_128,PBEWithHmacSHA224AndAES_256,PBEWithHmacSHA256AndAES_256,PBEWithHmacSHA384AndAES_256,PBEWithHmacSHA512AndAES_256 but found GCM

## Confirmed cause

Matched documented false-positive shape: the rule constrains AlgorithmParameters.getInstance to a legacy fixed allow-list that excludes the standard GCM name used at the governed call; consequently, no source-level defect causing the reported constraint violation is established.

## Confirmed facts

- The verified CrySL rule governs java.security.AlgorithmParameters and models the protocol Get → Init → optional GetEncoded, with a fixed allow-list for the Get algorithm argument.
- EncryptedKey.decrypt directly invokes java.security.AlgorithmParameters.getInstance(algorithm), stores the result in ap, and invokes ap.init(mParameters).
- GCM reached the governed call at EncryptedKey.java:54 during each of the 12 reported runtime observations.
- The source records mParameters as encoded parameters from the Cipher used during EncryptedKey construction, but it does not establish the CrySL preparedAlg predicate for those bytes.
- GCM is documented as an AlgorithmParameters algorithm by the cited Java standard-names source, although that documentation does not establish support by every provider or deployment.
- Failure of this rule's fixed allow-list constraint does not by itself establish failed JCA initialization, provider incompatibility, or insecurity of the complete cryptographic construction.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether mParameters has the detector-recognized preparedAlg[mParameters, algorithm] predicate required by the CrySL rule.
- Which provider is selected for AlgorithmParameters.getInstance(algorithm) on relevant deployments and whether that provider accepts mParameters.
- Whether the observed GCM value originates from the constructor's AES/GCM Cipher parameters on every execution path; the runtime measurement establishes the value at the governed call but not its complete source expression provenance.
- Whether initialization and later Cipher decryption succeed for all persisted EncryptedKey instances and relevant deployment configurations.

## Predicate assessment

### `The algorithm argument at the governed AlgorithmParameters.getInstance call belongs to the CrySL rule's fixed allow-list.` — violated (the requirement does not hold)

Evidence IDs: RUN-001, SPEC-001. The runtime measurement records GCM as the value reaching EncryptedKey.java:54, while the verified rule's allow-list excludes GCM.

### `A represented Get event occurs before a represented Init event on the same AlgorithmParameters object in EncryptedKey.decrypt.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source creates ap with AlgorithmParameters.getInstance(algorithm) and subsequently invokes ap.init(mParameters) in source order.

### `The byte array supplied to ap.init satisfies the rule's required preparedAlg[mParameters, algorithm] predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source shows that mParameters is passed to ap.init and that it is assigned from cipher.getParameters().getEncoded() when an EncryptedKey is constructed, but no supplied evidence establishes detector-recognized production of preparedAlg for those bytes and the relevant algorithm.

### `The provider selected on each relevant deployment supplies AlgorithmParameters for the requested algorithm and accepts the supplied encoded bytes.` — unknown (the evidence does not decide)

Evidence IDs: RUN-001, SPEC-001, WEB-001. Provider selection and support are deployment-dependent. The supplied runtime measurement establishes the value reaching the governed call in observed runs, but does not establish provider identity or acceptance of mParameters across relevant deployments.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not alter the repository’s GCM use to satisfy this obsolete fixed allow-list. Retain the standard AlgorithmParameters name and, if rule maintenance is in scope elsewhere, update the upstream CrySL AlgorithmParameters rule to recognize GCM rather than substituting an allow-listed algorithm with different parameter semantics.

- The verified CrySL rule governs java.security.AlgorithmParameters and models the protocol Get → Init → optional GetEncoded, with a fixed allow-list for the Get algorithm argument.
- EncryptedKey.decrypt directly invokes java.security.AlgorithmParameters.getInstance(algorithm), stores the result in ap, and invokes ap.init(mParameters).
- GCM reached the governed call at EncryptedKey.java:54 during each of the 12 reported runtime observations.
- GCM is documented as an AlgorithmParameters algorithm by the cited Java standard-names source, although that documentation does not establish support by every provider or deployment.
- Failure of this rule's fixed allow-list constraint does not by itself establish failed JCA initialization, provider incompatibility, or insecurity of the complete cryptographic construction.

## Forward compatibility

**Status:** `preserved`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-005, CLM-006

**Strategy:** Do not alter the repository’s GCM use to satisfy this obsolete fixed allow-list. Retain the standard AlgorithmParameters name and, if rule maintenance is in scope elsewhere, update the upstream CrySL AlgorithmParameters rule to recognize GCM rather than substituting an allow-listed algorithm with different parameter semantics.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/AlgorithmParameters.html) — `AlgorithmParameters` is an opaque parameter representation, is created by `getInstance`, initialized once, and exports/imports encoded parameters through documented format-specific APIs.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — `GCM` is listed as an `AlgorithmParameters` algorithm, and standard names are case-insensitive.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/AlgorithmParameters.crysl) — The rule has `SPEC java.security.AlgorithmParameters`, matches the stated `getInstance`, `init`, and `getEncoded` call shapes, and constrains the bound `algorithm` to its listed set, which excludes `GCM`.
- [official](https://developer.android.com/reference/java/security/AlgorithmParameters) — Android documents `AlgorithmParameters` from API level 1 and documents `GCM` for `AlgorithmParameters` from API level 22.
- [official](https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html) — The supplied type imports do not declare a local variable, field, or parameter named `algorithm`.
