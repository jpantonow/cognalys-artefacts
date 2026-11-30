<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `<init>`

**Project:** `org.totschnig.myexpenses_858.apk`  
**Class:** `com.google.android.vending.licensing.AESObfuscator`  
**Specification:** `IvParameterSpecSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `confirmed`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

no randomized source of the iv given to IvParameterSpec(byte[]) was observed

## Confirmed cause

Both governed IvParameterSpec(byte[]) calls receive AESObfuscator.IV, a private static final array initialized from sixteen numeric literals. The rule requires randomized[iv], and no randomized producer or transformation supplies that value before either construction.

## Confirmed facts

- AESObfuscator imports javax.crypto.spec.IvParameterSpec and constructs two IvParameterSpec instances with the static IV field as their sole argument.
- The IV field is a private static final byte array initialized with sixteen numeric literals.
- The IvParameterSpecSpec rule applies to javax.crypto.spec.IvParameterSpec constructor forms, requires randomized[iv], and ensures preparedIV[this] after either matched constructor event.
- AESObfuscator configures one Cipher for ENCRYPT_MODE and one Cipher for DECRYPT_MODE using the AES/CBC/PKCS5Padding transformation, the same derived AES key, and separate IvParameterSpec objects constructed from the same IV field.
- AESObfuscator.obfuscate applies mEncryptor.doFinal to header, key, and original text bytes and Base64-encodes the result; unobfuscate Base64-decodes input and applies mDecryptor.doFinal before checking the header and key prefix.
- PreferenceObfuscator stores the result of Obfuscator.obfuscate in SharedPreferences and supplies stored values to Obfuscator.unobfuscate when reading.
- LicenceModule.provideObfuscator is a resolved repository caller that constructs AESObfuscator with a literal salt, application package name, and device ID.
- The supplied rule and target source do not by themselves establish a provider-specific IV policy, IV uniqueness per encryption and key, or the security outcome of the observed encryption flow.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which APIs, source patterns, transformations, and interprocedural summaries establish the rule's randomized[iv] predicate.
- Whether randomized[iv] refers to every byte, a selected subrange, a provenance label, or a runtime entropy property.
- How the rule's offset and len constraints apply to c1, which binds only iv.
- Which cryptographic provider implements AES/CBC/PKCS5Padding in the deployed environment and its accepted IV requirements.
- Whether the static IV is reused across distinct encryption operations under the same effective key scope at runtime.
- Whether existing stored SharedPreferences values must remain decryptable across any future change to IV handling.

## Predicate assessment

### `Each reviewed one-argument construction uses the governed javax.crypto.spec.IvParameterSpec(byte[]) constructor event.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. AESObfuscator imports javax.crypto.spec.IvParameterSpec and constructs new IvParameterSpec(IV) twice in its constructor. The verified rule defines this one-argument form as event c1.

### `The byte-array argument passed to each reviewed IvParameterSpec(byte[]) construction has randomized provenance as required by the rule.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. Both constructor calls receive IV. In the reviewed class, IV is a private static final byte array initialized directly with sixteen numeric literals; no randomized producer or transformation supplies this array before either use. This does not establish runtime cryptographic properties beyond the rule's required static provenance predicate.

### `Each constructed IvParameterSpec object satisfies the rule's ensured preparedIV[this] predicate after its constructor event.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The verified rule ensures preparedIV[this] after either constructor event, and the reviewed constructions match the one-argument event.

### `Each reviewed IvParameterSpec construction conforms to the rule's constructor-event order.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The rule protocol permits one constructor event, c1 or c2, as Con. The reviewed source contains two independent c1-form constructions and no additional rule-governed event is required before either construction.

### `The rule's declared length[iv] >= offset + len constraint is satisfied for each reviewed one-argument constructor event.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The reviewed IV literal has sixteen elements, but the c1 event binds only iv. The verified rule does not establish how offset and len, which are unbound for c1, are to be interpreted for this constraint.

### `The rule's declared offset >= 0 constraint is satisfied for each reviewed one-argument constructor event.` — unknown (the evidence does not decide)

Evidence IDs: SPEC-001. No offset is supplied to the one-argument constructor, and the rule text does not define how its offset constraint applies to c1, whose declaration binds only iv.

### `The rule's declared len > 0 constraint is satisfied for each reviewed one-argument constructor event.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source supplies a sixteen-byte IV array, but c1 does not bind len and the rule text does not define how the len constraint applies to c1.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The byte-array argument passed to each reviewed IvParameterSpec(byte[]) construction has randomized provenance as required by the rule.**
  Both constructor calls receive IV. In the reviewed class, IV is a private static final byte array initialized directly with sixteen numeric literals; no randomized producer or transformation supplies this array before either use. This does not establish runtime cryptographic properties beyond the rule's required static provenance predicate.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Replace the fixed IV for newly encrypted values with a fresh randomized IV per encryption and carry the IV with each new ciphertext so decryption can recover it. Preserve a legacy-decryption path for pre-change SharedPreferences values that were encrypted with the fixed IV; the persisted/external format choice requires review before publication.

- AESObfuscator imports javax.crypto.spec.IvParameterSpec and constructs two IvParameterSpec instances with the static IV field as their sole argument.
- The IV field is a private static final byte array initialized with sixteen numeric literals.
- The IvParameterSpecSpec rule applies to javax.crypto.spec.IvParameterSpec constructor forms, requires randomized[iv], and ensures preparedIV[this] after either matched constructor event.
- AESObfuscator configures one Cipher for ENCRYPT_MODE and one Cipher for DECRYPT_MODE using the AES/CBC/PKCS5Padding transformation, the same derived AES key, and separate IvParameterSpec objects constructed from the same IV field.
- AESObfuscator.obfuscate applies mEncryptor.doFinal to header, key, and original text bytes and Base64-encodes the result; unobfuscate Base64-decodes input and applies mDecryptor.doFinal before checking the header and key prefix.
- PreferenceObfuscator stores the result of Obfuscator.obfuscate in SharedPreferences and supplies stored values to Obfuscator.unobfuscate when reading.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005, CLM-006

**Strategy:** Replace the fixed IV for newly encrypted values with a fresh randomized IV per encryption and carry the IV with each new ciphertext so decryption can recover it. Preserve a legacy-decryption path for pre-change SharedPreferences values that were encrypted with the fixed IV; the persisted/external format choice requires review before publication.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/IvParameterSpec.html) — `IvParameterSpec` represents an IV; its constructors copy supplied bytes or a selected range; `getIV()` returns a new array; it has been available since Java 1.4.
- [official](https://docs.oracle.com/en/java/javase/17/security/java-cryptography-architecture-jca-reference-guide.html) — An IV should be random; parameters used for encryption must be available for corresponding decryption; `AlgorithmParameters` can provide encodings for stored or transmitted parameters.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/crypto/Cipher.html) — For encryption/wrapping, a provider may generate required parameters if absent; they may be obtained with `getParameters()` or `getIV()`. For decryption/unwrapping, required parameters must be supplied.
- [official](https://developer.android.com/reference/javax/crypto/spec/IvParameterSpec) — Both constructors and `getIV()` are documented as available from Android API level 1.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/IvParameterSpec.crysl) — The rule is scoped to `javax.crypto.spec.IvParameterSpec`, declares one- and three-argument constructor-form events, requires `randomized[iv]`, declares length/range constraints, and ensures `preparedIV[this]`.
