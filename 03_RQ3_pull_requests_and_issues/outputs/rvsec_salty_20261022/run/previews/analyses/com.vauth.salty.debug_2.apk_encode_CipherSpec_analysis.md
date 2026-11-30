<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `encode`

**Project:** `com.vauth.salty.debug_2.apk`  
**Class:** `com.vauth.salty.utils.HashUtils`  
**Specification:** `CipherSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `unknown`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the key given to Cipher.init was already reported by the specification that produced it

## Confirmed cause

The dynamic analysis observed this violation while the app ran: the key given to Cipher.init was already reported by the specification that produced it

## Confirmed facts

- HashUtils.encode obtains a javax.crypto.Cipher for AES/GCM/NoPadding, initializes it for encryption with a derived key and GCMParameterSpec, and performs one input-bearing doFinal call.
- HashUtils.decode reconstructs an IV-prefixed ciphertext envelope, initializes a new AES/GCM/NoPadding Cipher for decryption, and finalizes over the extracted encrypted bytes.
- The encryption key is produced by the source's PBKDF2WithHmacSHA256 SecretKeyFactory path using a PBEKeySpec constructed from userSalt and combinedSalt, then wrapped in a SecretKeySpec for AES.
- The configured AES/GCM/NoPadding encryption/decryption flow is an authenticated-encryption configuration whose tag is included with ciphertext and verified by decryption finalization.
- SaltyViewModel.encodeMessage calls HashUtils.encode with its message and salt parameters and conditionally constructs a MessageEntry containing the plaintext message, encoded result, and salt.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the PBKDF2/SecretKeyFactory-derived SecretKeySpec carries any formal CipherSpec key-provenance predicate remains unresolved because the producer-rule definitions were not supplied.
- Whether the deployed Android/JCA provider supports and successfully executes AES/GCM/NoPadding for all relevant runtime environments is runtime-dependent.
- Whether encrypted values must interoperate with pre-existing stored ciphertext, another application version, a peer, or an external protocol is not established.
- Whether the plaintext passed to encode has previously been MACed in the detector's predicate sense is runtime-dependent.

## Predicate assessment

### `The encryption cipher uses an AES/GCM/NoPadding transformation permitted by the CipherSpec AES transformation constraint.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. HashUtils defines ALGORITHM as "AES/GCM/NoPadding" and passes it to Cipher.getInstance. CipherSpec restricts AES to GCM, CTR, CTS, CFB, or OFB with NoPadding.

### `The encryption Cipher object is obtained before it is initialized, and is initialized before its input-bearing doFinal call.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001, SEQ-001. Within encode, the source creates a local Cipher with Cipher.getInstance, invokes init on that local, then invokes doFinal with the message bytes. This is the required Get–Init–finalization ordering for the one-shot operation.

### `The encryption initialization mode is permitted by CipherSpec.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The encryption initialization passes Cipher.ENCRYPT_MODE, and CipherSpec permits encryption/decryption/wrap/unwrap mode values for its modeled initialization events.

### `The GCM initialization material passed to Cipher.init is randomized or prepared as required for GCM initialization.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, CONST-001. The IV argument flowing into GCMParameterSpec is recorded as built from the compiled GCM_IV_LENGTH constant through iv = ByteArray(GCM_IV_LENGTH). Constant material is neither randomized nor prepared material for a rule requiring randomized or prepared initialization material.

### `The GCM IV values used for encryption are unique for each encryption performed with the same key.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, CONST-001. The IV material supplied to GCMParameterSpec is recorded as constant material derived from the compiled GCM_IV_LENGTH value; such material has the same bytes across runs and therefore does not provide a unique IV lifecycle.

### `The key passed to the encryption Cipher.init call has one of CipherSpec's required key-provenance predicates.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source derives key through PBEKeySpec, SecretKeyFactory.generateSecret, and SecretKeySpec, but the supplied evidence does not include formal producer rules establishing that this path produces CipherSpec's generatedKey, generatedPubkey, or generatedPrivkey predicate. The runtime monitor recorded no observed required producer for the key object in two runs, but that observation does not define the formal producer predicates.

### `The plaintext submitted to the modeled encryption doFinal overload satisfies CipherSpec's required non-MACed-plaintext predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The input is the run-time message parameter converted to UTF-8 bytes. The supplied source and runtime evidence do not establish whether that input has previously been MACed in the sense of CipherSpec's macced predicate.

### `The encryption Cipher instance is not reused across encode invocations.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. encode creates cipher as a method-local value with Cipher.getInstance and does not return or store that Cipher object. Each invocation reaches a new local factory call.

### `The authenticated ciphertext output produced by successful AES/GCM encryption is supplied to the corresponding decryption finalization operation.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, WEB-001. encode concatenates iv and encryptedBytes before Base64 encoding. decode Base64-decodes the value, extracts the IV prefix, passes the remaining encryptedBytes to a Cipher initialized for decryption, and calls doFinal. Cipher documentation states that AEAD encryption appends the authentication tag to ciphertext and verifies it during decryption.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The GCM initialization material passed to Cipher.init is randomized or prepared as required for GCM initialization.**
  The IV argument flowing into GCMParameterSpec is recorded as built from the compiled GCM_IV_LENGTH constant through iv = ByteArray(GCM_IV_LENGTH). Constant material is neither randomized nor prepared material for a rule requiring randomized or prepared initialization material.

- **The GCM IV values used for encryption are unique for each encryption performed with the same key.**
  The IV material supplied to GCMParameterSpec is recorded as constant material derived from the compiled GCM_IV_LENGTH value; such material has the same bytes across runs and therefore does not provide a unique IV lifecycle.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not alter the PBKDF2-derived key path until the applicable producer-predicate rules establish whether it fails CipherSpec's required key provenance. If a compliant change is later established, it must preserve decode compatibility for the existing IV-prefixed AES/GCM envelope or explicitly address any persisted/external ciphertext contract.

- The encryption key is produced by the source's PBKDF2WithHmacSHA256 SecretKeyFactory path using a PBEKeySpec constructed from userSalt and combinedSalt, then wrapped in a SecretKeySpec for AES.
- CipherSpec requires a key initialization argument to carry generatedKey, generatedPubkey, or generatedPrivkey provenance evidence, but the supplied evidence does not establish that the PBKDF2-derived key carries one of those predicates.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-003, CLM-004

**Strategy:** Do not alter the PBKDF2-derived key path until the applicable producer-predicate rules establish whether it fails CipherSpec's required key provenance. If a compliant change is later established, it must preserve decode compatibility for the existing IV-prefixed AES/GCM envelope or explicitly address any persisted/external ciphertext contract.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Cipher.html) — Cipher governs encryption, decryption, key wrapping, and key unwrapping; documents initialization and AEAD/nonce requirements; and does not prescribe a CrySL-specific provenance remediation or universal migration process.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Cipher.crysl) — The rule declares `SPEC javax.crypto.Cipher`, models specified Cipher method events, constrains their argument forms, and requires `generatedKey[key, alg(transformation)] || generatedPubkey[key] || generatedPrivkey[key];` for its key argument.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/KeyGenerator.html) — KeyGenerator is the JCA API for generating secret keys and recommends explicit initialization rather than relying on provider-specific defaults.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/AlgorithmParameters.html) — AlgorithmParameters supports parameter encodings via `getEncoded()` and initialization from encoded bytes via `init(byte[])`.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Oracle recommends fully specifying algorithm/mode/padding, cautions against ECB for multi-block encryption, and advises general-purpose applications not to select a provider unless necessary.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — JCA is provider-based and identifies interoperability, including potential cross-provider key use for the same algorithms, as a design goal.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/GCMParameterSpec.html) — `GCMParameterSpec` is documented as available since Java 7.
- [official](https://kotlinlang.org/spec/packages-and-imports.html) — The supplied imports do not establish which declaration, if any, binds the unqualified identifier `ALGORITHM`.
- [official](https://developer.android.com/reference/javax/crypto/Cipher) — `Cipher.getInstance(String)` takes a transformation string, with documented forms such as `algorithm` or `algorithm/mode/padding`.
- [official](https://developer.android.com/build/gradle-tips) — Android Gradle supports generated `BuildConfig` fields, whose values can depend on build configuration.
- [official](https://developer.android.com/reference/tools/gradle-api/8.3/com/android/build/api/variant/BuildConfigField) — Android Gradle exposes generated build-config fields through its variant API.
