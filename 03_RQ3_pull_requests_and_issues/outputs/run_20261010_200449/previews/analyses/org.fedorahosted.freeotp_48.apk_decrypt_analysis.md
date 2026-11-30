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
- **Runtime security impact:** `unknown`
- **Scope:** `complete`
- **Generation:** `blocked`
- **Publication:** `eligible_after_validation`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of AES,DiffieHellman,DH,OAEP,PBEWithHmacSHA224AndAES_128,PBEWithHmacSHA256AndAES_128,PBEWithHmacSHA384AndAES_128,PBEWithHmacSHA512AndAES_128,PBEWithHmacSHA224AndAES_256,PBEWithHmacSHA256AndAES_256,PBEWithHmacSHA384AndAES_256,PBEWithHmacSHA512AndAES_256 but found GCM

## Confirmed cause

The reported constraint failure is the rule's documented known-false-positive shape: the detector reports GCM, a JCA-standard AlgorithmParameters name omitted from the rule's fixed allow-list. Altering the application to use an allow-listed name would not be a justified security repair and could alter persisted encrypted-key parameter compatibility.

## Confirmed facts

- `EncryptedKey.decrypt` obtains an `AlgorithmParameters` instance from a local `algorithm` value, initializes that instance with `mParameters`, and then supplies that initialized object to Cipher decryption initialization.
- The applicable CrySL rule governs `java.security.AlgorithmParameters` and represents the order `Get → Init → GetEncoded?`, with an allow-list constraint on the first `getInstance` argument and an abstract preparation requirement for byte-array initialization.
- For the normal `EncryptedKey.encrypt` construction path, the object stores the encryption Cipher's algorithm in `mCipher` and its encoded parameters in `mParameters`.
- The CrySL rule's omission of `GCM` does not establish that `GCM` is invalid under JCA or unsupported by the runtime provider.
- The supplied test source expresses round-trip expectations for `EncryptedKey.encrypt` followed by `EncryptedKey.decrypt`, but the supplied evidence does not provide test execution results.

## Unsupported hypotheses

None reported.

## Missing evidence

- What exact algorithm string does `cipher.getParameters().getAlgorithm()` return on each runtime provider and execution path?
- Does the selected runtime provider accept the saved `mParameters` bytes when initializing the newly created `AlgorithmParameters` object?
- Does the CrySL analysis engine recognize the `cipher.getParameters().getEncoded()` to `mParameters` to `ap.init(mParameters)` flow as producing or satisfying `preparedAlg[mParameters, algorithm]`?
- Can Gson-deserialized or restored `EncryptedKey` instances contain `mCipher` or `mParameters` values not produced by the current `encrypt` method?
- Which Android security provider and provider ordering apply on deployed devices?

## Predicate assessment

### `The `AlgorithmParameters` object obtained by `AlgorithmParameters.getInstance(algorithm)` is initialized by `ap.init(mParameters)` before it is supplied to `cipher.init(Cipher.DECRYPT_MODE, key, ap)`.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. Within `EncryptedKey.decrypt`, the local `ap` is assigned from `AlgorithmParameters.getInstance(algorithm)`, then initialized with `mParameters`, then passed to the later Cipher initialization call. This establishes the relevant `Get → Init` order for that same `AlgorithmParameters` receiver; `GetEncoded` is optional in the rule.

### `The algorithm argument bound at `AlgorithmParameters.getInstance(algorithm)` belongs to the CrySL rule's fixed allow-list.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source passes a local variable named `algorithm`, derived from `cipher.getParameters().getAlgorithm()`, rather than an allow-listed literal. The supplied source does not independently establish the resulting value for every `decrypt` execution, and the reported detector value cannot be used as decision evidence. The rule's list excludes `GCM`, but that alone does not establish the bound source value.

### `The byte array supplied to `ap.init(mParameters)` has the CrySL-required `preparedAlg[mParameters, algorithm]` fact.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source establishes that `mParameters` is assigned from `cipher.getParameters().getEncoded()` on the normal `encrypt` construction path and later passed to `ap.init(mParameters)`. It does not establish the detector-defined `preparedAlg` fact or a recognized fact-producing flow. The specification states that this abstract predicate is not a JCA runtime check and does not define its operational production semantics.

### `The provider selected at runtime supplies the requested `AlgorithmParameters` implementation and accepts the actual `mParameters` encoding.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-001. `AlgorithmParameters.getInstance` is provider-resolved and `init(byte[])` can reject unacceptable encoded data. The supplied evidence identifies neither the selected provider nor the executed encoded bytes and initialization outcome.

### `The CrySL protocol requires no `AlgorithmParameters.getEncoded` event after this initialization.` — confirmed (the requirement holds)

Evidence IDs: SPEC-001. The rule expresses `GetEncoded?`, making the represented encoding event optional after `Get → Init`. No `ap.getEncoded` call is needed to satisfy this ordering requirement.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `False`

**Safe strategy:** Retain the current GCM-based AlgorithmParameters handling. If rule policy is maintained separately, align the AlgorithmParameters allow-list with the documented JCA-standard GCM name rather than changing application code to satisfy the obsolete fixed allow-list.

- `EncryptedKey.decrypt` obtains an `AlgorithmParameters` instance from a local `algorithm` value, initializes that instance with `mParameters`, and then supplies that initialized object to Cipher decryption initialization.
- The applicable CrySL rule governs `java.security.AlgorithmParameters` and represents the order `Get → Init → GetEncoded?`, with an allow-list constraint on the first `getInstance` argument and an abstract preparation requirement for byte-array initialization.
- The CrySL rule's omission of `GCM` does not establish that `GCM` is invalid under JCA or unsupported by the runtime provider.

## Forward compatibility

**Status:** `preserved`

Claim IDs: CLM-001, CLM-002, CLM-005

**Strategy:** Retain the current GCM-based AlgorithmParameters handling. If rule policy is maintained separately, align the AlgorithmParameters allow-list with the documented JCA-standard GCM name rather than changing application code to satisfy the obsolete fixed allow-list.

## External sources

- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/security/AlgorithmParameters.html) — `AlgorithmParameters` is an opaque parameter container that must be initialized before use; its encoded forms are provider/algorithm-format dependent as documented by its API methods.
- [official](https://docs.oracle.com/en/java/javase/26/docs/specs/security/standard-names.html) — `GCM` is listed as a standard `AlgorithmParameters` algorithm name; standard names are case-insensitive and implementations may support additional names.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/AlgorithmParameters.crysl) — The rule is declared for `java.security.AlgorithmParameters`, matches the listed `getInstance`, `init`, and `getEncoded` forms, and applies its fixed membership condition to the first `getInstance` argument binding.
- [official](https://developer.android.com/reference/java/security/AlgorithmParameters?authuser=513&utm_source=openai) — Android documents `GCM` support for `AlgorithmParameters` beginning with API level 22.
- [official](https://developer.android.com/reference/javax/crypto/spec/GCMParameterSpec) — `GCMParameterSpec` is available from Android API level 19 and carries GCM tag length and IV information.
- [official](https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html) — Ordinary imports make named types available by simple name; they do not declare an `algorithm` variable, field, or parameter.
