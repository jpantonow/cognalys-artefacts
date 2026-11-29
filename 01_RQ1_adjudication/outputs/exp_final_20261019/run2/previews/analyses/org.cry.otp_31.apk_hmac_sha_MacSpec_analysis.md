<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `hmac_sha`

**Project:** `org.cry.otp_31.apk`  
**Class:** `org.cry.otp.TOTP`  
**Specification:** `MacSpec`  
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

expecting one of HmacSHA256,HmacSHA384,HmacSHA512,HmacPBESHA1,PBEWithHmacSHA1,PBEWithHmacSHA224,PBEWithHmacSHA256,PBEWithHmacSHA384,PBEWithHmacSHA512,HMAC-SHA256,HMAC/SHA256,HMAC-SHA384,HMAC/SHA384,HMAC/SHA512,HMAC-SHA512 but found HmacSHA1

## Confirmed cause

TOTP.gen has a reachable shaType == 0 branch that selects the literal HmacSHA1 and supplies it through hmac_sha's crypto parameter to the resolved one-argument javax.crypto.Mac.getInstance call. HmacSHA1 is outside MacSpec's declared allow-list.

## Confirmed facts

- TOTP.hmac_sha invokes the one-argument javax.crypto.Mac.getInstance overload, then one-argument init, then one-argument byte-array doFinal on the resulting Mac variable.
- The only algorithm literals selected by TOTP.gen for its call to hmac_sha are HmacSHA1, HmacSHA256, and HmacSHA512.
- A source path with shaType equal to zero supplies HmacSHA1 to Mac.getInstance through the crypto parameter.
- At least one observed execution supplied HmacSHA1 to the governed call at TOTP.java:47.
- MacSpec's explicit algorithm constraint permits HmacSHA256 and HmacSHA512 but does not permit HmacSHA1.

## Unsupported hypotheses

None reported.

## Missing evidence

- What rule-defined facts, if any, establish generatedKey for a SecretKeySpec made from hmac_sha's keyBytes parameter?
- What operational meaning does MacSpec assign to encrypted and macced, and how are those predicates propagated?
- Which provider is selected at runtime for Mac.getInstance(crypto), and which provider configurations must be supported?
- Which MAC algorithm variant is required by the application's external TOTP compatibility contract?
- Whether any persistence or peer protocol represents the selected MAC algorithm or requires transition compatibility.

## Predicate assessment

### `The algorithm value supplied to the resolved one-argument javax.crypto.Mac.getInstance call belongs to the MacSpec allow-list.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001, RUN-001. The rule allow-list excludes HmacSHA1. The source selects HmacSHA1 when shaType == 0 and forwards that value through crypto to hmac_sha and then Mac.getInstance(crypto). Independently, the runtime measurement recorded HmacSHA1 reaching the governed call.

### `The observed Mac lifecycle in TOTP.hmac_sha follows the MacSpec protocol alternative Get, Init, FinalWU on the same hmac variable.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source obtains hmac through Mac.getInstance(crypto), constructs macKey, initializes that same hmac variable with hmac.init(macKey), and immediately returns hmac.doFinal(text). The one-argument byte-array finalization is the FinalWU alternative, which the specification permits directly after Init.

### `The key supplied to the resolved one-argument Mac.init call satisfies the rule's generatedKey[key,_] predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source constructs a SecretKeySpec from hmac_sha's keyBytes parameter and initializes the Mac with it. The supplied specification explicitly leaves the meaning and propagation of generatedKey undefined, and the supplied evidence does not establish rule-specific generated-key provenance for keyBytes.

### `The output of the resolved Mac.doFinal(text) call satisfies the rule's !encrypted[output2,_] predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source returns the result of doFinal(text), but the specification does not define the abstract encrypted predicate or establish how it is determined for this output.

### `The output of the resolved Mac.doFinal(text) call satisfies the rule's macced[output2,text] predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SPEC-001. The source passes text to doFinal and returns its result. Although the Java API describes doFinal(byte[]) as processing input and finishing a MAC operation, the supplied rule does not define the abstract macced predicate or its propagation semantics.

## Migration assessment

**Usage kind:** `unknown`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** After confirming the application’s TOTP provisioning and peer contract, remove the shaType == 0 path that supplies HmacSHA1 and select an allow-listed variant such as HmacSHA256 instead. Preserve the existing explicit SHA-256 and SHA-512 selection semantics, and coordinate any algorithm transition with authenticators or provisioning metadata that currently select SHA-1.

- The only algorithm literals selected by TOTP.gen for its call to hmac_sha are HmacSHA1, HmacSHA256, and HmacSHA512.
- A source path with shaType equal to zero supplies HmacSHA1 to Mac.getInstance through the crypto parameter.
- At least one observed execution supplied HmacSHA1 to the governed call at TOTP.java:47.
- MacSpec's explicit algorithm constraint permits HmacSHA256 and HmacSHA512 but does not permit HmacSHA1.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-002, CLM-003, CLM-004, CLM-005

**Strategy:** After confirming the application’s TOTP provisioning and peer contract, remove the shaType == 0 path that supplies HmacSHA1 and select an allow-listed variant such as HmacSHA256 instead. Preserve the existing explicit SHA-256 and SHA-512 selection semantics, and coordinate any algorithm transition with authenticators or provisioning metadata that currently select SHA-1.

## External sources

- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Mac.crysl) — The file declares `SPEC javax.crypto.Mac`; defines `g1: getInstance(algorithm);`, `g2: getInstance(algorithm, _);`, and `Get := g1 | g2;`; and evaluates `algorithm` against a nine-string allow-list.
- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Mac.html) — `Mac` computes MACs; is created with `getInstance`; is initialized with a key; can process data through update/finalization methods; and, in the current Java SE documentation, requires support for HmacSHA1 and HmacSHA256.
- [official](https://docs.oracle.com/en/java/javase/25/security/java-cryptography-architecture-jca-reference-guide.html) — A MAC is initialized with a secret key; documented possible key sources include KeyGenerator, key agreement, and SecretKeySpec; and MACs may be calculated in one step or through update followed by finalization.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — Java SE 25 requires HmacSHA1 and HmacSHA256 for `Mac`; HmacSHA384 and HmacSHA512 are documented standard names but are not thereby universal Java SE requirements.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Oracle's JDK 25 SunJCE provider documentation lists HmacSHA384 and HmacSHA512 among supported MAC algorithms.
- [official](https://docs.oracle.com/javase/specs/jls/se26/jls26.pdf) — `crypto` is not declared by any supplied explicit import; its local declaration must be resolved from source scope.
- [primary](https://datatracker.ietf.org/doc/html/rfc6238#appendix-A) — RFC 6238 Appendix A declares `hmac_sha(String crypto, ...)` and demonstrates `HmacSHA1`, `HmacSHA256`, and `HmacSHA512` values on its provided paths.
- [official](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/javax/crypto/Mac.html) — `Mac.getInstance(String)` takes the standard name of the requested MAC algorithm.
- [official](https://docs.oracle.com/en/java/javase/21/docs/specs/security/standard-names.html) — `HmacSHA1`, `HmacSHA256`, `HmacSHA384`, and `HmacSHA512` are standard Java `Mac` algorithm names; standard names are case-insensitive.
- [primary](https://datatracker.ietf.org/doc/html/rfc6238#section-3) — TOTP uses HOTP and implementations MAY use HMAC-SHA-256 or HMAC-SHA-512 instead of HOTP’s HMAC-SHA-1 function.
- [primary](https://datatracker.ietf.org/doc/html/rfc4226#section-5.2) — HOTP is defined as `Truncate(HMAC-SHA-1(K,C))`.
