<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `getFingerprint`

**Project:** `eu.faircode.email_2322.apk`  
**Class:** `eu.faircode.email.Helper`  
**Specification:** `MessageDigestSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_FINDING_NO_SAFE_FIX`

## Interpretation

The detector violation was confirmed, but the available evidence does not support a safe automatic code change. This is not classified as a false positive.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA1

## Confirmed cause

During 44 measured runs, SHA1 reached the governed `java.security.MessageDigest.getInstance(hash)` call in `Helper.getFingerprint`; SHA1 is outside the verified MessageDigestSpec allow-list.

## Confirmed facts

- The reviewed method acquires a java.security.MessageDigest using its hash parameter, digests the first package-signing-certificate byte array, and returns a hexadecimal representation of the digest bytes.
- SHA1 reached the governed factory call at Helper.java:3307 during 44 measured application runs.
- The verified MessageDigest specification allows SHA-256, SHA-384, and SHA-512 for the algorithm predicate and permits digest(byte[]) after Get.
- The measured SHA1 acquisition is a specification algorithm-allowlist defect, independently of whether the digest use is security-sensitive.

## Unsupported hypotheses

- The method's certificate-derived hexadecimal result is plausibly an identifier or display fingerprint because it is derived from the package signing certificate and returned as text, but its precise consumer contract is not established.

## Missing evidence

- Which values can the hash parameter take outside the measured executions?
- Which method overload, if any, is invoked by the supplied one-argument call in FragmentOptionsMisc?
- What produces the value named signed at the identified comparison sites, and is it recomputed in-process, persisted, or externally supplied?
- Does the returned hexadecimal fingerprint have any storage, network, protocol, cross-release, or external interoperability consumer?
- Does the digest-derived comparison participate in a security decision?
- Which provider and deployment environment support the relevant algorithm names, including the SHA1 alias observed at runtime?

## Predicate assessment

### `The governed factory invocation resolves to java.security.MessageDigest.getInstance(String).` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The target method imports java.security.MessageDigest and invokes MessageDigest.getInstance(hash), where hash is a String parameter.

### `The algorithm value reaching the governed factory call in the measured executions is in the specification allow-list.` — violated (the requirement does not hold)

Evidence IDs: RUN-001, SPEC-001. The runtime measurement records SHA1 at Helper.java:3307 in 44 runs. SHA1 is not one of the verified specification's allowed SHA-256, SHA-384, or SHA-512 values.

### `The algorithm argument satisfies the specification allow-list on every possible execution of the target method.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, RUN-001, SPEC-001. The source passes the dynamic String parameter hash to getInstance. The runtime measurement establishes SHA1 for its observed executions but does not establish all possible values supplied by other executions.

### `A permitted digest computation occurs after acquisition of the MessageDigest instance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The target method assigns MessageDigest.getInstance(hash) to digest and subsequently invokes digest.digest(cert). The specification permits digest(byte[]) after Get without a separate update call.

### `The digest input is the byte encoding of the first signing certificate returned for the current package.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The method obtains PackageInfo for context.getPackageName(), assigns info.signatures[0].toByteArray() to cert, and passes cert to digest.digest(cert).

### `The digest-derived return value is rendered as an uppercase two-digit hexadecimal string for each digest byte.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The method iterates over the digest byte array, appends String.format("%02X", b) for each byte, and returns the StringBuilder result.

### `The digest-derived value has no persistence, transmission, protocol, identity, or security consumer.` — unknown (the evidence does not decide)

Evidence IDs: FLOW-001. The supplied bounded consumer analysis reports no recognized persistence or transmission, but it expressly limits its analysis and does not establish that unrecognized or out-of-scope consumers do not exist. The expected-value producer in the reported comparisons is also unavailable.

## Migration assessment

**Usage kind:** `identifier`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `True`

**Safe strategy:** No safe client-only migration can be generated from this packet. The source passes a dynamic `hash` parameter to the governed factory, while SHA1 is only established at that call in measured runs. A future migration must first identify the SHA1-producing caller(s)/overload(s) and establish that changing the resulting certificate-fingerprint representation preserves every applicable consumer contract; the supplied policy also forbids changing the number of digest bytes folded into the result.

- The reviewed method acquires a java.security.MessageDigest using its hash parameter, digests the first package-signing-certificate byte array, and returns a hexadecimal representation of the digest bytes.
- SHA1 reached the governed factory call at Helper.java:3307 during 44 measured application runs.
- The verified MessageDigest specification allows SHA-256, SHA-384, and SHA-512 for the algorithm predicate and permits digest(byte[]) after Get.
- The measured SHA1 acquisition is a specification algorithm-allowlist defect, independently of whether the digest use is security-sensitive.
- The method's certificate-derived hexadecimal result is plausibly an identifier or display fingerprint because it is derived from the package signing certificate and returned as text, but its precise consumer contract is not established.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-006

**Strategy:** No safe client-only migration can be generated from this packet. The source passes a dynamic `hash` parameter to the governed factory, while SHA1 is only established at that call in measured runs. A future migration must first identify the SHA1-producing caller(s)/overload(s) and establish that changing the resulting certificate-fingerprint representation preserves every applicable consumer contract; the supplied policy also forbids changing the number of digest bytes folded into the result.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — Documents `MessageDigest` computation semantics and its `getInstance`, `update`, and `digest` APIs.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Lists SHA-1 and SHA-2 message-digest names and their output sizes, and explains the scope of required-algorithm requirements.
- [official](https://docs.oracle.com/javase/8/docs/api/java/security/MessageDigest.html) — Documents the Java SE 8 required `MessageDigest` algorithm set.
- [official](https://csrc.nist.gov/Projects/Hash-Functions/NIST-Policy-on-Hash-Functions) — Recommends transitioning away from SHA-1, identifies SHA-2/SHA-3 alternatives, and encourages SHA-256 at minimum where interoperability is required.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — Declares `SPEC java.security.MessageDigest`, the `getInstance`/`update`/`digest` events, the SHA-2 allow-list constraint, additional bounds constraints, and the order expression.
- [official](https://docs.oracle.com/javase/specs/jls/se25/html/jls-7.html) — The supplied imports do not declare or otherwise identify an arbitrary simple-name identifier `hash`.
- [official](https://developer.android.com/reference/java/security/MessageDigest) — The relevant `getInstance` overload takes a `String` algorithm name and has documented provider lookup and exception behavior.
- [official](https://docs.oracle.com/en/java/javase/17/docs/specs/security/standard-names.html) — `SHA-1` is the standard hyphenated SHA-1 message-digest name; `SHA1` is not listed as a standard name.
