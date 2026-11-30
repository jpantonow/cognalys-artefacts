<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `lambda$downloadModels$10`

**Project:** `org.woheller69.whobird.debug_54.apk`  
**Class:** `org.tensorflow.lite.examples.soundclassifier.Downloader`  
**Specification:** `MessageDigestSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_FINDING_NO_SAFE_FIX`

## Interpretation

The detector violation was confirmed, but the available evidence does not support a safe automatic code change. This is not classified as a false positive.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `confirmed`
- **Scope:** `complete`
- **Generation:** `supported`
- **Publication:** `eligible_after_validation`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

Downloader.java invokes the governed java.security.MessageDigest.getInstance(String) API four times with the literal MD5; MD5 violates the MessageDigestSpec algorithm constraint. The resulting values are internal downloaded-artifact acceptance checks.

## Confirmed facts

- Downloader.java contains four resolved java.security.MessageDigest.getInstance("MD5") calls, at lines 53, 62, 122, and 191, each chained to digest(data).
- The MD5-derived hexadecimal strings are used to validate local model and meta-model files against hard-coded expected digest constants.
- The digest use implements downloaded-artifact acceptance checks rather than a cache key, identifier, or hashCode implementation.
- The verified MessageDigestSpec governs java.security.MessageDigest and admits only SHA-256, SHA-384, and SHA-512 for its factory algorithm predicate.
- The observed MD5 literals violate the verified algorithm-membership predicate, independently of whether a runtime adversarial threat is established.

## Unsupported hypotheses

- The source establishes an integrity-validation role for the digests, but does not by itself establish that the checked download paths execute in production or that an attacker can influence the remote artifacts.

## Missing evidence

- Whether the model and meta-model download/validation paths are reached in the deployed application.
- Whether the mutable remote URL contents currently match the embedded expected MD5 constants.
- Which SHA-2 expected values correspond to the exact remote artifacts intended by the application.
- Whether any consumer outside the bounded repository scan depends on the MD5 constants or on accepting the metaModelV1MD5 legacy value.
- Whether deployed provider configuration accepts the candidate governed algorithm; Android-wide availability alone does not establish the application's actual provider configuration.

## Predicate assessment

### `Each governed MessageDigest factory acquisition uses an algorithm in the specification allow-list {SHA-256, SHA-384, SHA-512}.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. All four resolved java.security.MessageDigest.getInstance(String) calls use the literal "MD5", which is outside the verified specification allow-list.

### `Each observed digest computation follows a permitted MessageDigest Get followed by digest(byte[]) sequence.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. At source lines 53, 62, 122, and 191, each getInstance("MD5") invocation is directly chained to digest(data). The specification permits digest(byte[]) after Get without a separate update call.

### `The expected digest constants match the bytes currently obtained from their corresponding fixed download URLs.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The source supplies fixed URLs and expected MD5 constants, but the supplied catalog evidence does not establish the current remote content or recompute its digest.

## Migration assessment

**Usage kind:** `security`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `True`

**Safe strategy:** Use SHA-256 for all four governed MessageDigest acquisitions; replace the three verified expected constants with the policy-supplied SHA-256 values exactly; remove the unmatched metaModelV1MD5 acceptance path so it is treated as a mismatch and re-download.

- Downloader.java contains four resolved java.security.MessageDigest.getInstance("MD5") calls, at lines 53, 62, 122, and 191, each chained to digest(data).
- The MD5-derived hexadecimal strings are used to validate local model and meta-model files against hard-coded expected digest constants.
- The digest use implements downloaded-artifact acceptance checks rather than a cache key, identifier, or hashCode implementation.
- The verified MessageDigestSpec governs java.security.MessageDigest and admits only SHA-256, SHA-384, and SHA-512 for its factory algorithm predicate.
- The observed MD5 literals violate the verified algorithm-membership predicate, independently of whether a runtime adversarial threat is established.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C1, C2, C3, C4, C5

**Strategy:** Use SHA-256 for all four governed MessageDigest acquisitions; replace the three verified expected constants with the policy-supplied SHA-256 values exactly; remove the unmatched metaModelV1MD5 acceptance path so it is treated as a mismatch and re-download.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes message digests; `getInstance` obtains an implementation; `digest(byte[])` completes a digest after a final update; and Java platform support requirements include SHA-256 and SHA-384.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — The guide documents use of `getInstance`, `update`, and `digest`, including that `digest(byte[])` is a final update followed by completion.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — MD5, SHA-256, SHA-384, and SHA-512 are named message-digest algorithms; their specified digest lengths are 128, 256, 384, and 512 bits respectively; standard algorithm names are case-insensitive.
- [official](https://docs.oracle.com/en/java/javase/13/docs/specs/security/standard-names.html) — The specification notes known cryptanalytic weaknesses in MD5 and assigns applications responsibility for determining whether an algorithm meets their security requirements.
- [official](https://developer.android.com/reference/java/security/MessageDigest) — The Android reference lists MD5, SHA-256, SHA-384, and SHA-512 as supported from API level 1.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule declares `SPEC java.security.MessageDigest`, models `getInstance`, `update`, and `digest` calls, constrains `algorithm` to the three hyphenated SHA-2 spellings, imposes stated bounds predicates, and defines the stated event protocol.
