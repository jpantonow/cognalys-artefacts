<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `hmac_sha`

**Project:** `org.cry.otp_31.apk`  
**Class:** `org.cry.otp.TOTP`  
**Specification:** `SecretKeySpecSpec`  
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
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of AES,HMACSHA256,HMACSHA384,HMACSHA512,HMAC-SHA256,HMAC/SHA256,HMAC-SHA384,HMAC/SHA384,HMAC/SHA512,HMAC-SHA512 but found RAW

## Confirmed cause

Matched documented false-positive shape: a valid SecretKeySpec API-boundary construction uses the RAW key-format label, which lies outside the rule's narrow keyAlgorithm allow-list. The source-level constraint is literal, but the rule's classification is not a source defect requiring an edit.

## Confirmed facts

- TOTP.hmac_sha constructs a javax.crypto.spec.SecretKeySpec from keyBytes and the literal "RAW".
- The applicable SecretKeySpecSpec rule constrains the keyAlgorithm constructor argument to four spelled values: AES, HmacSHA256, HmacSHA384, and HmacSHA512.
- The keyAlgorithm constraint is not met at the reviewed construction because the source literal and observed runtime value are RAW rather than one of the rule's four listed values.
- The SecretKeySpec key material at the reviewed construction has the statically declared type byte[], rather than java.lang.String.
- TOTP.gen derives the constructor's keyBytes argument by converting its key string through hexStr2Bytes.
- The constructed key is used as the key supplied to the Mac instance before hmac.doFinal(text) computes the returned HMAC bytes.
- The TOTP test source invokes TOTP.gen with shaType values 0, 1, and 2 and asserts specified TOTP outputs.

## Unsupported hypotheses

None reported.

## Missing evidence

- What exact detector facts, sources, and propagation rules satisfy preparedKeyMaterial[keyMaterial] or randomized[keyMaterial]?
- How does the rule evaluate offset and len for c1, whose two-argument constructor pattern does not bind either variable?
- Which crypto provider is used at runtime, and does it accept the key labeled "RAW" for each Mac algorithm that TOTP.gen can select?
- Whether changing the SecretKeySpec algorithm-label argument would preserve application behavior or interoperability is not established by the supplied rule, source, or provider evidence.

## Predicate assessment

### `The governed two-argument javax.crypto.spec.SecretKeySpec construction event occurs exactly once in hmac_sha before the constructed key is passed to Mac.init.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. TOTP imports javax.crypto.spec.SecretKeySpec and hmac_sha contains one two-argument construction, assigned to macKey, followed by hmac.init(macKey). The applicable specification permits the two-argument c1 event and requires exactly one construction event through ORDER Con.

### `The SecretKeySpec keyAlgorithm argument is one of "AES", "HmacSHA256", "HmacSHA384", or "HmacSHA512".` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source passes the literal "RAW" as the second argument to SecretKeySpec, and runtime measurement recorded RAW reaching that call. RAW is not one of the four literals in the supplied rule condition.

### `The SecretKeySpec key material is not a java.lang.String.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The hmac_sha parameter keyBytes is declared byte[], and that parameter is passed as the first argument to SecretKeySpec. The rule requires neverTypeOf[keyMaterial, java.lang.String].

### `The SecretKeySpec key material satisfies length[keyMaterial] >= offset + len under the rule's semantics for the two-argument constructor event.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source establishes use of c1, but c1 does not bind offset or len. The supplied rule declares those variables and applies the shared length predicate, without defining their values or evaluation for c1. Therefore the supplied evidence cannot decide this rule predicate.

### `The SecretKeySpec key material is recognized as preparedKeyMaterial or randomized by the supplied rule's predicate semantics.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, CALL-001. The source shows keyBytes is supplied by TOTP.gen as hexStr2Bytes(key), but the rule does not define preparedKeyMaterial or randomized, their producers, or propagation semantics. The source does not establish that the resulting bytes satisfy either detector-recognized predicate.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not relabel the SecretKeySpec key-algorithm argument solely to satisfy this narrow rule allow-list. Preserve the existing RFC-reference TOTP construction, which uses the RAW key-format label while selecting the MAC algorithm separately; any future provider-specific change would require compatibility review rather than a mechanical label substitution.

- TOTP.hmac_sha constructs a javax.crypto.spec.SecretKeySpec from keyBytes and the literal "RAW".
- The applicable SecretKeySpecSpec rule constrains the keyAlgorithm constructor argument to four spelled values: AES, HmacSHA256, HmacSHA384, and HmacSHA512.
- The keyAlgorithm constraint is not met at the reviewed construction because the source literal and observed runtime value are RAW rather than one of the rule's four listed values.
- The constructed key is used as the key supplied to the Mac instance before hmac.doFinal(text) computes the returned HMAC bytes.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLAIM-001, CLAIM-002, CLAIM-003, CLAIM-007

**Strategy:** Do not relabel the SecretKeySpec key-algorithm argument solely to satisfy this narrow rule allow-list. Preserve the existing RFC-reference TOTP construction, which uses the RAW key-format label while selecting the MAC algorithm separately; any future provider-specific change would require compatibility review rather than a mechanical label substitution.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/SecretKeySpec.html) — `SecretKeySpec` is intended for raw byte-representable secret keys without parameters; `RAW` is returned as the key format; constructors do not validate algorithm-specific key requirements; algorithm-specific key-specification classes are indicated where such validation is required.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — `RAW` is a key encoding for raw key bytes; standard names are not case-sensitive; Java SE and third-party provider support and aliases may differ.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SecretKeySpec.crysl) — The rule is scoped to `javax.crypto.spec.SecretKeySpec`, lists two constructor events, and applies the quoted algorithm, length, type, and provenance conditions.
- [official](https://www.rfc-editor.org/rfc/rfc6238.html) — TOTP is based on HOTP; the RFC permits HMAC-SHA-256 and HMAC-SHA-512 and its example Java code uses `RAW` as the `SecretKeySpec` algorithm string while separately choosing the MAC algorithm.
- [official](https://www.rfc-editor.org/rfc/rfc4226.html) — HOTP uses HMAC-SHA-1 with a shared secret and moving factor.
