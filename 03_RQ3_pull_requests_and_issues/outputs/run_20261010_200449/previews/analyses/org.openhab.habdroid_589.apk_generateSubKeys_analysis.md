<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `generateSubKeys`

**Project:** `org.openhab.habdroid_589.apk`  
**Class:** `com.google.crypto.tink.subtle.PrfAesCmac`  
**Specification:** `CipherSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_CAUSE_ONLY_NO_SAFE_FIX`

## Interpretation

Repository behavior and a root cause were confirmed, but the detector violation itself remains unconfirmed or unknown. No safe automatic code change is authorized.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `not_confirmed`
- **Runtime security impact:** `unknown`
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting a transformation admitted by CipherTransformationUtil (expert Cipher.crysl) but found AES/ECB/NoPadding

## Confirmed cause

The bounded cached view matches the rule's documented false-positive shape of a partial dependency/program view: PrfAesCmac.generateSubKeys invokes an omitted instance() factory, so the Cipher.getInstance transformation required to assess the reported AES/ECB constraint is unavailable. The cache is also not established as the analyzed APK's packaged code. Consequently, the reported AES/ECB/NoPadding condition is not corroborated in the supplied repository evidence.

## Confirmed facts

- The supplied cached bytecode for PrfAesCmac.generateSubKeys invokes PrfAesCmac.instance(), initializes the returned javax.crypto.Cipher with mode constant 1 and keySpec, and calls Cipher.doFinal on a newly allocated 16-byte array.
- The consulted CipherSpec rule is scoped to javax.crypto.Cipher and models Cipher.getInstance as the transformation-acquisition event.
- Under the consulted CipherSpec rule, AES transformations are constrained to GCM, CTR, CTS, CFB, or OFB modes, with NoPadding required for those AES modes.
- The mobile build declares androidx.security:security-crypto through the version catalog and uses it as an implementation dependency.

## Unsupported hypotheses

None reported.

## Missing evidence

- What transformation string and provider selection, if any, are used by PrfAesCmac.instance()?
- Does PrfAesCmac.instance() invoke javax.crypto.Cipher.getInstance and return the resulting Cipher object without an intervening alias or wrapper relation?
- What algorithm and provenance does keySpec have, and do the required CrySL key-origin predicates hold?
- Which Tink artifact and exact version are resolved and packaged for the analyzed APK?
- Does the cached tink-android 1.8.0 class correspond to the analyzed APK, given the reported repository/APK version-code mismatch?
- Which immutable CipherSpec/CrySL artifact and analyzer configuration produced the reported result?

## Predicate assessment

### `The cached method's Cipher initialization uses an operation-mode value admitted by the consulted CipherSpec rule.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001, WEB-003. The cached bytecode passes integer constant 1 to javax.crypto.Cipher.init, and the consulted rule admits modes 1, 2, 3, and 4.

### `The Cipher object used for finalization is initialized before its byte-array doFinal operation in the cached generateSubKeys method.` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. The cached bytecode stores the Cipher returned by instance() in local 1, invokes init on local 1, and subsequently invokes doFinal(byte[]) on that same local.

### `The Cipher object used by the cached generateSubKeys method is obtained through a modeled javax.crypto.Cipher.getInstance event before initialization.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-003. The method calls PrfAesCmac.instance(), which returns javax.crypto.Cipher, but the supplied bytecode does not include the body of instance(). Therefore it does not establish a Cipher.getInstance invocation or its order relative to initialization.

### `The transformation for the Cipher used by the cached generateSubKeys method satisfies the consulted CipherSpec AES mode and padding constraints.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-003. The consulted rule permits AES only with GCM, CTR, CTS, CFB, or OFB and requires NoPadding for those modes. The supplied generateSubKeys bytecode does not reveal the transformation because the instance() implementation is absent.

### `The key supplied to the cached Cipher initialization satisfies the consulted CipherSpec key-origin and allowed-algorithm predicates.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-003. The bytecode passes the keySpec field, statically typed as javax.crypto.SecretKey, to Cipher.init. It does not establish the key algorithm or the CrySL predicate-producing provenance required by the consulted rule.

### `The cached bytecode is the version of PrfAesCmac packaged in the analyzed APK.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, DEP-001. The bytecode comes from a local cache entry for tink-android 1.8.0, but its requested version is not confirmed and the repository version code differs from the analyzed APK version code. No resolved dependency graph or APK inventory was supplied.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not force or constrain com.google.crypto.tink:tink-android transitively. First establish the APK's resolved dependency graph and packaged Tink coordinate, then require an authoritative Tink advisory, changelog, or fix commit identifying an affected version and fixed version. Only if the resolved graph confirms Tink is reached through androidx.security:security-crypto should a future proposal consider upgrading that parent dependency rather than pinning Tink directly.

- The supplied cached bytecode for PrfAesCmac.generateSubKeys invokes PrfAesCmac.instance(), initializes the returned javax.crypto.Cipher with mode constant 1 and keySpec, and calls Cipher.doFinal on a newly allocated 16-byte array.
- Under the consulted CipherSpec rule, AES transformations are constrained to GCM, CTR, CTS, CFB, or OFB modes, with NoPadding required for those AES modes.
- The supplied evidence does not establish the transformation string used by the Cipher returned from PrfAesCmac.instance().
- The supplied evidence does not establish an exact resolved Tink artifact and version for the analyzed APK or that the cached Tink bytecode is the APK's packaged code.
- The mobile build declares androidx.security:security-crypto through the version catalog and uses it as an implementation dependency.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-003, CLM-004, CLM-005, CLM-006

**Strategy:** Do not force or constrain com.google.crypto.tink:tink-android transitively. First establish the APK's resolved dependency graph and packaged Tink coordinate, then require an authoritative Tink advisory, changelog, or fix commit identifying an affected version and fixed version. Only if the resolved graph confirms Tink is reached through androidx.security:security-crypto should a future proposal consider upgrading that parent dependency rather than pinning Tink directly.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Cipher.html) — Documents `Cipher` semantics and recommends fully specifying algorithm, mode, and padding; documents GCM parameter/IV handling and required provider support for listed transformations.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — States that ECB should not generally be used for cryptographic applications and describes the repeated-plaintext consequence of ECB.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Cipher.crysl) — Declares `SPEC javax.crypto.Cipher`; defines the relevant `getInstance` event patterns; and states the AES mode and padding constraints quoted above.
