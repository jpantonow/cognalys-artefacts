<!-- LOCAL LLM ANALYSIS PREVIEW: not intended for publication. -->

# LLM analysis: `SHA1`

**Project:** `de.stephanlindauer.criticalmaps_104.apk`  
**Class:** `de.stephanlindauer.criticalmaps.utils.AeSimpleSHA1`  
**Specification:** `MessageDigestSpec`  
**Decision:** `NO_SAFE_FIX`  
**Review status:** `CONFIRMED_FINDING_NO_SAFE_FIX`

## Interpretation

The finding was confirmed, but the available evidence does not support a safe automatic code change. This is not classified as a false positive.

## Reported finding

expecting one of {SHA-256, SHA-384, SHA-512} but found SHA-1.

## Confirmed cause

AeSimpleSHA1.SHA1(String) requests literal algorithm "SHA-1" at app/src/main/java/de/stephanlindauer/criticalmaps/utils/AeSimpleSHA1.java:14. That exact value violates the supplied MessageDigest CrySL predicate permitting only SHA-256, SHA-384, and SHA-512.

## Confirmed facts

- AeSimpleSHA1.SHA1(String) explicitly requests the literal algorithm "SHA-1" at app/src/main/java/de/stephanlindauer/criticalmaps/utils/AeSimpleSHA1.java:14, violating the supplied CrySL algorithm allowlist.
- The observed local sequence is MessageDigest.getInstance("SHA-1") followed by update(byte[], 0, text.length()) and digest() on local variable md.
- AeSimpleSHA1.SHA1(String) returns lowercase hexadecimal text produced by convertToHex(byte[]).
- AeSimpleSHA1Test.testThatSHA1IsCalculatedCorrectly fixes the legacy output for input "probe" as `a949c530710f9fca76b45776267c68967fa891e7`.
- Semantic resolution reports three unique direct callers of AeSimpleSHA1#SHA1(String), zero ambiguous calls, and zero parse-error files: ChatModel.createNewOutgoingMessage at ChatModel.java:65, UserModel.UserModel at UserModel.java:33, and AeSimpleSHA1Test at AeSimpleSHA1Test.java:10.
- ChatModel.createNewOutgoingMessage places SHA1(message + Math.random()) into JSON field `identifier`.
- UserModel derives changingDeviceToken using SHA1(androidId + dateString), and PutLocationHandler places that value into JSON field `device` before an HTTP PUT to Endpoints.LOCATION_PUT.
- OtherUsersLocationModel compares a server-returned `device` JSON field against userModel.getChangingDeviceToken().
- The Android build configuration declares minSdk = 26.
- The existing one-argument MessageDigest.getInstance("SHA-1") call delegates provider selection; the official Java API states that getInstance(String) traverses registered providers and returns the first supporting implementation.

## Unsupported hypotheses

- The supplied evidence does not establish that this digest supplies authentication, adversarial integrity, signature, credential, password, or another concrete security property.
- The detected finding does not establish an invalid key, IV, null input, provider failure, unsupported charset, or runtime state.
- The supplied evidence does not establish that the backend requires SHA-1 specifically, requires a 40-character hexadecimal value, treats identifier or device as opaque, or accepts a stronger/versioned representation.
- The supplied evidence does not establish that replacing locally generated SHA-1 output with a SHA-256 output preserves backend validation, deduplication, identity, storage, server echo, or deployed-client behavior.
- The supplied corpus does not prove that ChatModel's identifier reaches the network because PostChatmessagesHandler, which receives the JSONObject from ChatFragment, is not present in exact_repository_sources.
- The supplied evidence does not establish that either digest-derived value is a disposable regenerable cache entry.

## Missing evidence

- The source for PostChatmessagesHandler, including its serialization and transport behavior for the ChatModel JSONObject and `identifier` field.
- Backend API documentation, backend source, or integration tests defining accepted formats and semantics for `identifier` and `device`.
- Evidence of backend validation, historical records, deduplication, server echo behavior, or deployed-client compatibility for existing SHA-1-derived values.
- A maintainer-authorized protocol migration policy defining whether identifier and device are opaque, versioned, dual-accepted, or required to remain compatible with SHA-1-derived values.
- Runtime evidence that `text` is non-empty whenever AeSimpleSHA1.SHA1 reaches update(byte[], int, int).

## Predicate assessment

### `Get` — violated

Exact supplied source at app/src/main/java/de/stephanlindauer/criticalmaps/utils/AeSimpleSHA1.java:14 is `final MessageDigest md = MessageDigest.getInstance("SHA-1");`. The CrySL rule at https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl constrains the algorithm to {"SHA-256", "SHA-384", "SHA-512"}; literal "SHA-1" is outside that set.

### `UpdateByteArrayRange` — unknown

Exact supplied source at AeSimpleSHA1.java:16 is `md.update(text.getBytes("iso-8859-1"), 0, text.length());`. The declared receiver is MessageDigest and the three-argument call matches the byte-array/range form, with literal offset 0. However, the required positive length predicate cannot be established because public parameter `text` is unresolved and may be empty; no runtime input evidence is supplied.

### `DigestNoInput` — unknown

Exact supplied source at AeSimpleSHA1.java:17 is `final byte[] sha1hash = md.digest();`, textually following line 16 on the same local `md`. The CrySL rule requires one or more predicate-satisfying update events before digest(), but the update's required positive length is not established.

## Migration assessment

**Usage kind:** `protocol`  
**Legacy compatibility required:** `True`  
**Policy authorized:** `False`

**Safe strategy:** An authorized protocol migration must define backend acceptance, server echo/comparison behavior, existing-record and deployed-client handling, and regression or integration tests for both identifier and device. The source does not support cache invalidation or an unversioned client-only digest substitution.

- ChatModel.java:65 assigns `AeSimpleSHA1.SHA1(message + Math.random())` to outgoing JSON field `identifier`.
- UserModel.java:33 assigns `AeSimpleSHA1.SHA1(androidId + dateString)` to changingDeviceToken.
- PutLocationHandler.java places `userModel.getChangingDeviceToken()` in JSON field `device` and sends the JSON in an HTTP PUT request.
- OtherUsersLocationModel.java compares a server-returned `device` value to `userModel.getChangingDeviceToken()`.
- AeSimpleSHA1.java exposes the affected operation as public static, and AeSimpleSHA1Test.java asserts an exact legacy SHA-1 output.

## Forward compatibility

**Status:** `regression_risk`

The current `MessageDigest.getInstance("SHA-1")` call delegates provider selection; Oracle documents that getInstance(String) traverses registered providers. Continuing to use the one-argument API would preserve that delegation, and app/build.gradle.kts declares minSdk = 26. However, ChatModel and UserModel place changed digest outputs in externally exchanged JSON fields, OtherUsersLocationModel compares a remotely supplied device value, and AeSimpleSHA1Test fixes a legacy SHA-1 output. No backend or deployed-client compatibility contract is supplied.

**Strategy:** Do not pin a provider or concrete implementation. Obtain protocol-owner documentation for accepted identifier and device formats and an authorized rollout policy before selecting an allowed digest algorithm. Preserve provider selection through the generic one-argument API, use only a backend-supported compatibility/version mechanism, and validate legacy and migrated client behavior. This strategy remains conditional because the required contract evidence is absent.

## External sources

- [MessageDigest.crysl — CROSSINGTUD/Crypto-API-Rules](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl) — The CrySL rule defines Get followed by either digest(input) or one-or-more update events followed by digest, and constrains the algorithm argument to SHA-256, SHA-384, or SHA-512.
- [MessageDigest (Java SE 11 & JDK 11)](https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/security/MessageDigest.html) — The official Java API documents that getInstance(String) traverses registered security providers and returns an implementation from the first provider supporting the requested algorithm; it also documents update(byte[], int, int) and digest().
- [MessageDigest — Android API reference](https://developer.android.com/reference/java/security/MessageDigest) — The official Android API reference documents java.security.MessageDigest and its getInstance, update, and digest operations as Android platform APIs.
