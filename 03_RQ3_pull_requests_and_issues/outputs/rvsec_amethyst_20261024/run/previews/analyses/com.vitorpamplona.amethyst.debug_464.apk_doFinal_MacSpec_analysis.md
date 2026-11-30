<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `doFinal`

**Project:** `com.vitorpamplona.amethyst.debug_464.apk`  
**Class:** `com.vitorpamplona.quartz.utils.mac.MacInstance`  
**Specification:** `MacSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `UNCONFIRMED_FINDING`

## Interpretation

No root cause was confirmed. This may be a false positive, but it can also mean that required runtime or source evidence is missing.

## Evidence status

- **Cause:** `unknown`
- **Detector violation:** `not_confirmed`
- **Runtime security impact:** `unknown`
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the Mac was initialised again after it completed an operation, which the rule does not accept

## Confirmed cause

No source-level MacSpec order cause is established in the reviewed target: its doFinal, update, and init methods belong to the native MacInstance wrapper and delegate to HMac, while MacSpec governs javax.crypto.Mac. The reported JVM/Android observation cannot be attributed to this target from the supplied evidence. Consequently, the same receiver mismatch also prevents confirmation of the co-reported order and key-provenance findings.

## Confirmed facts

- MacSpec is scoped to javax.crypto.Mac and declares the lifecycle order Get, Init, (FinalWU | (Update+, Final))+.
- The supplied native MacInstance implementation constructs and replaces an HMac instance, supports only HmacSHA256 and HmacSHA512 strings, delegates updates to HMac.update, and delegates finalization to HMac.digest.
- Hkdf.expand performs a MacInstance doFinal followed by MacInstance.init on the same local variable during each loop iteration.
- A runtime measurement recorded MAC-ORDER-02 at MacInstance.jvmAndroid.kt:45 in two runs, but the measurement does not provide the complete ordered call trace or source-expression provenance.
- Java's documented Mac API resets to its previously initialized state after doFinal; continued operation with the same initialization can use a new update/doFinal cycle, while use of a different key requires reinitialization.

## Unsupported hypotheses

None reported.

## Missing evidence

- Does quartz/src/jvmAndroid/kotlin/com/vitorpamplona/quartz/utils/mac/MacInstance.jvmAndroid.kt construct and operate on javax.crypto.Mac, and what receiver does its init method invoke?
- Does the Hkdf.expand post-finalization init path execute in the platform and runtime flow associated with MAC-ORDER-02?
- What ordered lifecycle events and receiver aliases were observed in the two runtime reports?
- Did the reported reinitialization use a different key or initialization parameters from the preceding completed operation?
- What concrete provenance, if any, establishes the generatedKey and preparedHMAC abstract predicates?
- What output-buffer lengths and offsets reach native HMac.digest(output, offset), and what capacity behavior does that callee enforce?

## Predicate assessment

### `The lifecycle assessed under MacSpec is performed on a resolved javax.crypto.Mac receiver.` — unknown (the evidence does not decide)

Evidence IDs: WEB-003, SRC-001, RUN-001. MacSpec governs javax.crypto.Mac, but the supplied native MacInstance implementation delegates to io.github.andreypfau.kotlinx.crypto.HMac. The supplied materials do not include the complete jvmAndroid MacInstance implementation needed to establish the receiver and lifecycle at the runtime-reported JVM location.

### `A MacSpec-governed lifecycle follows Get, Init, and then one or more permitted finalization sequences without a later Init event.` — unknown (the evidence does not decide)

Evidence IDs: WEB-003, SUP-002, SRC-001. The rule requires `Get, Init, (FinalWU | (Update+, Final))+`. Hkdf.expand contains a MacInstance doFinal followed by MacInstance.init on the same local variable, but the supplied evidence does not establish that this abstraction resolves to javax.crypto.Mac in the affected platform implementation. Therefore the strict MacSpec order cannot be evaluated for the governed receiver.

### `A successful native MacInstance construction or initialization uses an algorithm string in the MacSpec algorithm allow-list.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, WEB-003. The native implementation accepts only `HmacSHA256` and `HmacSHA512` in digestForAlgorithm and rejects all other strings. Both strings occur in the MacSpec allow-list. This establishes the source-level restriction for the supplied native implementation, not the algorithm passed to an unavailable JVM implementation.

### `Each key used by a MacSpec-governed init operation satisfies the rule's generatedKey abstract predicate.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, SUP-001, WEB-003. The supplied native implementation and common declaration accept ByteArray keys, but they do not establish key provenance under the rule-defined generatedKey predicate. The rule source does not define the concrete meaning or propagation semantics of that predicate.

### `Each parameter object used by a two-argument MacSpec-governed init operation satisfies the rule's preparedHMAC abstract predicate.` — unknown (the evidence does not decide)

Evidence IDs: SUP-001, WEB-003. No supplied evidence establishes a governed javax.crypto.Mac two-argument init call or the rule-defined provenance of an associated parameter object. The MacInstance API's second argument is an algorithm String rather than evidence of a javax.crypto.Mac AlgorithmParameterSpec.

### `Each output-buffer finalization assessed under MacSpec satisfies length[output1] > outOffset.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, WEB-003. The native implementation forwards output and offset to HMac.digest(output, offset), but the supplied source does not establish concrete buffer lengths or offsets, nor does it supply the HMac.digest contract. The condition depends on runtime argument values.

### `Each MacSpec finalization output satisfies the rule's required non-encrypted abstract predicate.` — unknown (the evidence does not decide)

Evidence IDs: WEB-003. The supplied evidence does not define or establish the CrySL encrypted predicate for any output. The rule source itself leaves its operational meaning unspecified.

## Migration assessment

**Usage kind:** `ephemeral_sensitive`  
**Legacy compatibility required:** `False`  
**Policy authorized:** `False`

**Safe strategy:** Do not alter the reviewed native MacInstance/HMac wrapper for this MacSpec report. Reconsider only if the JVM/Android MacInstance implementation at the runtime-reported location is supplied and establishes calls on a resolved javax.crypto.Mac receiver; any lifecycle assessment must then distinguish reinitialization using the same initialization from reinitialization required for different key material, consistent with the documented Java Mac semantics.

- MacSpec is scoped to javax.crypto.Mac and declares the lifecycle order Get, Init, (FinalWU | (Update+, Final))+.
- The supplied native MacInstance implementation constructs and replaces an HMac instance, supports only HmacSHA256 and HmacSHA512 strings, delegates updates to HMac.update, and delegates finalization to HMac.digest.
- Hkdf.expand performs a MacInstance doFinal followed by MacInstance.init on the same local variable during each loop iteration.
- The supplied evidence does not establish that the post-finalization MacInstance.init in Hkdf.expand is an init on a javax.crypto.Mac receiver governed by MacSpec.
- A runtime measurement recorded MAC-ORDER-02 at MacInstance.jvmAndroid.kt:45 in two runs, but the measurement does not provide the complete ordered call trace or source-expression provenance.

## Forward compatibility

**Status:** `preserved`

Claim IDs: CLM-001, CLM-002, CLM-003, CLM-004, CLM-005

**Strategy:** Do not alter the reviewed native MacInstance/HMac wrapper for this MacSpec report. Reconsider only if the JVM/Android MacInstance implementation at the runtime-reported location is supplied and establishes calls on a resolved javax.crypto.Mac receiver; any lifecycle assessment must then distinguish reinitialization using the same initialization from reinitialization required for different key material, consistent with the documented Java Mac semantics.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/javax/crypto/Mac.html) — `doFinal` resets to the previous initialized state; reuse with the same initialization can continue with a new MAC operation, while a different key requires reinitialization. The API also documents initialization requirements and buffer behavior.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html#mac-algorithms) — Provides Java standard MAC algorithm naming and required-support context.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/Mac.crysl) — The source declares `SPEC javax.crypto.Mac`, the event names and parameter forms, and `ORDER Get, Init, (FinalWU | (Update+, Final))+`.
