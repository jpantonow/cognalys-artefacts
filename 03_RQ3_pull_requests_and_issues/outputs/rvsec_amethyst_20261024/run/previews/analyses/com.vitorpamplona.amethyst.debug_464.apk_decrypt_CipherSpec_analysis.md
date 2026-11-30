<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `decrypt`

**Project:** `com.vitorpamplona.amethyst.debug_464.apk`  
**Class:** `com.vitorpamplona.amethyst.commons.model.preferences.SecretEncryption`  
**Specification:** `CipherSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `non_security`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the Cipher was initialised again after it completed an operation, which the rule does not accept

## Confirmed cause

The class retains one javax.crypto.Cipher per thread in a ThreadLocal. Each encrypt and decrypt call initializes and finalizes that retained instance; a later call on the same thread initializes the same instance after its prior doFinal. This violates the reported CipherSpec order requirement, whose protocol permits Init events before finalization but not a new Init after finalization on the tracked Cipher object.

## Confirmed facts

- The reviewed JVM SecretEncryption implementation uses javax.crypto.Cipher with the AES/GCM/NoPadding transformation.
- The reviewed encrypt method serializes the Cipher IV before the bytes returned by doFinal, and the reviewed decrypt method treats the first 12 supplied bytes as its GCM IV and the remaining bytes as data for doFinal.
- The reviewed implementation creates a new 32-byte AES key from bytes supplied to SecureRandom.nextBytes when its key file is absent, while an existing correctly sized key file supplies the bytes of a SecretKeySpec.
- The source-level lifecycle of the retained Cipher violates CipherSpec's order requirement because it allows a later init on the same per-thread Cipher after a prior doFinal.
- A runtime detector measurement reported a reuse-after-final event at SecretEncryption.android.kt:177 during one observed application run; this is an observation of the Android source location and does not by itself establish the corresponding JVM implementation path.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which concrete provider generated the encryption IV and whether its IV values are unique across encryptions with the same key.
- Whether the supplied decrypt input is produced by this implementation's encrypt method, persisted by it, or governed by an external serialization or migration contract.
- Whether the installed CrySL rules produce generatedKey for the source's SecureRandom/SecretKeySpec construction and preparedGCM for the constructed GCMParameterSpec.
- Whether the runtime observation at the Android source location represents the same source-level lifecycle and configuration as the reviewed JVM actual implementation.

## Predicate assessment

### `Each tracked javax.crypto.Cipher object follows the CipherSpec order of factory creation, one or more initializations, optional AAD updates, and wrapping or finalization without a later initialization.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source retains a Cipher in a ThreadLocal, obtains that value in both encrypt and decrypt, and locally performs init followed by doFinal. A subsequent invocation on the same thread reuses the retained Cipher and invokes init after the preceding completed doFinal. CipherSpec permits Init+ before finalization but contains no Init after its finalization or wrapping alternatives.

### `The Cipher transformation used by SecretEncryption is an AES GCM transformation with NoPadding.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The class defines TRANSFORMATION as AES/GCM/NoPadding and uses it in Cipher.getInstance.

### `Each local Cipher.doFinal call in the reviewed encrypt and decrypt methods is preceded by a local Cipher.init call on the same local cipher variable.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. Both methods assign ciphers.get() to cipher, invoke cipher.init, and then invoke cipher.doFinal within the same try block.

### `The GCMParameterSpec passed to decrypt initialization uses a 128-bit authentication-tag length.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. decrypt constructs GCMParameterSpec(GCM_TAG_LENGTH_BITS, iv), and GCM_TAG_LENGTH_BITS is defined as 128.

### `The GCM parameter object passed to Cipher.init satisfies CipherSpec's required preparedGCM predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source constructs a GCMParameterSpec with a tag length and IV, but the supplied evidence does not define or establish the CrySL predicate producer for preparedGCM.

### `The SecretKey supplied to Cipher.init satisfies CipherSpec's required generatedKey predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source shows random-byte key creation when the key file is absent and SecretKeySpec construction when it is present, but the supplied evidence does not establish the CrySL generatedKey predicate or its producing rule.

### `When the key file is absent, newly created key bytes are filled through SecureRandom.nextBytes before being written to the key file and wrapped in a SecretKeySpec.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. createKey allocates a 32-byte array, supplies it to SecureRandom().nextBytes, writes it to keyFile, and returns a SecretKeySpec over those bytes.

### `Every GCM encryption performed with a given key uses an IV that is unique for that key.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-001, WEB-006. encrypt initializes GCM without an explicit parameter object and prefixes cipher.iv to its output, but the supplied source and runtime material do not establish the concrete provider-generated IV values or their uniqueness across encryptions using a key.

### `The IV supplied to decrypt is read from the bytes presented to decrypt rather than constructed solely from a compiled-in value.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. decrypt assigns iv from bytes.copyOfRange(0, GCM_IV_LENGTH) and passes that local to GCMParameterSpec. GCM_IV_LENGTH determines the prefix length, not the IV byte values.

### `The reviewed configuration selects an authenticated GCM mode for local encryption and decryption operations.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The transformation is AES/GCM/NoPadding; encrypt and decrypt initialize that Cipher for encryption and decryption respectively, and decrypt completes processing with doFinal. The supplied Cipher specification describes AEAD tags as appended on encryption and verified on decryption, while successful runtime operation remains unestablished.

## Migration assessment

**Usage kind:** `ephemeral_sensitive`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `False`

**Safe strategy:** In the reviewed JVM source, stop retaining a javax.crypto.Cipher in the ThreadLocal. Obtain a new Cipher from the unchanged AES/GCM/NoPadding transformation for each encrypt or decrypt operation, while preserving the existing initialization arguments and the IV-prefix ciphertext representation. This prevents any Init event on a Cipher instance after that instance's DoFinal event without pinning a protocol version or changing the serialized format.

- The reviewed JVM SecretEncryption implementation uses javax.crypto.Cipher with the AES/GCM/NoPadding transformation.
- The reviewed encrypt method serializes the Cipher IV before the bytes returned by doFinal, and the reviewed decrypt method treats the first 12 supplied bytes as its GCM IV and the remaining bytes as data for doFinal.
- The source-level lifecycle of the retained Cipher violates CipherSpec's order requirement because it allows a later init on the same per-thread Cipher after a prior doFinal.

## Forward compatibility

**Status:** `preserved`

Claim IDs: CLM-001, CLM-002, CLM-004

**Strategy:** In the reviewed JVM source, stop retaining a javax.crypto.Cipher in the ThreadLocal. Obtain a new Cipher from the unchanged AES/GCM/NoPadding transformation for each encrypt or decrypt operation, while preserving the existing initialization arguments and the IV-prefix ciphertext representation. This prevents any Init event on a Cipher instance after that instance's DoFinal event without pinning a protocol version or changing the serialized format.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Cipher.html) — Documents `Cipher` operations; successful `doFinal` reset/reuse; GCM unique-IV and re-initialization guidance; AEAD AAD ordering; and lack of a Javadoc-defined storage/wire migration procedure.
- [official](https://docs.oracle.com/javase/8/docs/api/javax/crypto/Cipher.html) — Documents the same relevant post-`doFinal` reset behavior and GCM re-initialization guidance in Java SE 8.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Cipher.crysl) — Contains `SPEC javax.crypto.Cipher`, the enumerated event method declarations, and `ORDER` expression `Get, Init+, AADUpdate*, WKB+ | (FINWOU | (Update+, DoFinal))+`.
- [primary](https://raw.githubusercontent.com/vitorpamplona/amethyst/main/commons/src/jvmMain/kotlin/com/vitorpamplona/amethyst/commons/model/preferences/SecretEncryption.jvm.kt) — `SecretEncryption.Companion` declares `private const val TRANSFORMATION = "AES/GCM/NoPadding"`.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/GCMParameterSpec.html) — `GCMParameterSpec` supplies a GCM authentication-tag length in bits and an IV.
- [official](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf) — GCM requires practical IV uniqueness per key, recommends 96-bit IVs, and defines permitted tag lengths and conditions.
