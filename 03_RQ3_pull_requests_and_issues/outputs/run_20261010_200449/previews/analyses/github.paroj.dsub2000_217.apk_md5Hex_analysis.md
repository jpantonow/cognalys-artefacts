<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `md5Hex`

**Project:** `github.paroj.dsub2000_217.apk`  
**Class:** `github.paroj.dsub2000.util.Util`  
**Specification:** `MessageDigestSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_FINDING_NO_SAFE_FIX`

## Interpretation

The detector violation was confirmed, but the available evidence does not support a safe automatic code change. This is not classified as a false positive.

## Evidence status

- **Cause:** `confirmed`
- **Detector violation:** `confirmed`
- **Runtime security impact:** `not_established`
- **Scope:** `incomplete`
- **Generation:** `blocked`
- **Publication:** `blocked`
- **Diagnostic evidence:** `DET-001`
- **Diagnostic authority:** `informational_only`

## Reported finding

expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

## Confirmed cause

The resolved `java.security.MessageDigest.getInstance(String)` call in `Util.md5Hex` supplies the literal `"MD5"`, which violates the MessageDigestSpec algorithm constraint allowing only SHA-256, SHA-384, or SHA-512.

## Confirmed facts

- Util.md5Hex returns null for a null input; otherwise it obtains a java.security.MessageDigest using the literal "MD5" and returns hexEncode of digest(s encoded as UTF-8).
- The verified MessageDigestSpec governs java.security.MessageDigest and permits only SHA-256, SHA-384, and SHA-512 for its algorithm predicate.
- The MD5 literal in Util.md5Hex does not satisfy the verified MessageDigestSpec algorithm predicate.
- The md5Hex output is used to construct persisted JPEG file names for artwork, avatars, and miscellaneous files.
- The md5Hex output is also used to construct a token parameter in a REST URL.

## Unsupported hypotheses

None reported.

## Missing evidence

- Whether the external REST server accepts or requires the MD5-derived token currently placed in parameter t.
- Whether persisted file names based on md5Hex must remain readable across application releases, or whether their contents can be safely regenerated or migrated.
- Which Android runtime versions and security providers are deployed, and whether they provide the intended governed digest algorithm.
- Whether additional consumers exist outside the bounded static consumer analysis, including reflective, packaged, or external consumers.
- Whether the token use is authentication- or integrity-related; source naming and a URL placement alone do not establish its security semantics.

## Predicate assessment

### `The MessageDigest factory call in Util.md5Hex resolves to java.security.MessageDigest.getInstance(String).` — confirmed (the requirement holds)

Evidence IDs: SRC-001. Util imports java.security.MessageDigest and invokes MessageDigest.getInstance with one String argument in md5Hex.

### `The algorithm argument supplied by Util.md5Hex is a member of the MessageDigestSpec allow-list {"SHA-256", "SHA-384", "SHA-512"}.` — violated (the requirement does not hold)

Evidence IDs: SRC-001, SPEC-001. The source supplies the literal "MD5", while the verified specification admits only the three listed SHA-2 literals.

### `A Get event occurs before the digest(byte[]) computation in Util.md5Hex.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SEQ-001. The method obtains a MessageDigest instance before calling md5.digest with the UTF-8 bytes of s.

### `The digest computation in Util.md5Hex follows the DigestWithInput branch permitted by MessageDigestSpec.` — confirmed (the requirement holds)

Evidence IDs: SRC-001, SPEC-001. The call has one byte-array argument, s.getBytes(Constants.UTF_8). The specification permits digest(byte[]) after Get without a separate update call.

### `The digest-derived value has no persisted consumer.` — violated (the requirement does not hold)

Evidence IDs: FLOW-001, SUP-001. Multiple resolved callers incorporate the md5Hex result into .jpeg file names, including artwork, avatar, and miscellaneous-file paths.

### `The digest-derived value has no network consumer.` — violated (the requirement does not hold)

Evidence IDs: FLOW-001, SRC-002. The consumer analysis identifies a flow from a digest-derived album-art file path to a WebImage URL provided to a Chromecast consumer.

### `An external system accepts the existing MD5-derived token representation placed in the REST URL parameter t.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001. The source constructs a token from password + salt and places it in t, but no supplied external server or protocol contract specifies which algorithm or representation is accepted.

### `A governed replacement algorithm is available from the deployed Android runtime and configured security provider.` — unknown (the evidence does not decide)

Evidence IDs: SPEC-001, WEB-001. The supplied source and specifications do not identify the deployed Android runtime, provider configuration, or runtime algorithm availability.

### `The digest use implements a security-sensitive function.` — unknown (the evidence does not decide)

Evidence IDs: SRC-001, FLOW-001, SPEC-001. The supplied evidence shows persisted file-name consumers and a token-like URL parameter, but does not establish the server-side meaning of that parameter or another security purpose.

## Other requirements this source appears to break

These are requirements of the same specification that the reported finding is not about. The decision above answers for the reported condition only.

- **The digest-derived value has no persisted consumer.**
  Multiple resolved callers incorporate the md5Hex result into .jpeg file names, including artwork, avatar, and miscellaneous-file paths.

- **The digest-derived value has no network consumer.**
  The consumer analysis identifies a flow from a digest-derived album-art file path to a WebImage URL provided to a Chromecast consumer.

## Migration assessment

**Usage kind:** `persistence`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** No client-only digest substitution is safe. Obtain and apply a coordinated compatibility decision for both legacy JPEG file identities and the REST parameter `t`; any future migration must preserve or deliberately version/migrate those representations before replacing the MD5-producing method.

- The MD5 literal in Util.md5Hex does not satisfy the verified MessageDigestSpec algorithm predicate.
- The md5Hex output is used to construct persisted JPEG file names for artwork, avatars, and miscellaneous files.
- The md5Hex output is also used to construct a token parameter in a REST URL.
- The supplied evidence does not establish the external server contract for the REST URL token parameter, including whether it requires the current MD5-derived representation.
- The supplied evidence does not establish runtime support for a candidate governed algorithm on the deployed Android runtime and provider configuration.

## Forward compatibility

**Status:** `regression_risk`

Claim IDs: CLM-003, CLM-004, CLM-005, CLM-006, CLM-008

**Strategy:** No client-only digest substitution is safe. Obtain and apply a coordinated compatibility decision for both legacy JPEG file identities and the REST parameter `t`; any future migration must preserve or deliberately version/migrate those representations before replacing the MD5-producing method.

## External sources

- [official](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/security/MessageDigest.html) — `MessageDigest` governs message-digest computation; `getInstance` obtains an implementation; `update` and `digest` provide the documented computation lifecycle.
- [official](https://docs.oracle.com/en/java/javase/25/docs/specs/security/standard-names.html#messagedigest-algorithms) — MD5 and SHA-family digest names and their documented output sizes are standard names; required implementation support is not a security-strength assessment.
- [primary](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The rule is scoped as `SPEC java.security.MessageDigest`; it declares `getInstance`, `update`, and `digest` events and constrains `algorithm` to `{"SHA-256", "SHA-384", "SHA-512"}`.
