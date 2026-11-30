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

The reported constraint is a documented rule-policy/API-name mismatch: the source requests GCM at the governed AlgorithmParameters.getInstance call, while the rule's fixed allow-list omits GCM despite GCM being a standard AlgorithmParameters name. This matches the rule's known false-positive shape, not a repository defect requiring a source edit.

## Confirmed facts

- EncryptedKey.decrypt contains a governed java.security.AlgorithmParameters.getInstance(algorithm) call followed by ap.init(mParameters).
- The value measured at the governed AlgorithmParameters.getInstance call was GCM in 12 reported application runs.
- The AlgorithmParametersSpec rule permits only its fixed listed algorithm names at Get, and that list omits GCM.
- The established rule nonconformance is the fixed allow-list constraint on the measured GCM value, not a demonstrated failure of AlgorithmParameters initialization or parameter decoding.
- Current Java SE standard algorithm-name documentation includes GCM as an AlgorithmParameters algorithm name, but this does not establish support by the application's deployed Android provider configuration.
- The source preserves Cipher-produced encoded parameters in mParameters and uses them to initialize a new AlgorithmParameters object during decrypt.
- EncryptedKeyTest contains direct round-trip calls to EncryptedKey.encrypt followed by EncryptedKey.decrypt and assertions over recovered key material or plaintext bytes.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the deployed Android provider supplies AlgorithmParameters for GCM and accepts the encoded mParameters bytes.
- Whether all persisted EncryptedKey instances were created by the current encrypt path or may contain parameter encodings from another app or provider version.
- Whether Cipher-derived parameter bytes satisfy the analyzer's undefined preparedAlg predicate.
- Whether the selected Cipher and AlgorithmParameters providers preserve compatible algorithm names and primary parameter encodings across encryption and decryption environments.
- Whether GCM IV uniqueness is maintained for each encryption key; this is a GCM-use property not settled by the AlgorithmParameters allow-list evidence.

## Predicate assessment

### `The governed AlgorithmParameters.getInstance call uses an algorithm value included in the rule's fixed allow-list.` — violated (the requirement does not hold)

Evidence IDs: RUN-001, SPEC-001. The executed governed call at EncryptedKey.java:54 received the value "GCM". The verified rule's allow-list does not include "GCM".

### `A represented AlgorithmParameters Get event occurs before initialization of that same AlgorithmParameters object.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. decrypt obtains ap through AlgorithmParameters.getInstance(algorithm) and subsequently calls ap.init(mParameters). The rule protocol requires Get before Init.

### `The byte array supplied to AlgorithmParameters.init(byte[]) satisfies the rule's abstract preparedAlg[params, algorithm] requirement.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source supplies mParameters to ap.init(mParameters), and mParameters is populated from cipher.getParameters().getEncoded() during construction. However, the rule does not define how preparedAlg is produced, and the supplied evidence does not establish that this Cipher-derived encoding is detector-recognized preparedAlg material for the dynamically selected AlgorithmParameters algorithm.

### `The AlgorithmParameters receiver at the governed getInstance call is java.security.AlgorithmParameters.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. EncryptedKey imports java.security.AlgorithmParameters and directly invokes AlgorithmParameters.getInstance(algorithm). The verified rule governs that type.

### `The optional GetEncoded event is not required after the represented AlgorithmParameters Init event.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The rule protocol is Get → Init → GetEncoded?, where the question mark makes GetEncoded optional. The reviewed decrypt method has no getEncoded call on ap after ap.init(mParameters).

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `False`

**Safe strategy:** Retain the GCM AlgorithmParameters request and the Cipher-produced parameter encoding. Do not substitute a listed name such as AES merely to satisfy the obsolete fixed allow-list, because that would not represent the persisted GCM parameters. Treat this as a rule-policy/API-name mismatch; any correction belongs in the detector rule baseline rather than in this repository's encryption path.

- EncryptedKey.decrypt contains a governed java.security.AlgorithmParameters.getInstance(algorithm) call followed by ap.init(mParameters).
- The value measured at the governed AlgorithmParameters.getInstance call was GCM in 12 reported application runs.
- The AlgorithmParametersSpec rule permits only its fixed listed algorithm names at Get, and that list omits GCM.
- Current Java SE standard algorithm-name documentation includes GCM as an AlgorithmParameters algorithm name, but this does not establish support by the application's deployed Android provider configuration.
- The source preserves Cipher-produced encoded parameters in mParameters and uses them to initialize a new AlgorithmParameters object during decrypt.

## Forward compatibility

**Status:** `preserved`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-005, CLM-006

**Strategy:** Retain the GCM AlgorithmParameters request and the Cipher-produced parameter encoding. Do not substitute a listed name such as AES merely to satisfy the obsolete fixed allow-list, because that would not represent the persisted GCM parameters. Treat this as a rule-policy/API-name mismatch; any correction belongs in the detector rule baseline rather than in this repository's encryption path.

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
