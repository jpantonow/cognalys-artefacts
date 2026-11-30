<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `getCipherFromPassphrase`

**Project:** `org.jimvixx.smsecure.debug_10400.apk`  
**Class:** `org.jimvixx.smsecure.crypto.MasterSecretUtil`  
**Specification:** `CipherSpec`  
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

the key given to Cipher.init was already reported by the specification that produced it

## Confirmed cause

The dynamic analysis observed this violation while the app ran: the key given to Cipher.init was already reported by the specification that produced it

## Confirmed facts

- CipherSpec governs javax.crypto.Cipher and requires a generated-key predicate for key initialization.
- The target obtains a Cipher using the algorithm returned by its passphrase-derived SecretKey, then initializes it with a PBEParameterSpec.
- The source implements a separate HmacSHA1 check over stored master-secret ciphertext before decryption; it does not establish that the Cipher itself is an AEAD cipher.
- generateIterationCount returns at least 10,000 on its normal return paths, while retrieval uses 100 as the default if the stored iteration preference is absent.
- A runtime report was recorded at the initialization site in two runs, but the runtime evidence supplies no key value or source provenance.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which generated-key predicate, if any, is established by the installed producer rules for this SecretKeyFactory result?
- What exact algorithm string and provider reach Cipher.getInstance at runtime?
- How is the PBE cipher's IV determined, and what is its lifecycle across encryptions?
- What producer-side condition caused the reported key-predicate issue?

## Predicate assessment

### `The tracked Cipher is obtained and initialized before its one-shot final operation.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, CALL-001, CALL-002, SPEC-001. The helper obtains and initializes the Cipher; both callers then invoke doFinal on the returned object. This establishes source order, not successful execution.

### `Cipher.init receives an allowed operation mode.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, CALL-001, CALL-002, SPEC-001. The two direct callers pass ENCRYPT_MODE and DECRYPT_MODE respectively.

### `The Cipher transformation satisfies the rule's algorithm, mode, and padding constraints.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The transformation is key.getAlgorithm(); the concrete returned string and provider behavior are not established.

### `The key passed to Cipher.init satisfies one of the rule's required generated-key predicates.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-008. The key comes from SecretKeyFactory.generateSecret using a PBEKeySpec. The supplied evidence does not establish the applicable producer-rule guarantees or the producer-side reason for the reported issue.

### `The PBEKeySpec constructor used for iteration benchmarking is permitted by the applicable PBEKeySpec rule.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The source uses the three-argument constructor, but the applicable producer rule is not supplied as independently verified evidence.

### `New encryption salts are populated from SecureRandom.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. generateSalt creates a 16-byte array and fills it with SecureRandom.nextBytes before returning it.

### `Stored master-secret ciphertext is checked with its MAC before decryption.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. getMasterSecret calls verifyMac before decryptWithPassphrase; a MAC mismatch causes an exception.

### `Master-secret initialization leaves existing or partially written key material untouched.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The synchronized initialization method returns before generating or saving material when its listed preference entries already exist.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Undetermined until the producer-side condition is established. Any eventual change must preserve decryption of existing stored master secrets.

- CipherSpec governs javax.crypto.Cipher and requires a generated-key predicate for key initialization.
- The target obtains a Cipher using the algorithm returned by its passphrase-derived SecretKey, then initializes it with a PBEParameterSpec.
- A runtime report was recorded at the initialization site in two runs, but the runtime evidence supplies no key value or source provenance.

## Forward compatibility

**Status:** `unknown`

Claim IDs: C1, C2, C5

**Strategy:** Undetermined until the producer-side condition is established. Any eventual change must preserve decryption of existing stored master secrets.

## External sources

- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Cipher.crysl) — The rule declares Cipher, specifies Init parameter lists and requires one of three generated-key predicates.
- [official](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/javax/crypto/Cipher.html) — Cipher supports encryption, decryption and key wrapping; its transformation and initialization have documented requirements.
- [official](https://docs.oracle.com/en/java/javase/26/security/java-cryptography-architecture-jca-reference-guide.html) — KeyGenerator generates symmetric keys; decryption requires the applicable encryption parameters.
- [official](https://docs.oracle.com/en/java/javase/25/security/security-developer-guide.pdf) — GCM encryption requires a distinct IV for each encryption under the same key, and AAD must precede data processing.
- [official](https://docs.oracle.com/javase/8/docs/api/javax/crypto/Cipher.html) — AES/GCM is not listed among Java 8's mandatory Cipher transformations.
- [official](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/javax/crypto/Cipher.html) — Java 21 requires AES/GCM/NoPadding with a 128-bit key.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/GCMParameterSpec.html) — GCMParameterSpec is documented as available since Java 1.7.
- [primary](https://crossingtud.github.io/CryptoAnalysis/5.0.2-SNAPSHOT/error-types/) — A producer's constraint error can be connected to a missing required predicate at a consumer.
- [primary](https://eclipse.dev/cognicrypt/documentation/crysl/) — CrySL predicates connect required consumer properties with guarantees from producer specifications.
- [official](https://developer.android.com/reference/javax/crypto/SecretKey.html) — SecretKey inherits getAlgorithm() from java.security.Key.
- [primary](https://android.googlesource.com/platform/libcore/+/da75f3c4ad5bdf25167a3ed80e51f567ab3dbd01/src/java.base/share/classes/javax/crypto/spec/SecretKeySpec.java) — SecretKeySpec.getAlgorithm() returns the algorithm string stored by its constructor.
