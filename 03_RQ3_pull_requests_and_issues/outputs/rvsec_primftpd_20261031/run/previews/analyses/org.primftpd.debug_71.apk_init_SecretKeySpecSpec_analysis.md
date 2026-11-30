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
- **Runtime security impact:** `non_security`
- **Scope:** `incomplete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of AES,HMACSHA256,HMACSHA384,HMACSHA512,HMAC-SHA256,HMAC/SHA256,HMAC-SHA384,HMAC/SHA384,HMAC/SHA512,HMAC-SHA512 but found ARCFOUR

## Confirmed cause

At BaseRC4Cipher.init, the governed SecretKeySpec constructor received ARCFOUR in an observed run, which violates SecretKeySpecSpec's explicit algorithm allow-list. The joined CipherSpec finding reports the same lifecycle's RC4 transformation as outside that rule's admitted transformation policy. The byte-array key type is established, but length and provenance are not part of these reported algorithm-constraint findings.

## Confirmed facts

- The reviewed source constructs javax.crypto.spec.SecretKeySpec with the two-argument form new SecretKeySpec(key, algorithm) in BaseRC4Cipher.init.
- The SecretKeySpec rule requires keyAlgorithm to be one of AES, HmacSHA256, HmacSHA384, or HmacSHA512; it also requires the stated length and non-String constraints and preparedKeyMaterial or randomized key material.
- ARCFOUR reached the governed SecretKeySpec call at BaseRC4Cipher.java:41 in one observed runtime reporting run.
- The key value passed to SecretKeySpec is a byte[] method parameter after the target method applies resize(key, bsize).
- RFC 8758 requires that the SSH encryption algorithm named arcfour and the ciphers specified by historic RFC 4345 not be used.

## Unsupported hypotheses

None reported.

## Missing evidence

- What declaration and initialization path supplies the algorithm expression at the governed constructor call?
- What values can algorithm take across all reachable executions of BaseRC4Cipher.init?
- What is the length of the key byte array at the constructor on relevant executions?
- How does SecretKeySpecSpec evaluate its length predicate for c1 when offset and len are unbound?
- What source produces the key byte array, and does detector-recognized preparedKeyMaterial or randomized provenance hold?
- Whether the observed Java ARCFOUR argument corresponds to an SSH wire-level historic arcfour algorithm in this application configuration.

## Predicate assessment

### `The governed SecretKeySpec construction uses the two-argument constructor event c1 with byte-array key material and an algorithm argument.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The target source imports javax.crypto.spec.SecretKeySpec and constructs new SecretKeySpec(key, algorithm) at the governed call. The specification defines c1 as SecretKeySpec(keyMaterial, keyAlgorithm).

### `The governed SecretKeySpec object's construction protocol contains exactly one constructor event for that object.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The expression new SecretKeySpec(key, algorithm) creates one new key-spec object through its constructor. The rule protocol admits one of c1 or c2 as the construction event.

### `The keyAlgorithm supplied to the governed SecretKeySpec constructor is one of the algorithm values admitted by the rule.` — violated (the requirement does not hold)

Evidence IDs: RUN-001, SPEC-001. During the reported runtime observation at BaseRC4Cipher.java:41, the algorithm value reaching the governed call was ARCFOUR. ARCFOUR is absent from both the rule's four stated values and the runtime detector's reported admitted values.

### `The key material supplied to the governed SecretKeySpec constructor is not a java.lang.String.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, CALLEE-002, SPEC-001. The target method declares key as byte[], passes it through resize, and passes that byte-array value to SecretKeySpec. The supplied resize definition also accepts and returns byte[].

### `The key material length satisfies length[keyMaterial] >= offset + len as required by the rule.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The target uses c1, for which the specification declares offset and len but does not bind them. The supplied evidence also does not establish the runtime key-array length reaching the constructor. The rule source therefore does not settle evaluation of this predicate for this call.

### `The key material supplied to the governed SecretKeySpec constructor has detector-recognized preparedKeyMaterial or randomized provenance.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, RUN-001, CALLEE-002. The target method receives key as a parameter and only resizes it before construction. The supplied rule does not define producers or propagation semantics for preparedKeyMaterial or randomized. The one-run runtime fingerprint observation does not establish the source provenance, preparation status, or randomization of the bytes.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not make a local substitution of AES for ARCFOUR/RC4 at either reported call: that would leave the RC4 cipher implementation and its key material inconsistent. Any future remediation must be a policy-approved SSH cipher-suite deprecation or migration that disables/removes legacy RC4 at its registration and negotiation points, selects a maintained interoperable alternative, and verifies the supported peer set. The supplied evidence does not identify those configuration points or establish a supported dependency upgrade path.

- The reviewed source constructs javax.crypto.spec.SecretKeySpec with the two-argument form new SecretKeySpec(key, algorithm) in BaseRC4Cipher.init.
- The SecretKeySpec rule requires keyAlgorithm to be one of AES, HmacSHA256, HmacSHA384, or HmacSHA512; it also requires the stated length and non-String constraints and preparedKeyMaterial or randomized key material.
- ARCFOUR reached the governed SecretKeySpec call at BaseRC4Cipher.java:41 in one observed runtime reporting run.
- The key value passed to SecretKeySpec is a byte[] method parameter after the target method applies resize(key, bsize).

## Forward compatibility

**Status:** `unknown`

Claim IDs: C-001, C-002, C-003, C-004

**Strategy:** Do not make a local substitution of AES for ARCFOUR/RC4 at either reported call: that would leave the RC4 cipher implementation and its key material inconsistent. Any future remediation must be a policy-approved SSH cipher-suite deprecation or migration that disables/removes legacy RC4 at its registration and negotiation points, selects a maintained interoperable alternative, and verifies the supported peer set. The supplied evidence does not identify those configuration points or establish a supported dependency upgrade path.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/SecretKeySpec.html) — Defines `SecretKeySpec` as a raw secret-key specification based on byte material and an algorithm name; documents constructor behavior and use of algorithm-specific key specs for algorithm-specific validation.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Lists ARCFOUR as a standard `SecretKey` algorithm name and describes the distinction between standard names, mandatory support, and implementation/provider support.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/KeyGenerator.html) — Documents `KeyGenerator` and recommends explicit initialization because provider defaults may vary across providers and future versions.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/serialized-form.html) — Documents the serialized `algorithm` and `key` fields and the serialVersionUID for `SecretKeySpec`.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SecretKeySpec.crysl) — Declares the two constructor-shaped events and the four-literal `keyAlgorithm` constraint, length/type conditions, and material-provenance requirement.
- [primary](https://javadoc.io/static/org.apache.sshd/sshd-core/0.14.0/org/apache/sshd/common/cipher/BaseRC4Cipher.html) — BaseRC4Cipher is documented in Apache MINA SSHD’s cipher API; ARCFOUR128 and ARCFOUR256 are documented subclasses.
- [primary](https://javadoc.io/static/org.apache.sshd/sshd-core/0.14.0/org/apache/sshd/common/Cipher.html) — Apache MINA SSHD documents a Cipher abstraction for cipher initialization and use.
- [official](https://www.rfc-editor.org/rfc/rfc8758.html) — SSH "arcfour" MUST NOT be used; RFC 4345 is Historic and the ciphers it specifies MUST NOT be used.
- [official](https://www.iana.org/assignments/ssh-parameters) — The SSH names "arcfour", "arcfour128", and "arcfour256" are registered as Historic with reference to RFC 8758.
- [official](https://www.rfc-editor.org/rfc/rfc4345.html) — RFC 4345 defines SSH arcfour128 and arcfour256 algorithms based on RC4 with 128-bit and 256-bit keys, respectively.
