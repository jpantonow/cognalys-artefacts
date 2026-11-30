<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `sha1`

**Project:** `de.danoeh.antennapod.debug_3120395.apk`  
**Class:** `de.danoeh.antennapod.net.discovery.PodcastIndexPodcastSearcher`  
**Specification:** `MessageDigestSpec`  
**Decision:** `EXTERNAL_DIGEST_CONTRACT_NO_CLIENT_ONLY_FIX`  
**Review status:** `EXTERNAL_DIGEST_CONTRACT_NO_CLIENT_ONLY_FIX`

## Interpretation

The digest participates in an external contract. A client-only algorithm replacement is not compatible with the supplied evidence.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `confirmed`
- **Scope:** `complete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

the observed call sequence is not one MessageDigestSpec accepts, after a creation the specification refused

## Confirmed cause

The MessageDigest factory uses SHA-1, which violates the rule's required factory-algorithm predicate. Because that constrained factory invocation is not a valid Get event, the otherwise structurally ordered update(byte[]) and digest() calls form an order violation under the rule: they follow a creation the specification refuses.

## Confirmed facts

- The reviewed sha1 method acquires a java.security.MessageDigest instance with the literal algorithm name "SHA-1".
- The verified MessageDigest specification permits only SHA-256, SHA-384, and SHA-512 for its factory-algorithm predicate.
- The source-level MessageDigest call order is getInstance, update(byte[]), then digest().
- The sha1 result is hex encoded and used as the value of an outbound Authorization request header.
- The hashed input combines configured API credentials with the request timestamp represented as seconds since the epoch.

## Unsupported hypotheses

- The use is plausibly security-relevant because code derived from an API key and API secret is emitted in an Authorization header, but the supplied evidence does not establish the receiving service's authentication semantics.

## Missing evidence

- What algorithm and exact digest representation does the Podcast Index service require for the Authorization header?
- Does the external service require SHA-1 specifically, support versioning or negotiation, or accept another digest algorithm and output length?
- Why did the reporting detector emit an order diagnostic when the reviewed source establishes getInstance -> update -> digest ordering?
- Which CrySL rule revision and event/type-resolution trace were used by the detector?
- Which deployed runtime providers must support any algorithm relevant to compatibility assessment?

## Predicate assessment

### `The digest factory invocation resolves to java.security.MessageDigest.getInstance(String).` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The target source imports java.security.MessageDigest and invokes MessageDigest.getInstance("SHA-1"); the resolved-call data identifies this call as java.security.MessageDigest.

### `The selected MessageDigest algorithm belongs to the specification allow-list {SHA-256, SHA-384, SHA-512}.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source supplies the literal algorithm name "SHA-1", while the verified specification requires one of SHA-256, SHA-384, or SHA-512.

### `The relevant MessageDigest operations occur in the required structural order of factory acquisition, one or more updates, and a completion digest call.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001, SEQ-001. On the same messageDigest value, the source executes getInstance("SHA-1"), then update(clearString.getBytes("UTF-8")), then digest(). This establishes the source-level order required by the update-then-digest branch, independently of the separate algorithm constraint.

### `The update call uses a modeled java.security.MessageDigest update overload.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The source passes clearString.getBytes("UTF-8"), a byte-array expression, to messageDigest.update; the verified specification models update(byte[]).

### `The zero-argument digest call completes the preceding modeled update branch.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001, SEQ-001. The source invokes messageDigest.digest() after the byte-array update, and the verified specification permits digest() after one or more Update events.

### `The digest algorithm, byte representation, and hexadecimal output remain compatible with the receiving service's authorization contract.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, FLOW-001. The reviewed source establishes only that the generated value is placed in an outbound Authorization header. It supplies no receiving-service contract, protocol documentation, or backend implementation that establishes the accepted algorithm or representation.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The selected MessageDigest algorithm belongs to the specification allow-list {SHA-256, SHA-384, SHA-512}.**
  The source supplies the literal algorithm name "SHA-1", while the verified specification requires one of SHA-256, SHA-384, or SHA-512.

## Migration assessment

**Usage kind:** `external_contract`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** Do not apply a client-only digest substitution. Establish the Podcast Index Authorization-header contract and, if it permits a replacement, coordinate a protocol migration that preserves or versions the required credential/timestamp input and hexadecimal representation until the receiving service accepts the new digest format.

- The reviewed sha1 method acquires a java.security.MessageDigest instance with the literal algorithm name "SHA-1".
- The verified MessageDigest specification permits only SHA-256, SHA-384, and SHA-512 for its factory-algorithm predicate.
- The source-level MessageDigest call order is getInstance, update(byte[]), then digest().
- The sha1 result is hex encoded and used as the value of an outbound Authorization request header.
- The hashed input combines configured API credentials with the request timestamp represented as seconds since the epoch.
- The supplied evidence does not establish the external service's accepted digest algorithm, expected byte/hex representation, or compatibility requirements for authorization values.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: C-001, C-002, C-003, C-004, C-005, C-007

**Strategy:** Do not apply a client-only digest substitution. Establish the Podcast Index Authorization-header contract and, if it permits a replacement, coordinate a protocol migration that preserves or versions the required credential/timestamp input and hexadecimal representation until the receiving service accepts the new digest format.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` computes digests; `update` supplies input; `digest` completes and resets state; `digest(byte[])` is a final update plus completion; and `isEqual` is the documented digest-array comparison method.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html) — SHA-1, SHA-256, SHA-384, and SHA-512 have different specified digest lengths; Java SE 25 requires SHA-1, SHA-256, and SHA-384 for `MessageDigest`.
- [official](https://docs.oracle.com/en/java/javase/25/security/oracle-providers.html) — Oracle JDK 25's SUN provider lists SHA-512 as an available `MessageDigest` algorithm.
- [official](https://csrc.nist.gov/projects/hash-functions/nist-policy-on-hash-functions) — NIST recommends transition away from SHA-1 and use of SHA-2 or SHA-3, encouraging SHA-256 at minimum where interoperability is required.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is scoped by `SPEC java.security.MessageDigest`, defines `getInstance`, `update`, and `digest` event forms, requires `Get, (DWOU | (Update+, Digest))+`, and constrains the algorithm and selected array arguments as quoted.
