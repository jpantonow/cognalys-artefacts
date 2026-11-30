<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `init`

**Project:** `org.primftpd.debug_71.apk`  
**Class:** `org.apache.sshd.common.cipher.BaseRC4Cipher`  
**Specification:** `SecretKeySpecSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `incomplete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of AES,HMACSHA256,HMACSHA384,HMACSHA512,HMAC-SHA256,HMAC/SHA256,HMAC-SHA384,HMAC/SHA384,HMAC/SHA512,HMAC-SHA512 but found ARCFOUR

## Confirmed cause

The SecretKeySpec call receives ARCFOUR, which the reported detector rejects, and the joined Cipher finding reports RC4 rejected by its transformation constraint. These names implement the same RC4 cipher; replacing only the key algorithm would not repair the SSH implementation. [C1, C2, C4, SRC-001, SPEC-001, SPEC-002]

## Confirmed facts

- The target constructor passes ARCFOUR and RC4 as arguments to its superclass constructor.
- The runtime measurement recorded ARCFOUR at the SecretKeySpec call in one reporting run, with one distinct key-material fingerprint reported.
- SecretKeySpec copies the supplied byte material and does not generally verify its suitability for the named algorithm.
- ARCFOUR is a standard Java secret-key algorithm name for RC4, although it is outside the supplied rule's algorithm list.
- The target ignores its iv parameter. Exceptions caught inside its try block clear cipher and are rethrown; the preceding resize call is outside that block.
- RFC 8758 prohibits Arcfour and RC4 in SSH, including the RFC 4345 variants.

## Unsupported hypotheses

None reported.

## Missing evidence

- What produced the key material in the observed invocation, and was it prepared or randomized?
- Did the observed invocation come from the zero-filled availability probe, an SSH session, or another caller?
- What transformation value reached Cipher.getInstance, and is it admitted by the applicable transformation utility?
- How does the rule evaluate offset and len for the two-argument SecretKeySpec constructor?
- What provider, peer and downstream cipher behavior apply on the relevant runtime path?

## Predicate assessment

### `The SecretKeySpec algorithm argument is admitted by the rule.` — violated (the requirement does not hold)

Evidence IDs: RUN-001, SPEC-001. The runtime measurement records ARCFOUR at the governed call; it is not among the four algorithm values in the verified rule.

### `Each governed SecretKeySpec object is constructed using one of the specified constructor events.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The target contains one two-argument javax.crypto.spec.SecretKeySpec construction, matching event c1.

### `The key material passed to SecretKeySpec is not a String.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, CALLEE-002, SPEC-001. The constructor receives the result of resizing a byte array; resize returns a byte array.

### `The key material passed to SecretKeySpec is prepared or randomized.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, CALLEE-002, RUN-001, SPEC-001. The method receives key bytes from its caller and may truncate them; the supplied evidence does not establish their origin for the observed call. One fingerprint in one reporting run does not establish cross-run constancy.

### `The key-material length satisfies length[keyMaterial] >= offset + len.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The two-argument constructor does not bind offset and len, and the supplied rule does not explain how this constraint is evaluated for that event.

### `The Cipher transformation is admitted by CipherTransformationUtil.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, CALLEE-003, SPEC-002. The constructor passes RC4 to the superclass, but the supplied superclass field initialization and the actual transformation reaching getCipher are not established. The utility's complete admitted set is also not supplied.

### `The tracked Cipher follows the complete CipherSpec processing protocol.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, CALLEE-003, SPEC-002. The method obtains, initializes and updates a cipher, but later use of the stored cipher and any finalization or wrapping are outside the supplied target scope.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not substitute AES for RC4 inside the SSH RC4 implementation. A policy decision about retiring RC4 support and the negotiation code needed to do so are required.

- The target constructor passes ARCFOUR and RC4 as arguments to its superclass constructor.
- The runtime measurement recorded ARCFOUR at the SecretKeySpec call in one reporting run, with one distinct key-material fingerprint reported.
- ARCFOUR is a standard Java secret-key algorithm name for RC4, although it is outside the supplied rule's algorithm list.
- RFC 8758 prohibits Arcfour and RC4 in SSH, including the RFC 4345 variants.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C1, C2, C4, C6

**Strategy:** Do not substitute AES for RC4 inside the SSH RC4 implementation. A policy decision about retiring RC4 support and the negotiation code needed to do so are required.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/SecretKeySpec.html) — SecretKeySpec constructs a raw secret-key representation without checking whether the bytes are suitable for the named algorithm.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — ARCFOUR is a standard secret-key algorithm name for RC4.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SecretKeySpec.crysl) — The rule declares two SecretKeySpec construction events and a four-value algorithm constraint.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/serialized-form.html) — The documented serialized form has algorithm and key fields.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Cipher.html) — Java SE 25 requires support for particular AES cipher transformations.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Mac.html) — Java SE 25 requires support for HmacSHA256; a MAC is not a cipher.
- [official](https://mina.apache.org/sshd-project/index.html) — Apache MINA SSHD is a Java SSH client and server library.
- [official](https://www.rfc-editor.org/rfc/rfc4253.html#section-6.3) — SSH arcfour was originally optional and used a 128-bit key.
- [official](https://datatracker.ietf.org/doc/html/rfc4345#section-4) — The variants use 128-bit and 256-bit keys, respectively, and discard the first 1,536 keystream bytes.
- [official](https://www.rfc-editor.org/rfc/rfc8758.html) — Arcfour and RC4 must not be used in SSH, including the ciphers specified in RFC 4345.
