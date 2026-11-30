<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `compute`

**Project:** `com.afkanerd.deku_83.apk`  
**Class:** `com.google.crypto.tink.subtle.PrfAesCmac`  
**Specification:** `CipherSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `UNCONFIRMED_FINDING`

## Interpretation

No root cause was confirmed. This may be a false positive, but it can also mean that required runtime or source evidence is missing.

## Evidence status

- **Cause:** `unknown`
- **Detector violation:** `unknown`
- **Runtime security impact:** `unknown`
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting a transformation admitted by CipherTransformationUtil (expert Cipher.crysl) but found AES/ECB/NoPadding

## Confirmed cause

No source-level cause is confirmed. The only examined cached implementation delegates `compute` to a `Prf` field, while neither that cached artifact's use by the application nor a downstream governed `Cipher.getInstance` call and ECB transformation is established.

## Confirmed facts

- The supplied cached artifact com.google.crypto.tink:tink-android:1.20.0 contains com.google.crypto.tink.subtle.PrfAesCmac, including PrfAesCmac.compute(byte[], int).
- The supplied cached PrfAesCmac.compute(byte[], int) implementation delegates to com.google.crypto.tink.prf.Prf.compute(byte[], int) on its prf field.
- The supplied app build source contains a commented-out com.google.crypto.tink:tink-android declaration, so that textual occurrence does not establish an active direct declaration or a resolved version.
- The supplied CrySL rule declares SPEC javax.crypto.Cipher and restricts AES transformations to GCM, CTR, CTS, CFB, or OFB modes.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which exact artifact and version provides com.google.crypto.tink.subtle.PrfAesCmac in the reviewed application's resolved dependency graph?
- Does the deployed PrfAesCmac.compute implementation differ from the cached tink-android 1.20.0 bytecode?
- Which concrete Prf implementation is stored in PrfAesCmac.prf, and does its compute path use javax.crypto.Cipher?
- If a governed Cipher call exists, what are its resolved receiver, getInstance overload, transformation argument, initialization arguments, and event order?
- Which immutable CrySL artifact and analyzer trace produced the reported constraint result?

## Predicate assessment

### `The reviewed build resolves com.google.crypto.tink:tink-android to an exact version containing com.google.crypto.tink.subtle.PrfAesCmac.` — unknown (the evidence does not decide)

Evidence IDs: SUP-002, BYTE-001, DEP-001. The supplied app build file shows only a commented-out tink-android declaration with no version, and Gradle resolution was unavailable. A cached tink-android 1.20.0 JAR contains the class, but the evidence explicitly states that this cached version is not proven to be the analyzed APK's version.

### `The reported PrfAesCmac.compute operation contains or reaches a resolved javax.crypto.Cipher factory event governed by CipherSpec.` — unknown (the evidence does not decide)

Evidence IDs: WEB-003, BYTE-001. CipherSpec governs javax.crypto.Cipher events, including getInstance. The supplied cached 1.20.0 implementation of compute only loads its prf field and invokes Prf.compute(byte[], int); it does not establish the implementation or downstream behavior of that Prf instance. The cached artifact is also not provenance-matched to the analyzed artifact.

### `An AES transformation used by a javax.crypto.Cipher event governed by CipherSpec has a mode admitted by the supplied CrySL rule.` — unknown (the evidence does not decide)

Evidence IDs: WEB-003, BYTE-001. The supplied CrySL source restricts AES modes to GCM, CTR, CTS, CFB, or OFB. No provenance-matched Cipher.getInstance invocation, receiver, or transformation argument was supplied for the reported operation, so this requirement cannot be evaluated for the reviewed code.

### `The cached com.google.crypto.tink:tink-android:1.20.0 implementation of PrfAesCmac.compute delegates its byte-array and integer arguments to its prf field through Prf.compute(byte[], int).` — confirmed (the requirement holds)

Evidence IDs: BYTE-001. The complete supplied disassembly loads the prf field, loads compute's two arguments, invokes the Prf.compute interface method, and returns its byte-array result.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** First resolve the dependency graph and obtain provenance-matched bytecode/source for the artifact that actually supplies `com.google.crypto.tink.subtle.PrfAesCmac`. Then establish a resolved `javax.crypto.Cipher` event and its transformation on the reported path. A dependency update is supportable only if an authoritative Tink advisory, changelog, or fix commit identifies the resolved version as defective and a later version as fixed; direct versus transitive placement must then be determined from the resolved graph.

- The supplied cached artifact com.google.crypto.tink:tink-android:1.20.0 contains com.google.crypto.tink.subtle.PrfAesCmac, including PrfAesCmac.compute(byte[], int).
- The supplied cached PrfAesCmac.compute(byte[], int) implementation delegates to com.google.crypto.tink.prf.Prf.compute(byte[], int) on its prf field.
- The supplied app build source contains a commented-out com.google.crypto.tink:tink-android declaration, so that textual occurrence does not establish an active direct declaration or a resolved version.
- The supplied CrySL rule declares SPEC javax.crypto.Cipher and restricts AES transformations to GCM, CTR, CTS, CFB, or OFB modes.
- The supplied evidence does not establish that the analyzed application uses the cached tink-android 1.20.0 artifact or that the reported compute operation reaches a javax.crypto.Cipher use.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005

**Strategy:** First resolve the dependency graph and obtain provenance-matched bytecode/source for the artifact that actually supplies `com.google.crypto.tink.subtle.PrfAesCmac`. Then establish a resolved `javax.crypto.Cipher` event and its transformation on the reported path. A dependency update is supportable only if an authoritative Tink advisory, changelog, or fix commit identifies the resolved version as defective and a later version as fixed; direct versus transitive placement must then be determined from the resolved graph.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Cipher.html) — Cipher is the JCE cryptographic engine API; transformations identify requested algorithms/modes/padding; callers should explicitly specify these where required; Cipher documents parameter and AEAD behavior.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — Provider defaults may not satisfy application security requirements; ECB generally should not encrypt multiple blocks; GCM requires consistent parameters/AAD and unique key/IV pairs for encryption.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Cipher.crysl) — The rule declares `SPEC javax.crypto.Cipher`, recognizes the listed Cipher events, and restricts AES modes to GCM, CTR, CTS, CFB, or OFB.
- [official](https://docs.oracle.com/javase/8/docs/api/javax/crypto/Cipher.html) — Java SE 8 does not list `AES/GCM/NoPadding` among Cipher’s mandatory transformations.
- [official](https://docs.oracle.com/en/java/javase/17/docs/api/java.base/javax/crypto/Cipher.html) — Java SE 17 lists `AES/GCM/NoPadding` as a required transformation with a 128-bit key size.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Provider support differs by implementation, and Oracle advises general-purpose applications not to rely on a provider name being present.
