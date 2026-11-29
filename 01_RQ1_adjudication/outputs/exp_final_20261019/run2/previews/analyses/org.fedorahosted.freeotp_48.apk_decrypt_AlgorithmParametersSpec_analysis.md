<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `decrypt`

**Project:** `org.fedorahosted.freeotp_48.apk`  
**Class:** `org.fedorahosted.freeotp.encryptor.EncryptedKey`  
**Specification:** `AlgorithmParametersSpec`  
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
- **Publication:** `eligible_after_validation`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of AES,DiffieHellman,DH,OAEP,PBEWithHmacSHA224AndAES_128,PBEWithHmacSHA256AndAES_128,PBEWithHmacSHA384AndAES_128,PBEWithHmacSHA512AndAES_128,PBEWithHmacSHA224AndAES_256,PBEWithHmacSHA256AndAES_256,PBEWithHmacSHA384AndAES_256,PBEWithHmacSHA512AndAES_256 but found GCM

## Confirmed cause

Matched documented false-positive shape: the verified CrySL constraint excludes the JCA-standard `AlgorithmParameters` name `GCM`; the source requests that name at the governed call. This is a fixed-rule allow-list/API-name mismatch rather than a source-level unsafe-algorithm cause. [CLM-002, CLM-003, CLM-004, CLM-006]

## Confirmed facts

- EncryptedKey.decrypt contains a governed java.security.AlgorithmParameters sequence that obtains an AlgorithmParameters instance with algorithm and then initializes that same instance with mParameters.
- The algorithm argument at the governed call is derived in decrypt from cipher.getParameters().getAlgorithm().
- GCM reached the governed call at EncryptedKey.java:54 in the recorded runtime measurements.
- GCM is outside the fixed algorithm allow-list required by the verified AlgorithmParameters CrySL rule.
- The CrySL algorithm-membership constraint is a detector constraint and does not by itself establish JCA provider support, successful parameter decoding, or cryptographic security of the enclosing construction.
- Current Java SE standard algorithm-name documentation includes GCM under AlgorithmParameters.

## Unsupported hypotheses

- The source establishes a byte flow from cipher parameter encoding into ap.init but does not establish the CrySL preparedAlg predicate for that byte array.

## Missing evidence

- Whether the mParameters byte provenance is recognized by CrySL as preparedAlg for the algorithm used by ap.init.
- Which JCA provider and provider ordering apply on each relevant deployment.
- Whether the deployed provider accepts and decodes the stored parameter encoding for the measured GCM algorithm value.
- Whether serialized EncryptedKey data created on one provider or platform release remains decodable on every supported provider or release.

## Predicate assessment

### `The algorithm argument supplied to the governed AlgorithmParameters.getInstance call is a member of the CrySL rule's fixed allow-list.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The governed call is AlgorithmParameters.getInstance(algorithm). Runtime measurement recorded GCM at that call, while the verified CrySL allow-list does not include GCM.

### `The represented AlgorithmParameters Get event occurs before the represented Init event on the same AlgorithmParameters object.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. decrypt creates ap with AlgorithmParameters.getInstance(algorithm) and subsequently invokes ap.init(mParameters). The specification protocol requires Get before Init and makes GetEncoded optional.

### `The byte array supplied to AlgorithmParameters.init has the CrySL-required preparedAlg fact for the bound algorithm.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source passes mParameters to ap.init(mParameters), and mParameters is assigned from cipher.getParameters().getEncoded() in the constructor. However, the supplied evidence does not establish that this producing expression is recognized by the CrySL engine as a producer of preparedAlg for the AlgorithmParameters object and algorithm used in decrypt. The rule states that preparedAlg is an abstract detector fact rather than a documented JCA runtime condition.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `False`

**Safe strategy:** Do not replace the `GCM` argument with an allow-listed algorithm: the stored `mParameters` bytes are GCM parameter encodings carried through the backup/restore path, and no evidence establishes that an AES/DH/OAEP/PBE `AlgorithmParameters` instance can decode them. Retain the standard `GCM` request; remediation, if pursued, belongs in the obsolete CrySL allow-list rather than in this application call site.

- EncryptedKey.decrypt contains a governed java.security.AlgorithmParameters sequence that obtains an AlgorithmParameters instance with algorithm and then initializes that same instance with mParameters.
- The algorithm argument at the governed call is derived in decrypt from cipher.getParameters().getAlgorithm().
- GCM reached the governed call at EncryptedKey.java:54 in the recorded runtime measurements.
- GCM is outside the fixed algorithm allow-list required by the verified AlgorithmParameters CrySL rule.
- The CrySL algorithm-membership constraint is a detector constraint and does not by itself establish JCA provider support, successful parameter decoding, or cryptographic security of the enclosing construction.
- Current Java SE standard algorithm-name documentation includes GCM under AlgorithmParameters.

## Forward compatibility

**Status:** `preserved`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005, CLM-006

**Strategy:** Do not replace the `GCM` argument with an allow-listed algorithm: the stored `mParameters` bytes are GCM parameter encodings carried through the backup/restore path, and no evidence establishes that an AES/DH/OAEP/PBE `AlgorithmParameters` instance can decode them. Retain the standard `GCM` request; remediation, if pursued, belongs in the obsolete CrySL allow-list rather than in this application call site.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/AlgorithmParameters.html) — `AlgorithmParameters` is an opaque algorithm-parameter container, is obtained through `getInstance`, is initialized once through `init`, and supports encodings and parameter specifications.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Current Java SE standard names include `GCM` for `AlgorithmParameters`.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/GCMParameterSpec.html) — `GCMParameterSpec` represents GCM IV and tag-length parameters and has existed since Java 7.
- [primary](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf) — GCM requires IV uniqueness for a given key.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Current Oracle-provider documentation lists `GCM` under SunJCE `AlgorithmParameters`.
- [official](https://docs.oracle.com/javase/8/docs/technotes/guides/security/StandardNames.html) — The Java 8 standard-name documentation did not list `GCM` as an `AlgorithmParameters` standard name.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/AlgorithmParameters.crysl) — The rule scopes itself to `java.security.AlgorithmParameters`, matches the stated `getInstance` event forms, and constrains the bound `algorithm` value to its fixed listed set, which omits `GCM`.
- [official](https://docs.oracle.com/javase/specs/jls/se26/jls26.pdf) — The supplied imports do not establish a declaration or type for `algorithm`.
- [official](https://developer.android.com/reference/java/security/AlgorithmParameters) — If the call is `AlgorithmParameters.getInstance`, the argument is an algorithm-name `String`.
- [official](https://developer.android.com/reference/javax/crypto/Cipher) — If the call is `Cipher.getInstance`, the argument is a transformation-name `String`, rather than the API parameter named `algorithm`.
