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
- **Runtime security impact:** `non_security`
- **Scope:** `complete`
- **Generation:** `supported`
- **Publication:** `eligible_after_validation`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

The governed java.security.MessageDigest.getInstance call in InputStream.md5Hash supplies the literal "MD5", which is outside the detector's accepted allow-list of SHA-256, SHA-384, and SHA-512.

## Confirmed facts

- InputStream.md5Hash obtains a java.security.MessageDigest using the literal "MD5", updates it from InputStream reads, and returns the completed digest bytes.
- The MD5 literal violates the verified MessageDigestSpec algorithm-membership predicate.
- All resolved repository callers of the reported overload family lead to the export verification flow through the File and Context forwarding overloads.
- The export verification flow computes both compared digest values locally and compares them with contentEquals after writing the temporary ZIP to the destination Uri.
- The supplied evidence does not establish that this digest comparison provides authentication, adversarial integrity protection, password storage, or another security-sensitive function.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether every runtime value returned by fis.read(buffer) satisfies the specification's required positive update length and range predicates.
- Whether an unexamined external, persisted, prior-release, or protocol contract exists for MD5 digest bytes; no such consumer is established in the supplied repository call and consumer evidence.

## Predicate assessment

### `The governed factory call resolves to java.security.MessageDigest.getInstance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The target source imports java.security.MessageDigest and invokes MessageDigest.getInstance("MD5"). The specification governs exactly java.security.MessageDigest.

### `The algorithm supplied to the governed MessageDigest factory belongs to the specification allow-list {"SHA-256", "SHA-384", "SHA-512"}.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The target method supplies the literal "MD5", which is outside the verified specification allow-list. A runtime measurement also recorded MD5 reaching the governed call in one observed run.

### `The digest computation calls acquire the MessageDigest instance before updating it and call digest() after one or more update calls.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SEQ-001, SPEC-001. The source initializes digest before the use block, invokes digest.update(buffer, 0, bytes) in the loop, and invokes digest.digest() after that loop. The resolved API binding and observed sequence support the Get → Update → DigestAfterUpdate order.

### `Every update(byte[], offset, length) invocation satisfies the specification range and positivity conditions, including length > 0.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The update length is the runtime value returned by fis.read(buffer). The loop excludes -1 but does not establish that every non-terminal value is positive or establish the full specification range predicates from supplied evidence.

### `The digest result is consumed as an in-process comparison value rather than as a persisted or transmitted digest representation within the examined consumer trace.` — confirmed (the requirement holds)

Evidence IDs: SRC-002, CALL-003, CALL-004, FLOW-001. The identified consumers assign the two digest results to sourceMd5 and targetMd5 and compare them with contentEquals. The consumer analysis classifies the derived value as not persisted and not transmitted in its examined trace.

## Migration assessment

**Usage kind:** `runtime_discriminator`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `True`

**Safe strategy:** Replace the MD5 factory literal with SHA-256, rename the three md5Hash overloads to a SHA-256-accurate name, and update all resolved references. Preserve the ByteArray return type and the local recomputation-and-contentEquals comparison flow; SHA-256's full digest output is returned by the existing helper shape.

- InputStream.md5Hash obtains a java.security.MessageDigest using the literal "MD5", updates it from InputStream reads, and returns the completed digest bytes.
- The MD5 literal violates the verified MessageDigestSpec algorithm-membership predicate.
- All resolved repository callers of the reported overload family lead to the export verification flow through the File and Context forwarding overloads.
- The export verification flow computes both compared digest values locally and compares them with contentEquals after writing the temporary ZIP to the destination Uri.
- The supplied evidence does not establish that this digest comparison provides authentication, adversarial integrity protection, password storage, or another security-sensitive function.

## Forward compatibility

**Status:** `preserved`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005

**Strategy:** Replace the MD5 factory literal with SHA-256, rename the three md5Hash overloads to a SHA-256-accurate name, and update all resolved references. Preserve the ByteArray return type and the local recomputation-and-contentEquals comparison flow; SHA-256's full digest output is returned by the existing helper shape.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — Official Java API documentation for `java.security.MessageDigest`.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Oracle Java Security Standard Algorithm Names specification.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Official Java SE 8 `MessageDigest` API documentation.
- [official](https://docs.oracle.com/en/java/javase/27/security/java-cryptography-architecture-jca-reference-guide.html) — Oracle Java Cryptography Architecture Reference Guide.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Oracle Providers documentation.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — CROSSINGTUD Crypto-API-Rules `MessageDigest.crysl` source.
- [primary](https://www.rfc-editor.org/rfc/rfc1321) — RFC 1321 specifies the MD5 message-digest algorithm and describes its output as a 128-bit message digest.
