<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `encrypt`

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
- **Scope:** `incomplete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the Cipher was initialised again after it completed an operation, which the rule does not accept

## Confirmed cause

The JVM implementation retains a javax.crypto.Cipher in a per-thread ThreadLocal. encrypt and decrypt each retrieve that retained object, call init, and complete doFinal; a later operation on the same thread consequently calls Init after a prior finalization on the same tracked Cipher. That violates the verified CrySL ORDER expression, which permits Init events only before its modeled finalization sequence [CLM-001; SRC-001; SPEC-001].

## Confirmed facts

- SecretEncryption's JVM implementation creates a per-thread javax.crypto.Cipher using AES/GCM/NoPadding.
- The JVM encrypt method returns an IV-prefixed encrypted value, and its decrypt method treats the first 12 input bytes as the GCM IV.
- The desktop implementation generates a newly created 32-byte key with SecureRandom, persists it in the configured key file, and caches the resulting SecretKey.
- The supplied runtime measurement recorded a reuse-after-final event at SecretEncryption.android.kt:156 in two application runs; it establishes the observed event at that Android location but not the source expression that produced it.
- The supplied Cipher API reference documents that successful doFinal resets a Cipher to its post-init state and makes it available for further processing; this JCA behavior does not establish compliance with CipherSpec's narrower event-order policy.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the provider-generated GCM IV is fresh for every encryption operation using the same key.
- Whether the provider-generated IV is always exactly 12 bytes, matching the fixed decrypt parsing length.
- Whether the installed CrySL rules recognize the loaded or SecureRandom-created desktop key as generatedKey.
- Whether CipherSpec applies a preparedGCM requirement to encrypt's two-argument initialization overload, and how that predicate is produced.
- Whether the runtime event at the Android source location arises from the same implementation and receiver relationship as the supplied JVM target source.

## Predicate assessment

### `The encrypt method's governed initialization and finalization calls operate on a javax.crypto.Cipher instance.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The target source imports javax.crypto.Cipher, constructs its ThreadLocal value through Cipher.getInstance, retrieves that value into cipher, and calls cipher.init followed by cipher.doFinal.

### `The configured cipher transformation is fully specified as AES/GCM/NoPadding.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, WEB-005. TRANSFORMATION is the literal "AES/GCM/NoPadding" and is passed to Cipher.getInstance.

### `Cipher initialization follows CipherSpec's required event order for every reuse of the same Cipher instance.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source retains one Cipher in a ThreadLocal, and every encrypt invocation on a thread calls init followed by doFinal on that retrieved instance. A later invocation on that thread therefore performs Init after the prior completed DoFinal. CipherSpec permits Init+ only before its modeled finalization alternatives and contains no later Init segment.

### `Each encryption performed with a given key uses a unique GCM IV.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-001. The source initializes encryption without an explicit IV, reads cipher.iv, and prefixes it to the returned bytes, but it supplies neither observed IV values across operations nor a source-level freshness guarantee for provider-generated IVs.

### `The key supplied to Cipher initialization satisfies CipherSpec's generated-key predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. A newly created desktop key is populated using SecureRandom and persisted to the key file, while an existing key is loaded from that file. However, the available evidence does not establish the installed CrySL producer definition or whether it recognizes this provenance as generatedKey for the CipherSpec requirement.

### `The GCM initialization used by encrypt satisfies CipherSpec's prepared-GCM parameter predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. encrypt uses the two-argument init(mode, key) form and supplies no explicit GCMParameterSpec. The supplied rule summary states a preparedGCM requirement but does not establish the exact modeled requirement for this overload or the installed predicate producers.

### `The selected encryption and decryption construction provides GCM authentication processing.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source selects AES/GCM/NoPadding for its Cipher and passes encrypted data to doFinal during decryption. The supplied Cipher API semantics state that AEAD authentication tags are appended on encryption and verified on decryption; this establishes the construction's authentication property, not that any particular runtime operation succeeded.

### `The encrypt method prefixes its final Cipher output with the Cipher IV value.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The returned expression is cipher.iv + cipher.doFinal(bytes).

### `The decrypt method obtains its GCM IV from the first 12 bytes of its input before finalization.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. decrypt copies bytes 0 through GCM_IV_LENGTH into iv, constructs GCMParameterSpec with that value, and initializes the Cipher before cipher.doFinal(data).

## Migration assessment

**Usage kind:** `ephemeral_sensitive`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `False`

**Safe strategy:** Use a newly obtained javax.crypto.Cipher for each encrypt and decrypt operation rather than retaining a completed Cipher in a ThreadLocal. Preserve AES/GCM/NoPadding, initialization-before-finalization within each operation, and the existing IV-prefixed ciphertext representation; do not pin or otherwise alter protocol parameters for this order-only repair.

- SecretEncryption's JVM implementation creates a per-thread javax.crypto.Cipher using AES/GCM/NoPadding.
- The JVM encrypt method returns an IV-prefixed encrypted value, and its decrypt method treats the first 12 input bytes as the GCM IV.
- The supplied Cipher API reference documents that successful doFinal resets a Cipher to its post-init state and makes it available for further processing; this JCA behavior does not establish compliance with CipherSpec's narrower event-order policy.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-005

**Strategy:** Use a newly obtained javax.crypto.Cipher for each encrypt and decrypt operation rather than retaining a completed Cipher in a ThreadLocal. Preserve AES/GCM/NoPadding, initialization-before-finalization within each operation, and the existing IV-prefixed ciphertext representation; do not pin or otherwise alter protocol parameters for this order-only repair.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Cipher.html) — Documents `Cipher` operations; successful `doFinal` reset/reuse; GCM unique-IV and re-initialization guidance; AEAD AAD ordering; and lack of a Javadoc-defined storage/wire migration procedure.
- [official](https://docs.oracle.com/javase/8/docs/api/javax/crypto/Cipher.html) — Documents the same relevant post-`doFinal` reset behavior and GCM re-initialization guidance in Java SE 8.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Cipher.crysl) — Contains `SPEC javax.crypto.Cipher`, the enumerated event method declarations, and `ORDER` expression `Get, Init+, AADUpdate*, WKB+ | (FINWOU | (Update+, DoFinal))+`.
- [primary](https://raw.githubusercontent.com/vitorpamplona/amethyst/main/commons/src/jvmMain/kotlin/com/vitorpamplona/amethyst/commons/model/preferences/SecretEncryption.jvm.kt) — `SecretEncryption` declares `private const val TRANSFORMATION = "AES/GCM/NoPadding"` and uses it for `Cipher.getInstance(TRANSFORMATION)`.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — A cipher transformation may specify algorithm, mode, and padding, and the specification recommends fully specifying those components.
