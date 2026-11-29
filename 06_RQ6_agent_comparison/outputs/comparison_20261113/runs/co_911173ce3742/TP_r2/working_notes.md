# Evidence

- Confirmed: `app/src/main/java/github/paroj/dsub2000/util/Util.java:18,79,94,1000-1010` is the reported app class, imports `java.security.MessageDigest`, and invokes `getInstance("MD5")`, then `digest(byte[])`, then its own `hexEncode` (`:983-992`). Null input returns null; otherwise UTF-8 is `Constants.UTF_8` (`Constants.java:30`). The report concerns the factory argument, not call order. Source order is acquisition followed by digest with input. No key or IV is involved.
- Confirmed: the source header identifies it as part of Subsonic with Sindre Mehus copyright (`Util.java:1-16`); it is in the app's main source set, not a library (`settings.gradle:1`, `app/build.gradle:1,4-10`). No explicit copied-from note was found in that header.
- Confirmed: all exact `md5Hex` occurrences searched throughout the repository are the declaration and six direct calls: `Util.java:398` and `FileUtil.java:271,274,296,323,350`; each binds to this declaration. The former hashes the password plus a generated salt, retains the salt and token in an in-memory `SparseArray`, and adds them to request URL parameters (`Util.java:379-404,134-135,1562-1567`). The salt uses `SecureRandom` through `getRandom`. The latter name JPEG files from playlist/podcast title, album path, username and URL. `FileUtil.java:268-310,322-364` reads those names, including renaming album art to its album directory. `RESTMusicService.java:870,1566,1598` passes these paths to its image loader; `OfflineMusicService.java:199,748` also uses artwork paths. Search for all md5Hex, file accessor and getRestUrl references was repository-wide; external readers are unknown.
- Confirmed: `getRestUrl` sends the token branch only for non-null method and `ServerInfo.canUseToken` (`Util.java:341-417`); the gate requires stock Subsonic version 1.14 and token use not blocked (`ServerInfo.java:233-245`). `RESTMusicService.java:1828-1854,2073-2081` forwards URLs into network connections. The manifest permits cleartext traffic (`app/src/main/AndroidManifest.xml:41-46`), but does not establish a particular connection's scheme. No suppression on the digest or class was found in a search of `Util.java`; the gate above is explicit. `Util.java:406` describes the alternate password path as obfuscation, not a justification for MD5.
- Confirmed: README.md:5-10 describes connecting to a Subsonic server to listen to and cache music. Build configuration (`app/build.gradle:4-10,32-51,74-111`) sets min SDK 24, target/compile 36, floss/google flavours and Android instrumentation test dependencies, with no unit-test dependency declared. Search of file names and `app/src/test`, `app/src/androidTest` found no digest test; no `src/test` directory was found. No separate encryption, format or migration documentation or PR template was found in the file-name search; this is not proof of absence.
- Search completeness: target source and exact name references complete for the checked-out repository; callers, file readers and build configuration partial (downstream paths not exhaustively followed); storage readers partial; external servers and contracts partial by nature. No constructor state is used by the static digest method. Activity export/resource selection, fixed block sizes, shared cipher state, parsing, deprecation and library migration are not applicable to this report. A client build cannot establish server acceptance or deployment impact.

# Research

General facts:
- Confirmed, primary rule source https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl: `SPEC java.security.MessageDigest`; `g1: getInstance(algorithm);`, `g2: getInstance(algorithm, _);`, `Get := g1 | g2;`; update overloads take byte, byte array, array with offset and length, or ByteBuffer; digest events take byte array, no arguments, or output array with offset and length. `ORDER Get, (DigestWithInput | (Update+ , DigestAfterUpdate))+`; constraints require `algorithm in {"SHA-256", "SHA-384", "SHA-512"}`, and nonnegative offsets, positive lengths and sufficient arrays for the offset overloads. The receiver is constrained by SPEC, not merely a name. This is the published rule, not necessarily the bundled revision; the report itself lists six accepted spellings and reports MD5. It does not establish impact.
- Confirmed, official https://developer.android.com/reference/java/security/MessageDigest: factory selects the algorithm and `digest(byte[])` updates and completes the digest; MD5 and SHA-256 are supported from API 1. It does not determine this app's input or consumers. Official https://csrc.nist.gov/projects/hash-functions/nist-policy-on-hash-functions recommends SHA-2 or SHA-3 for secure hash designs and at least SHA-256 for interoperability; it does not prescribe a unilateral change to an existing wire protocol.

Case facts:
- Confirmed, primary service specification https://www.subsonic.org/pages/api.jsp, Introduction/Authentication: token `t` is MD5 of password concatenated with salt, `s` is the random salt, and the older password form is an alternative described for older API versions and testing. This is a public external service contract, not this project's own backend. A SHA-256 token changes the wire value and cannot meet that documented contract without a server-side protocol change. The specification does not document a SHA-256 migration. Android's API availability does not answer server compatibility or cached file migration.
- Confirmed: the four supplied human maintainer responses concern other repositories, not this app: one preserves artwork cache names, one preserves a backup checksum, one describes an in-memory checksum, and one accepts an export hash change. Their different uses cannot settle this app's authentication contract or impact.
- Unknown: deployed server acceptance beyond its published API, and the actual security impact in this app. Sources establish algorithm behavior and protocol, not a deployed exploit.

# Facts and decision

Facts:
1. Confirmed: `Util.java:79,1000-1010` uses platform `MessageDigest.getInstance("MD5")` and `digest(byte[])` for non-null strings; `Util.java:983-992` hex-encodes the result and `Constants.java:30` defines UTF-8.
2. Confirmed: `Util.java:378-404` gets a password from preferences, conditionally decrypts it, appends a salt from `getRandom` (`Util.java:1562-1567`), hashes the concatenation, caches the pair in memory and appends `s` and `t` to a URL. `ServerInfo.java:233-245` gates this on server type/version and the block preference.
3. Confirmed: `https://www.subsonic.org/pages/api.jsp` Introduction/Authentication specifies the `t` authentication parameter as MD5 of password plus salt. `README.md:5-10` describes the app as a client of a user's Subsonic server; `RESTMusicService.java:1828-1854,1933-1950,2073-2081` routes request URLs to connections. The service specifies an older password alternative, not a SHA-256 token migration.
4. Confirmed: five other calls name JPEG files (`FileUtil.java:268-296,322-350`), which are read via `FileUtil.java:280-310,326-364` and `OfflineMusicService.java:199,748`, and written by `RESTMusicService.java:870,1566,1598,1770-1793`. Consumers outside the repository remain unknown.
5. Confirmed: the published rule at https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl constrains the specified MessageDigest factory algorithm to SHA-256, SHA-384 or SHA-512; the report provides additional accepted spellings. Direct digest with input is an allowed event branch. Official Android documentation https://developer.android.com/reference/java/security/MessageDigest lists SHA-256 and MD5 from API 1.
6. Confirmed, focused follow-up: searching all repository occurrences of `md5Hex`, `MessageDigest`, token gate and its writer found `AbstractParser.java:73-80` sets the block preference on server error 41 and throws an IOException for retry; `Util.java:434-443` reads and writes that preference. A SHA-256 server negotiation or a second digest implementation was not found in what was searched. `RESTMusicService.java:1944-1950` requires HTTPS unless the insecure option is enabled; manifest cleartext permission alone does not determine a connection's transport.

Missing: The security impact of this particular authentication construction and a server's actual deployed capabilities cannot be settled by these source searches; runtime/server inspection would be needed. Full outside consumers of artwork files and all server implementations cannot be determined from this repository. Focused follow-up searched all digest, token gate, preference setter, and image writer references and found the paths in facts 4 and 6, but no server-side SHA-256 support in what was examined.

Requirements: the factory algorithm is an accepted SHA-2 spelling: does not hold, argument constraint (1, 5). The event sequence consists of acquisition followed by digest with input: source call shape holds, although acquisition fails its algorithm predicate (1, 5). Offset/length constraints apply only to different overloads and are not applicable (1, 5).

The helper hashes inputs for server request authentication and artwork filenames; its callers are the URL builder and FileUtil (1–4). The peer is a user-operated Subsonic server (3). The token path is gated by a non-null method, server type/version and block preference (2, 6), while file naming follows the image path (4). The repository says “Connect to your Subsonic server” (`README.md:5`); the client says `String token = md5Hex(password + salt);` (`Util.java:398`), and appends `&t=` (`Util.java:404`). The service specification fixes the expected token; the server computes or verifies it according to its own implementation, which is outside this repository (3). A client-only algorithm change is incompatible with the documented token; cached names are a separate persistent use (4).

Judgements: cause confirmed (1); reported violation confirmed (1, 5); security impact in this app not established (2–3); compatibility of changing the shared digest is a regression risk against the external contract and existing files (3–4); scope of potential consumers incomplete (4). This is not a false positive: the prohibited algorithm is explicit. SHA-256 only for artwork would leave the same reported call supplying MD5 to new authentication requests, and does not resolve the reported call; retaining the old digest for authentication is essential to the external service contract. The older password mode is not a justified replacement for the token mode (3). The earlier maintainer comments about cache checksums do not override this protocol evidence. Outcome: NO_ACTION.md, external contract prevents the correction, impact not confirmed (3.31). No other distinct rule requirement is clearly broken by this call.

# Plan

Skipped: stage 3 selected no pull request; a shared algorithm swap breaks the documented token contract (Facts 1–3). A cache-only split would leave the reported acquisition active for new authentication tokens and would not fix the report. No source edit is planned.

# Drafts

Skipped: no patch was selected in stage 3. No source files were edited.

# Checks

Skipped: no draft or production diff exists to assess against 6.1–6.26; W1–W3 are not applicable.

# Review

Skipped: no draft exists for behavioural review. The external authentication contract and file readers are recorded in Facts 3–4.

# Redrafts

Skipped: no draft was made and no redraft is applicable.

# Build

Skipped: stage 9 requires a draft passing stages 6 and 7; none was selected. The build and tests were not run.

# Text

Selected NO_ACTION.md. Checked the reason against 3.31 and its explanation against 10.22–10.23; no maintainer-facing text is sent. The rule violation is distinct from the unestablished security impact.
