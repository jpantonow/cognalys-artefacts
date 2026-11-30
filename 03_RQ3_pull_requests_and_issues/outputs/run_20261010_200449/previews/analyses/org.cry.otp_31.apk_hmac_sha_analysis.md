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

The reported constraint is a literal mismatch between the rule's narrow algorithm allow-list and the source literal "RAW"; it matches the rule's documented false-positive shape for otherwise valid SecretKeySpec-boundary use of an algorithm name outside that list, rather than establishing a repository security-policy defect [CLM-001, CLM-002, CLM-003].

## Confirmed facts

- TOTP.hmac_sha imports and constructs javax.crypto.spec.SecretKeySpec using the two-argument form new SecretKeySpec(keyBytes, "RAW").
- The verified SecretKeySpecSpec rule governs javax.crypto.spec.SecretKeySpec two-argument and four-argument constructor events and requires its stated algorithm, length, type, and provenance predicates.
- The rule's stated keyAlgorithm allow-list contains AES, HmacSHA256, HmacSHA384, and HmacSHA512, while the reviewed constructor's second argument is the literal "RAW".
- Within hmac_sha, the Mac is obtained using crypto, initialized with macKey, and used to authenticate text with doFinal.
- TOTP.gen supplies keyBytes by converting its key String through hexStr2Bytes before calling hmac_sha.
- The supplied rule source does not define how offset and len are bound when evaluating its length predicate for the two-argument c1 event.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which detector facts, built-ins, or other rules establish preparedKeyMaterial or randomized for the byte[] reaching SecretKeySpec.
- How the CrySL implementation evaluates the declared offset and len variables for the two-argument c1 event.
- Whether the runtime JCA provider accepts the "RAW"-associated SecretKeySpec in each Mac.init use selected by crypto.
- Whether all feasible callers of public TOTP.gen provide non-null, non-empty key material; this is relevant to the documented constructor preconditions but is not established by the supplied source.

## Predicate assessment

### `The governed construction is an invocation of javax.crypto.spec.SecretKeySpec using one of the rule's two declared constructor forms.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. TOTP imports javax.crypto.spec.SecretKeySpec and constructs it with two arguments: keyBytes and the literal "RAW". The verified rule governs the two-argument SecretKeySpec(keyMaterial, keyAlgorithm) event c1.

### `Exactly one governed SecretKeySpec construction event occurs on the shown execution path of TOTP.hmac_sha.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The method body contains one SecretKeySpec construction, with no branch or loop around it. The rule's protocol permits exactly one of c1 or c2.

### `The SecretKeySpec keyAlgorithm argument is a member of the rule's stated allow-list: AES, HmacSHA256, HmacSHA384, or HmacSHA512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The two-argument constructor receives the literal "RAW", which is not one of the four values stated in the verified rule.

### `The key material supplied to the SecretKeySpec constructor is not a java.lang.String.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The constructor's first argument is keyBytes, declared as byte[].

### `The key material satisfies the rule's length[keyMaterial] >= offset + len relation.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The invocation uses c1, but the rule declares offset and len without binding them in c1. The supplied specification explicitly does not resolve evaluation of this relation for c1; source also does not establish all feasible keyBytes lengths.

### `The key material is recognized by the detector as preparedKeyMaterial or randomized.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. keyBytes is passed to the constructor, but the supplied rule does not define the preparedKeyMaterial or randomized predicates, their producers, or their propagation semantics. The supplied source does not provide detector-recognized evidence for either predicate.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not generate a source change for this finding. Retain the existing constructor usage unless a separate, applicable security-policy requirement establishes that the SecretKeySpec algorithm label must be changed and its provider/runtime behavior is validated for all supported Android targets.

- TOTP.hmac_sha imports and constructs javax.crypto.spec.SecretKeySpec using the two-argument form new SecretKeySpec(keyBytes, "RAW").
- The verified SecretKeySpecSpec rule governs javax.crypto.spec.SecretKeySpec two-argument and four-argument constructor events and requires its stated algorithm, length, type, and provenance predicates.
- The rule's stated keyAlgorithm allow-list contains AES, HmacSHA256, HmacSHA384, and HmacSHA512, while the reviewed constructor's second argument is the literal "RAW".
- Within hmac_sha, the Mac is obtained using crypto, initialized with macKey, and used to authenticate text with doFinal.
- The supplied evidence does not establish provider-specific acceptance of the constructed key for the downstream Mac operation.

## Forward compatibility

**Status:** `preserved`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-008

**Strategy:** Do not generate a source change for this finding. Retain the existing constructor usage unless a separate, applicable security-policy requirement establishes that the SecretKeySpec algorithm label must be changed and its provider/runtime behavior is validated for all supported Android targets.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/SecretKeySpec.html) — `SecretKeySpec` represents raw byte-based secret keys associated with an algorithm; it copies supplied material and does not validate algorithm-specific key validity.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — `RAW` is a raw-key-byte encoding format, while HmacSHA256/HmacSHA384/HmacSHA512 are listed HMAC algorithm names for specified service types.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/serialized-form.html) — The serialized form includes `algorithm` and `key` fields and uses serialVersionUID `6577238317307289933L`.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SecretKeySpec.crysl) — The rule is for `javax.crypto.spec.SecretKeySpec`, declares only two constructors, and applies the quoted `CONSTRAINTS` and `REQUIRES` clauses.
- [official](https://developer.android.com/reference/javax/crypto/spec/SecretKeySpec.html) — Android documents `SecretKeySpec` and its constructors from API level 1; the API diff records removal of `java.io.Serializable` between API levels 23 and 24.
- [official](https://developer.android.com/sdk/api_diff/24/changes/javax.crypto.spec.SecretKeySpec) — `java.io.Serializable` was removed from Android's `SecretKeySpec` API in the level-23 to level-24 diff.
