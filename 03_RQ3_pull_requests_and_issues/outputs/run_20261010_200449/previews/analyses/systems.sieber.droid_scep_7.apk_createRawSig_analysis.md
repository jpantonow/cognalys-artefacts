<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `createRawSig`

**Project:** `systems.sieber.droid_scep_7.apk`  
**Class:** `org.bouncycastle.operator.jcajce.JcaContentVerifierProviderBuilder`  
**Specification:** `SignatureSpec`  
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

expecting one of SHA256withRSA,SHA256withECDSA,SHA256withDSA,SHA384withRSA,SHA512withRSA,SHA384withECDSA,SHA512withECDSA but found NONEWITHRSA

## Confirmed cause

No source-level cause for the reported algorithm constraint is established. The cached third-party createRawSig bytecode initializes a helper-returned Signature, but the algorithm acquisition is in unavailable OperatorHelper.createRawSignature code; no reviewed source binds that Signature to NONEwithRSA (CLM-001, CLM-002).

## Confirmed facts

- The cached org.bouncycastle:bcpkix-jdk18on:1.79 bytecode defines JcaContentVerifierProviderBuilder.createRawSig(AlgorithmIdentifier, PublicKey), which obtains a Signature from OperatorHelper.createRawSignature, conditionally initializes it for verification with the supplied PublicKey, and returns it.
- SignatureSpec is declared for java.security.Signature and constrains the algorithm bound by its modeled getInstance events to seven literal algorithm names.
- NONEwithRSA is a documented no-digest RSA Signature algorithm name, and JCA standard algorithm names are case-insensitive.
- The application build declares com.google.code.jscep:jscep:3.0.1 directly.
- The supplied evidence does not establish that the resolved or packaged application uses the cached bcpkix-jdk18on:1.79 artifact rather than another selected version.

## Unsupported hypotheses

None reported.

## Missing evidence

- Which resolved or packaged artifact version supplies the reported JcaContentVerifierProviderBuilder class.
- Whether OperatorHelper.createRawSignature performs a modeled Signature.getInstance call and, if so, which algorithm string it supplies.
- Whether the PublicKey passed to initVerify satisfies SignatureSpec's generatedPubkey provenance predicate.
- Whether a downstream consumer updates and verifies the returned Signature on the same object and rejects false verification results.
- Which provider and protocol configuration determine support and interoperability for NONEwithRSA or any alternative algorithm.

## Predicate assessment

### `The algorithm argument to each modeled java.security.Signature.getInstance call is one of the seven SignatureSpec allowlisted names.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-004. The rule defines this allowlist, but the supplied cached target bytecode has no direct getInstance call and the opaque helper implementation that may acquire the Signature is not supplied. No source evidence binds an algorithm value for the relevant Signature object.

### `The Signature instance used for verification is acquired through a modeled getInstance call before its initVerify call on that same instance.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-004. The cached target bytecode passes the Signature returned by OperatorHelper.createRawSignature to initVerify, but the helper implementation is unavailable. Therefore the acquisition event and same-object ordering cannot be established.

### `The PublicKey supplied to the modeled initVerify(PublicKey) call satisfies the generatedPubkey[publicKey] provenance predicate required by SignatureSpec.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-004. The target bytecode passes the createRawSig PublicKey parameter to Signature.initVerify, but it supplies no detector provenance fact or key-origin evidence. SignatureSpec does not define this predicate from the Java type alone.

### `The verification branch reaches a modeled verify call after initialization on the same Signature object, with only zero or more modeled update calls before verification.` — unknown (the evidence does not decide)

Evidence IDs: BYTE-001, WEB-004. createRawSig returns an initialized Signature object. The supplied target bytecode contains no update or verify call, and no source or object-sensitive trace for downstream consumers is supplied.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** First resolve the application's actual Gradle/APK dependency graph to identify the coordinate and version shipping org.bouncycastle.operator.jcajce.JcaContentVerifierProviderBuilder. Then obtain the selected artifact's OperatorHelper.createRawSignature implementation to bind the Signature.getInstance algorithm. A dependency change is supportable only if an advisory, Bouncy Castle release note, or upstream fix commit identifies that selected version as defective and a later version as fixed. Do not propose upgrading com.google.code.jscep:jscep from cached carrier metadata alone: the supplied evidence does not resolve the application's selected graph.

- The cached org.bouncycastle:bcpkix-jdk18on:1.79 bytecode defines JcaContentVerifierProviderBuilder.createRawSig(AlgorithmIdentifier, PublicKey), which obtains a Signature from OperatorHelper.createRawSignature, conditionally initializes it for verification with the supplied PublicKey, and returns it.
- SignatureSpec is declared for java.security.Signature and constrains the algorithm bound by its modeled getInstance events to seven literal algorithm names.
- NONEwithRSA is a documented no-digest RSA Signature algorithm name, and JCA standard algorithm names are case-insensitive.
- The supplied evidence does not establish that the resolved or packaged application uses the cached bcpkix-jdk18on:1.79 artifact rather than another selected version.

## Forward compatibility

**Status:** `unknown`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-005

**Strategy:** First resolve the application's actual Gradle/APK dependency graph to identify the coordinate and version shipping org.bouncycastle.operator.jcajce.JcaContentVerifierProviderBuilder. Then obtain the selected artifact's OperatorHelper.createRawSignature implementation to bind the Signature.getInstance algorithm. A dependency change is supportable only if an advisory, Bouncy Castle release note, or upstream fix commit identifies that selected version as defective and a later version as fixed. Do not propose upgrading com.google.code.jscep:jscep from cached carrier metadata alone: the supplied evidence does not resolve the application's selected graph.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/Signature.html) — `Signature` governs generation and verification of digital signatures and documents its API lifecycle and scheme-dependent output representation.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — `NONEwithRSA` is a documented no-digest RSA signature algorithm; JCA standard names are case-insensitive.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — The reviewed Java SE 25 SunRsaSign table does not list `NONEwithRSA`.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Signature.crysl) — The rule declares `SPEC java.security.Signature`, enumerates its matched events, and constrains `algorithm` to seven literal names.
