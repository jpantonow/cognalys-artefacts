<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `md5Hash`

**Project:** `com.philkes.notallyx.debug_71134.apk`  
**Class:** `com.philkes.notallyx.utils.IOExtensionsKt`  
**Specification:** `MessageDigestSpec`  
**Decision:** `MULTI_FILE_FIX_SUPPORTED`  
**Review status:** `MULTI_FILE_FIX_SUPPORTED`

## Interpretation

The evidence supports generating a code correction.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `complete`
- **Generation:** `supported`
- **Publication:** `eligible_after_validation`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

InputStream.md5Hash constructs java.security.MessageDigest with the literal "MD5", which violates the reported MessageDigestSpec constraint requiring SHA-256, SHA-384, or SHA-512.

## Confirmed facts

- The reviewed method constructs a java.security.MessageDigest using the literal algorithm value "MD5".
- MD5 does not satisfy the MessageDigestSpec algorithm allow-list of SHA-256, SHA-384, and SHA-512.
- MD5 reached the governed call in one runtime-observed application run.
- The supplied evidence does not establish that this digest comparison provides adversarial integrity, authentication, or another security function.
- The known repository callers of md5Hash are its Context and File wrapper overloads and the two calls in exportAsZip.

## Unsupported hypotheses

- The observed digest use acts as a same-operation discriminator for whether an exported ZIP can be reopened with bytes matching the temporary ZIP source.

## Missing evidence

- Whether every runtime update length is positive and within the allocated buffer range.
- Whether any unexamined external, persisted, cross-release, protocol, or independently produced consumer requires MD5-compatible digest bytes.
- Whether the export comparison has adversarial security semantics beyond detecting a copy or reopen mismatch.
- Whether the exact deployed provider and platform configuration support any prospective governed algorithm; this is not needed to establish the present MD5 allow-list violation.

## Predicate assessment

### `The MessageDigest factory call resolves to java.security.MessageDigest.getInstance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The reviewed source imports java.security.MessageDigest and invokes MessageDigest.getInstance("MD5"); the governed specification applies to java.security.MessageDigest.

### `The selected MessageDigest algorithm is one of SHA-256, SHA-384, or SHA-512.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source passes the literal "MD5" to MessageDigest.getInstance, while the specification allow-list contains only SHA-256, SHA-384, and SHA-512. Runtime measurement also recorded MD5 reaching this governed call in one observed run.

### `The digest factory acquisition occurs before the update and digest calls on the local digest value.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SEQ-001, SPEC-001. InputStream.md5Hash assigns the result of MessageDigest.getInstance("MD5") to digest, then calls digest.update(buffer, 0, bytes) in the loop and returns digest.digest() afterward.

### `The digest computation follows one or more update calls after acquisition.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SEQ-001, SPEC-001. The source places digest.update(buffer, 0, bytes) inside the read loop before the final digest.digest() call. This has the source-level shape of the specification's update-then-digest branch, subject to its range constraints.

### `The update offset is non-negative.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The update call passes the literal offset 0.

### `Each executed update call has a positive length argument.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SUP-002. The length is the runtime value returned by fis.read(buffer). The loop excludes -1 but the supplied evidence does not establish the value for every execution reaching update.

### `Each executed update call uses an input range within the buffer bounds.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SUP-001, SUP-002. The buffer is allocated locally and the update length is the runtime result of fis.read(buffer), but the supplied evidence does not establish the required range relation for every executed call.

### `The digest result used by exportAsZip is compared with a digest recomputed from the reopened export URI during the same export operation.` — confirmed (the requirement holds)

Evidence IDs: SRC-002, CALL-003, CALL-004, FLOW-001. exportAsZip computes sourceMd5 from the temporary zip file and targetMd5 from fileUri, then tests targetMd5.contentEquals(sourceMd5).

### `The expected digest in the observed export comparison is produced internally from the locally generated temporary ZIP file.` — confirmed (the requirement holds)

Evidence IDs: SRC-002, CALL-003, FLOW-001. The comparison's sourceMd5 is computed from zipFile.file, which is the temporary ZIP produced by exportAsZip before it is copied to fileUri.

### `The md5Hash return value has no persisted, transmitted, protocol, or external consumer.` — unknown (the evidence does not decide)

Evidence IDs: FLOW-001, SRC-002. The recognized consumer analysis identifies only the two comparison flows and reports no recognized persistence or transmission sink, but its stated lexical and hop-limit bounds do not establish absence of every such consumer.

## Migration assessment

**Usage kind:** `runtime_discriminator`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `True`

**Safe strategy:** Replace the MD5 factory literal with SHA-256 and rename the md5Hash overload family and all resolved references to a SHA-256-accurate name. The export comparison remains valid because both operands are recomputed during the same export operation by the same code path.

- The reviewed method constructs a java.security.MessageDigest using the literal algorithm value "MD5".
- MD5 does not satisfy the MessageDigestSpec algorithm allow-list of SHA-256, SHA-384, and SHA-512.
- The observed digest use acts as a same-operation discriminator for whether an exported ZIP can be reopened with bytes matching the temporary ZIP source.
- The known repository callers of md5Hash are its Context and File wrapper overloads and the two calls in exportAsZip.

## Forward compatibility

**Status:** `preserved`

Claim IDs: CLM-001, CLM-002, CLM-004, CLM-006

**Strategy:** Replace the MD5 factory literal with SHA-256 and rename the md5Hash overload family and all resolved references to a SHA-256-accurate name. The export comparison remains valid because both operands are recomputed during the same export operation by the same code path.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — Official Java API documentation for `java.security.MessageDigest`.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Oracle Java Security Standard Algorithm Names specification.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Official Java SE 8 `MessageDigest` API documentation.
- [official](https://docs.oracle.com/en/java/javase/27/security/java-cryptography-architecture-jca-reference-guide.html) — Oracle Java Cryptography Architecture Reference Guide.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Oracle Providers documentation.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — CROSSINGTUD Crypto-API-Rules `MessageDigest.crysl` source.
- [primary](https://www.rfc-editor.org/rfc/rfc1321) — RFC 1321 specifies the MD5 message-digest algorithm and describes its output as a 128-bit message digest.
