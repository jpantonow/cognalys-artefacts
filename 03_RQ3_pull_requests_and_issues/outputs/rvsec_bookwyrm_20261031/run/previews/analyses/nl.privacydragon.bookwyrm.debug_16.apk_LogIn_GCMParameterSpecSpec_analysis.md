<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `LogIn`

**Project:** `nl.privacydragon.bookwyrm.debug_16.apk`  
**Class:** `nl.privacydragon.bookwyrm.MainActivity`  
**Specification:** `GCMParameterSpecSpec`  
**Decision:** `MULTI_FILE_FIX_PROPOSED_FOR_REVIEW`  
**Review status:** `PROPOSED_FIX_REQUIRES_REVIEW`

## Interpretation

A complete candidate patch was generated from confirmed evidence, but residual assumptions require human review. It is explicitly blocked from automatic application and publication.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `unknown`
- **Scope:** `incomplete`
- **Generation:** `supported_for_review`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the IV material was not observed to come from a randomized source

## Confirmed cause

The dynamic analysis observed this violation while the app ran: the IV material was not observed to come from a randomized source

## Confirmed facts

- LogIn constructs the exact imported javax.crypto.spec.GCMParameterSpec type through its two-argument constructor with tag length 128 and magicCode.getBytes() as the source bytes.
- The constructed GCMParameterSpec is supplied to an AES/GCM/NoPadding Cipher initialized in ENCRYPT_MODE, followed by a doFinal call over the password bytes.
- getRandomString constructs a 12-character string by repeatedly selecting characters with an instance of java.util.Random.
- At the governed call, the runtime measurement recorded two distinct fingerprints of the supplied byte-array material across two reporting runs.
- LogIn persists both the Base64-encoded encryption output and the string whose bytes supplied its GCMParameterSpec.
- StartActivity reads the persisted password ciphertext and IV string, creates a GCMParameterSpec from the IV string bytes, and uses it to initialize an AES/GCM/NoPadding Cipher in DECRYPT_MODE before decrypting the decoded ciphertext.
- The source contains an AndroidKeyStore AES key-generation path for a missing BookWyrm alias and retrieves the BookWyrm alias for the visible encryption path.
- The selected GCMParameterSpec specification requires randomized[src], but does not define which source, data-flow, or runtime evidence establishes that semantic predicate.
- GCM encryption with a given key requires a different IV for each encryption according to the cited Cipher documentation.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether magicCode.getBytes() satisfies the CrySL rule's semantic randomized[src] predicate.
- Whether the BookWyrm key is used for more than the visible encryption path and whether every actual encryption under that key has a distinct IV.
- Whether the key retrieved from a pre-existing BookWyrm alias was generated through the source-defined AES AndroidKeyStore generation path.
- Which provider services AES/GCM/NoPadding in deployment and whether it accepts the selected GCM configuration.
- Whether separately stored ciphertext and IV values retain a complete, atomic record association across application updates or interrupted writes.

## Predicate assessment

### `A recognized two-argument javax.crypto.spec.GCMParameterSpec constructor event occurs in LogIn.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. LogIn imports GCMParameterSpec and constructs new GCMParameterSpec(128, magicCode.getBytes()); the selected specification recognizes its two-argument constructor event c1.

### `The GCM authentication-tag length passed to the recognized constructor is in the specification allow-list.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The constructor receives the literal 128, and the specification allow-list includes 128.

### `The byte array supplied as src to the recognized GCMParameterSpec constructor satisfies randomized[src].` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The source derives the bytes from magicCode, which is returned by getRandomString() using java.util.Random. The runtime measurement observed two distinct byte-array fingerprints in two runs. However, the specification does not define the operational evidence needed to establish its semantic randomized[src] predicate, and neither the source nor the measurement establishes that predicate.

### `The global offset and len conditions of the selected specification are satisfied for the two-argument constructor event.` — unknown (the evidence does not decide)

Evidence IDs: SPEC-001. The invoked c1 constructor has no offset or len arguments, while the specification's global constraints reference both variables and does not state how they are evaluated for c1.

### `The Cipher used for the protected password is initialized with the constructed GCMParameterSpec before its encryption doFinal call.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. LogIn creates an AES/GCM/NoPadding Cipher, passes the GCMParameterSpec to c.init in ENCRYPT_MODE, and subsequently invokes c.doFinal(pass.getBytes()).

### `The declared Cipher transformation for the protected password is AES/GCM/NoPadding.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. LogIn calls Cipher.getInstance("AES/GCM/NoPadding").

### `Every GCM encryption using the BookWyrm key uses an IV distinct from every other encryption using that key.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, RUN-001, WEB-002. LogIn invokes getRandomString() before each execution of its visible encryption path, but source and two observed runs do not establish uniqueness across all actual encryptions using the persistent BookWyrm alias. The documented GCM operational requirement is a different IV for each encryption using a given key.

### `The IV material used by LogIn encryption is retained for the later decryption path.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SRC-006. LogIn stores magicCode in SharedPreferences under getString(R.string.q). StartActivity reads codeMagic using the same preferences-name/key expression and supplies codeMagic.getBytes() to its GCMParameterSpec for DECRYPT_MODE.

### `When the BookWyrm alias is absent, the source configures an AES AndroidKeyStore key-generation path before generating that key.` — confirmed (the requirement holds)

Evidence IDs: SRC-001. The absent-alias branch obtains an AES KeyGenerator from AndroidKeyStore, configures GCM block mode and no padding, and invokes generateKey().

### `The key actually retrieved from the pre-existing BookWyrm alias has the same source-defined generation provenance.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The code retrieves the alias regardless of whether it already existed. The supplied source does not establish how a key that predated this execution was generated or provisioned.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** No source change is safe to generate until the rule's operational meaning of randomized[src] is established. Any eventual change must preserve the persisted ciphertext/IV representation and the decrypting reader's ability to consume values already stored under the existing preference keys.

- LogIn constructs the exact imported javax.crypto.spec.GCMParameterSpec type through its two-argument constructor with tag length 128 and magicCode.getBytes() as the source bytes.
- getRandomString constructs a 12-character string by repeatedly selecting characters with an instance of java.util.Random.
- At the governed call, the runtime measurement recorded two distinct fingerprints of the supplied byte-array material across two reporting runs.
- The selected GCMParameterSpec specification requires randomized[src], but does not define which source, data-flow, or runtime evidence establishes that semantic predicate.
- GCM encryption with a given key requires a different IV for each encryption according to the cited Cipher documentation.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-003, CLM-004, CLM-008, CLM-009

**Strategy:** No source change is safe to generate until the rule's operational meaning of randomized[src] is established. Any eventual change must preserve the persisted ciphertext/IV representation and the decrypting reader's ability to consume values already stored under the existing preference keys.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/spec/GCMParameterSpec.html) — `GCMParameterSpec` holds GCM IV and tag-length parameters; it is available since Java 7 and provider support for tag lengths can vary.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Cipher.html) — For GCM encryption using a given key, callers should reinitialize with GCM parameters having a different IV after each encryption.
- [official](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf) — NIST permits deterministic and RBG-based IV construction frameworks and recommends 96-bit IV support for interoperability, efficiency, and simpler design.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/GCMParameterSpec.crysl) — The rule is scoped to `javax.crypto.spec.GCMParameterSpec`, recognizes two- and four-argument constructor-shaped events, constrains their declared values, and requires `randomized[src]`.
- [official](https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-38d.pdf) — NIST SP 800-38D specifies GCM and permits deterministic and RBG-based IV constructions while requiring controlled IV uniqueness for each key.
- [official](https://docs.oracle.com/javase/7/docs/api/javax/crypto/spec/GCMParameterSpec.html) — `GCMParameterSpec` contains the GCM IV and tag length, and its constructor copies the provided IV bytes.
