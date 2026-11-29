<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `getAndroidSecretKey`

**Project:** `de.jepfa.yapm.debug_202006.apk`  
**Class:** `de.jepfa.yapm.service.secret.SecretService`  
**Specification:** `KeyStoreSpec`  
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

the observed call sequence is not one KeyStoreSpec accepts

## Confirmed cause

The shared keystore is loaded and then read with getEntry, but that read is not immediately followed by getKey as required by the rule's read branch. This is the documented non-security Android secret-key read shape [C1, C2; SRC-001, SEQ-001, SPEC-001].

## Confirmed facts

- The specification's read branch requires an optional getEntry to be followed by getKey.
- The specification identifies Android secret-key retrieval through getEntry and SecretKeyEntry.getSecretKey as a non-security order-violation shape.
- The source alone does not establish that loading succeeded, that an entry existed, or that the key was hardware-backed.
- The supplied reference search lists 12 uses of androidKeyStore and is not marked truncated.

## Unsupported hypotheses

None reported.

## Missing evidence

- What compiled owner and descriptor does the getInstance call at the field initializer use?
- Did the calls complete normally, and what entry or key was returned on a particular device?
- What exact interleaved runtime trace and detector configuration produced the report?

## Predicate assessment

### `The keystore is loaded before getEntry is called on the same object.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001, SUP-001. The target calls load(null) immediately before getEntry on the same androidKeyStore field. This establishes invocation order, not successful loading.

### `A modeled getEntry read is immediately followed by getKey on the same keystore object.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SUP-001, SPEC-001, WEB-005. The target reads the secret key from SecretKeyEntry and returns without calling getKey. In sequential use, the only getKey call on this field is in another method, which first calls load. This is the non-security read shape identified by the specification; it is a CrySL order mismatch, not evidence of a security impact.

### `The modeled getInstance call precedes load on the same java.security.KeyStore object.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SUP-001, SPEC-001. The field is initialized by KeyStore.getInstance before the target uses it, but the supplied factory binding is described as consistent with, rather than definitively resolved to, java.security.KeyStore. The supplementary entry lists references but does not provide a compiled owner or descriptor.

### `The modeled getInstance type argument is one of JCEKS, JKS, DKS, PKCS11, or PKCS12.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, SUP-001. The source passes the locally declared value "AndroidKeyStore", which is outside the rule's whitelist. Whether this factory invocation is definitively bound to the governed API is not established by the supplied binding evidence. The specification cautions that exclusion from this whitelist does not itself establish insecurity.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Keep AndroidKeyStore and the existing aliases, key material, fallback behavior, and stored formats. Do not migrate to a whitelisted keystore type solely to address the separate type constraint.

- The specification's read branch requires an optional getEntry to be followed by getKey.
- The specification identifies Android secret-key retrieval through getEntry and SecretKeyEntry.getSecretKey as a non-security order-violation shape.
- The source alone does not establish that loading succeeded, that an entry existed, or that the key was hardware-backed.
- The supplied reference search lists 12 uses of androidKeyStore and is not marked truncated.

## Forward compatibility

**Status:** `preserved`

Claim IDs: C1, C2, C3, C4

**Strategy:** Keep AndroidKeyStore and the existing aliases, key material, fallback behavior, and stored formats. Do not migrate to a whitelisted keystore type solely to address the separate type constraint.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/KeyStore.html) — KeyStore must be loaded before access unless already loaded during instantiation; file-based factories return an already-loaded store.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/KeyStore.PasswordProtection.html) — PasswordProtection.destroy() clears its stored password; callers are responsible for clearing clones.
- [official](https://docs.oracle.com/en/java/javase/26/security/java-cryptography-architecture-jca-reference-guide.html) — Oracle recommends PKCS12 and describes migrating JKS and JCEKS stores.
- [official](https://docs.oracle.com/en/java/javase/24/docs/specs/man/keytool.html) — keytool -importkeystore supports importing entries between keystores.
- [official](https://developer.android.com/privacy-and-security/keystore) — Android documents loading AndroidKeyStore and retrieving an entry without a subsequent getKey call.
- [official](https://developer.android.com/reference/java/security/KeyStore) — The file-based getInstance overloads are documented from Android API level 33.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/KeyStore.crysl) — The source declares SPEC java.security.KeyStore and the quoted Get, Load, read-or-write ORDER clause.
- [official](https://kotlinlang.org/docs/packages.html) — Imports alone do not establish the declaring type or runtime value of the identifier.
- [official](https://kotlinlang.org/spec/kotlin-spec.html) — Kotlin name resolution can depend on scope as well as imports.
