<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `getCipherFromPassphrase`

**Project:** `org.jimvixx.smsecure.debug_10400.apk`  
**Class:** `org.jimvixx.smsecure.crypto.MasterSecretUtil`  
**Specification:** `CipherSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `UNCONFIRMED_FINDING`

## Interpretation

No root cause was confirmed. This may be a false positive, but it can also mean that required runtime or source evidence is missing.

## Evidence status

- **Cause:** `unknown`
- **Detector violation:** `unknown`
- **Runtime security impact:** `not_established`
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the key given to Cipher.init was already reported by the specification that produced it

## Confirmed cause

No source-level cause is confirmed: the key derived by SecretKeyFactory.generateSecret is passed to Cipher.init, but whether it lacks CipherSpec's required key-provenance predicate is unresolved.

## Confirmed facts

- CipherSpec governs resolved uses of javax.crypto.Cipher, and the target source imports and invokes javax.crypto.Cipher.
- getCipherFromPassphrase obtains a Cipher using Cipher.getInstance(key.getAlgorithm()), initializes it with opMode, key, and a PBEParameterSpec built from salt and iterations, and returns that Cipher.
- The target key is derived by SecretKeyFactory.getInstance("PBEWITHSHA1AND128BITAES-CBC-BC").generateSecret(new PBEKeySpec(passphrase.toCharArray(), salt, iterations)) before being supplied to Cipher.init.
- The target's resolved encryption and decryption callers pass Cipher.ENCRYPT_MODE and Cipher.DECRYPT_MODE, respectively, and finalize using cipher.doFinal(data).
- The master-secret persistence flow appends an HmacSHA1 result to passphrase-encrypted bytes and verifies that MAC before decrypting those bytes.

## Unsupported hypotheses

None reported.

## Missing evidence

- What concrete transformation string does the SecretKey returned by getKeyFromPassphrase report through getAlgorithm() at runtime?
- Which JCA/Android provider implements that transformation, and what mode, padding, IV, and parameter behavior does it select?
- Does the installed CrySL ruleset produce generatedKey, generatedPubkey, or generatedPrivkey evidence for the SecretKeyFactory-generated key used here?
- Which exact CipherSpec constraint or predicate caused the reported diagnostic? The diagnostic report itself is not decision evidence, and the supplied source facts do not determine that category.
- Does the actual transformation require a unique IV or nonce, and if so, what source establishes its generation, storage, and non-reuse lifecycle?

## Predicate assessment

### `Each Cipher returned by getCipherFromPassphrase is obtained with Cipher.getInstance, initialized with cipher.init, and then processed by a one-shot cipher.doFinal call on the returned Cipher at each resolved caller.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, CALL-001, CALL-002, SPEC-001. The target constructs a javax.crypto.Cipher, initializes that local variable, returns it, and each of the two resolved callers invokes cipher.doFinal(data) on its returned local Cipher. This satisfies the evidenced Get → Init → one-shot finalization order for those callers.

### `The Cipher initialization mode supplied to getCipherFromPassphrase is an encryption or decryption mode at every resolved caller in the supplied repository scope.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, CALL-001, CALL-002. encryptWithPassphrase passes Cipher.ENCRYPT_MODE and decryptWithPassphrase passes Cipher.DECRYPT_MODE to getCipherFromPassphrase. These are the only resolved callers supplied for the private method.

### `The transformation passed to Cipher.getInstance satisfies the applicable CipherSpec transformation and padding constraints.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-003. The factory argument is key.getAlgorithm(). The source establishes neither the concrete string returned by that call nor the selected provider behavior, so it does not establish the resulting transformation, mode, or padding against the CipherSpec allow-list.

### `The key supplied to Cipher.init has a CipherSpec-required key-provenance predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-005. The key flows from SecretKeyFactory.generateSecret(PBEKeySpec) into cipher.init. CipherSpec requires generatedKey, generatedPubkey, or generatedPrivkey evidence for key initialization, but the supplied evidence does not establish that the detector's installed rules produce one of those predicates for this SecretKeyFactory result.

### `The PBEParameterSpec supplied to Cipher.init satisfies every CipherSpec parameter-preparation predicate applicable to the actual transformation and initialization overload.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source supplies new PBEParameterSpec(salt, iterations), but the actual transformation and the availability of applicable CrySL prepared-parameter predicates are not established.

### `Encrypted master-secret data is MAC-verified before decryptWithPassphrase decrypts it.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. getMasterSecret first passes encryptedAndMacdMasterSecret to verifyMac; verifyMac recomputes HmacSHA1 over the separated encrypted bytes and returns those bytes only when Arrays.equals(givenMac, localMac) holds. The returned encryptedMasterSecret is then passed to decryptWithPassphrase.

### `Encryption under a reused key uses a nonce or IV lifecycle that meets the requirements of the actual Cipher transformation.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, WEB-001. The target passes a PBEParameterSpec containing salt and iterations, but the concrete transformation, provider interpretation of those parameters, and any IV or nonce lifecycle are not established by the supplied source.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not change the cipher construction until the actual transformation/provider semantics and the installed predicate-producing rule coverage are established. Any eventual replacement must preserve decryptability of already persisted master-secret ciphertext or provide a verified format/version migration path.

- CipherSpec governs resolved uses of javax.crypto.Cipher, and the target source imports and invokes javax.crypto.Cipher.
- getCipherFromPassphrase obtains a Cipher using Cipher.getInstance(key.getAlgorithm()), initializes it with opMode, key, and a PBEParameterSpec built from salt and iterations, and returns that Cipher.
- The target key is derived by SecretKeyFactory.getInstance("PBEWITHSHA1AND128BITAES-CBC-BC").generateSecret(new PBEKeySpec(passphrase.toCharArray(), salt, iterations)) before being supplied to Cipher.init.
- The target's resolved encryption and decryption callers pass Cipher.ENCRYPT_MODE and Cipher.DECRYPT_MODE, respectively, and finalize using cipher.doFinal(data).
- The master-secret persistence flow appends an HmacSHA1 result to passphrase-encrypted bytes and verifies that MAC before decrypting those bytes.
- The supplied evidence does not establish the concrete value returned by key.getAlgorithm() at runtime.
- The supplied evidence does not establish that the SecretKeyFactory result carries one of the CrySL key-provenance predicates required by CipherSpec.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005, CLM-006, CLM-007

**Strategy:** Do not change the cipher construction until the actual transformation/provider semantics and the installed predicate-producing rule coverage are established. Any eventual replacement must preserve decryptability of already persisted master-secret ciphertext or provide a verified format/version migration path.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Cipher.html) — `Cipher` governs encryption/decryption and key wrapping/unwrapping; it documents correct initialization and processing behavior, recommends fully specified transformations, and specifies GCM IV/AAD requirements.
- [official](https://developer.android.com/reference/javax/crypto/Cipher) — Core `Cipher` APIs are listed from API level 1, while the cited Android reference identifies differing platform availability for particular AEAD facilities.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/Key.html) — `java.security.Key` declares `String getAlgorithm()`, which returns the standard algorithm name associated with a key.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/SecretKey.html) — `SecretKey` extends `java.security.Key`, so it inherits `getAlgorithm()` rather than declaring it itself.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Cipher.crysl) — The rule is scoped by `SPEC javax.crypto.Cipher` and contains the quoted key provenance condition `generatedKey[key, alg(transformation)] || generatedPubkey[key] || generatedPrivkey[key];`.
