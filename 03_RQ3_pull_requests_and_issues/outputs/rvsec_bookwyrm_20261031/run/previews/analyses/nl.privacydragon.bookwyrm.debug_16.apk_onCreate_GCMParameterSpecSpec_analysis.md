<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `onCreate`

**Project:** `nl.privacydragon.bookwyrm.debug_16.apk`  
**Class:** `nl.privacydragon.bookwyrm.StartActivity`  
**Specification:** `GCMParameterSpecSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `complete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the IV material was not observed to come from a randomized source

## Confirmed cause

The governed two-argument javax.crypto.spec.GCMParameterSpec constructor receives codeMagic.getBytes() as its IV argument (CLM-001). CONST-001 establishes that this byte material is derived from compiled-in constant sources rather than randomized or prepared material, violating the rule's required randomized[src] predicate.

## Confirmed facts

- StartActivity constructs the governed javax.crypto.spec.GCMParameterSpec using the two-argument form with tag length 128 and codeMagic.getBytes() as IV material.
- StartActivity configures Cipher with the transformation AES/GCM/NoPadding, initializes it in DECRYPT_MODE using the GCMParameterSpec, and later invokes doFinal on Base64-decoded persisted password bytes.
- MainActivity conditionally creates an AES AndroidKeyStore key under alias BookWyrm when that alias is absent, then configures an AES/GCM/NoPadding encryption Cipher using a GCMParameterSpec with tag length 128.
- The reviewed source persists both the encryption IV-source string and Base64-encoded ciphertext, and the StartActivity source retrieves corresponding values for decryption.
- The runtime detector measured two distinct fingerprints for the byte material reaching its governed call over two reporting runs; that measurement does not establish the expression or provenance that produced the bytes.
- The GCMParameterSpec rule is a constructor-parameter rule and does not itself establish later Cipher initialization, successful encryption or decryption, key provenance, authentication-result handling, or IV uniqueness.

## Unsupported hypotheses

None reported.

## Missing evidence

- How the CrySL rule operationally defines randomized[src] and which source or runtime provenance it accepts.
- How the rule's offset and len constraints apply to its two-argument c1 event, where neither value is bound by that event.
- Whether all actual AES-GCM encryptions under the BookWyrm key have distinct IV values.
- Whether a previously existing BookWyrm AndroidKeyStore alias is an AES key accepted by the active provider for AES/GCM/NoPadding.
- Which provider performs the configured AES/GCM/NoPadding operations and whether it accepts the actual parameters at runtime.

## Predicate assessment

### `The GCM authentication-tag length supplied to the two-argument GCMParameterSpec constructor is one of the rule's permitted values.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The constructor is invoked with literal tag length 128, and the rule permits 96, 104, 112, 120, or 128.

### `The IV byte material supplied to the GCMParameterSpec constructor comes from randomized material.` — violated (the requirement does not hold)

Evidence IDs: CONST-001, SRC-001. The constructor receives codeMagic.getBytes(). CONST-001 records that this material is built through codeMagic from compiled-in constant sources; under the supplied CONST evidence semantics, such material is neither randomized nor prepared material. The target source confirms the same codeMagic.getBytes() argument reaches the constructor.

### `The two-argument GCMParameterSpec constructor invocation satisfies the rule's range and nonempty-length constraints.` — unknown (the evidence does not decide)

Evidence IDs: SPEC-001. The rule declares length[src] >= offset + len, offset >= 0, and len > 0, but its c1 two-argument event does not bind offset or len. The supplied rule source does not define how those constraints are evaluated for c1.

### `A recognized GCMParameterSpec constructor event occurs as the rule's complete modeled constructor sequence.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The imported GCMParameterSpec is constructed with the two-argument form (128, codeMagic.getBytes()), which is the c1 event recognized by the specification; its ORDER permits either c1 or c2 as the complete modeled sequence.

### `Each AES-GCM encryption under a given key uses an IV different from every other encryption under that key.` — unknown (the evidence does not decide)

Evidence IDs: SRC-003, WEB-002, WEB-003. The source conditionally creates the key under alias BookWyrm, generates a magicCode for encryption, and retains that key alias across uses. It does not establish the values or uniqueness of IV material across all encryption invocations, and no evidence establishes a complete lifecycle of encryptions for that key.

### `The key supplied to the StartActivity decryption Cipher.init call is an AES key suitable for the selected AES/GCM/NoPadding transformation.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SRC-003. StartActivity retrieves a generic Key from AndroidKeyStore under alias BookWyrm. MainActivity conditionally creates an AES key for that alias only when it is absent, but the supplied evidence does not establish the actual key type for every existing alias state or a successful provider initialization.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The IV byte material supplied to the GCMParameterSpec constructor comes from randomized material.**
  The constructor receives codeMagic.getBytes(). CONST-001 records that this material is built through codeMagic from compiled-in constant sources; under the supplied CONST evidence semantics, such material is neither randomized nor prepared material. The target source confirms the same codeMagic.getBytes() argument reaches the constructor.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Replace the encryption-side magicCode IV producer with fresh cryptographically random IV bytes, persist an unambiguous representation with the corresponding ciphertext, and have decryption recover exactly those persisted bytes. Preserve a decoder path for existing R.string.q/R.string.pw entries so data written before the change remains decryptable; do not generate a replacement IV during decryption.

- StartActivity constructs the governed javax.crypto.spec.GCMParameterSpec using the two-argument form with tag length 128 and codeMagic.getBytes() as IV material.
- StartActivity configures Cipher with the transformation AES/GCM/NoPadding, initializes it in DECRYPT_MODE using the GCMParameterSpec, and later invokes doFinal on Base64-decoded persisted password bytes.
- MainActivity conditionally creates an AES AndroidKeyStore key under alias BookWyrm when that alias is absent, then configures an AES/GCM/NoPadding encryption Cipher using a GCMParameterSpec with tag length 128.
- The reviewed source persists both the encryption IV-source string and Base64-encoded ciphertext, and the StartActivity source retrieves corresponding values for decryption.
- The GCMParameterSpec rule is a constructor-parameter rule and does not itself establish later Cipher initialization, successful encryption or decryption, key provenance, authentication-result handling, or IV uniqueness.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-006

**Strategy:** Replace the encryption-side magicCode IV producer with fresh cryptographically random IV bytes, persist an unambiguous representation with the corresponding ciphertext, and have decryption recover exactly those persisted bytes. Preserve a decoder path for existing R.string.q/R.string.pw entries so data written before the change remains decryptable; do not generate a replacement IV during decryption.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/GCMParameterSpec.html) — `GCMParameterSpec` holds GCM IV and tag-length parameters; it is available since Java 7 and provider support for tag lengths can vary.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Cipher.html) — For GCM encryption using a given key, callers should reinitialize with GCM parameters having a different IV after each encryption.
- [official](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf) — NIST permits deterministic and RBG-based IV construction frameworks and recommends 96-bit IV support for interoperability, efficiency, and simpler design.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/GCMParameterSpec.crysl) — The rule is scoped to `javax.crypto.spec.GCMParameterSpec`, recognizes two- and four-argument constructor-shaped events, constrains their declared values, and requires `randomized[src]`.
