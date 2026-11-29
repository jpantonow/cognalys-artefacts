# Evidence

- Confirmed: `app/src/main/java/github/paroj/dsub2000/util/Util.java:17,79,1000-1010` declares the reported package and class, imports `java.security.MessageDigest`, and calls its `getInstance("MD5")` followed by `digest(byte[])`; the report concerns the algorithm argument. The file header attributes it to Subsonic (`Util.java:1-16`); it is app source, not a dependency (`settings.gradle:1`, `app/build.gradle:1,68`). Source order is acquisition then digest, and no offset overload is used (`Util.java:1005-1007`).
- Confirmed: null returns null; otherwise the input becomes UTF-8 bytes (`Util.java:1000-1007`, `Constants.java:30`), and `hexEncode` converts every byte to lowercase hexadecimal (`Util.java:130,983-992`). Its only repository helper is `hexEncode`; platform methods make the digest (`Util.java:1005-1009`).
- Confirmed: all `md5Hex` matches searched with `rg -n md5Hex` are the declaration and six certain invocations: password plus salt in `Util.java:398`, and five image-name computations in `FileUtil.java:271,274,296,323,350`. The salt comes from `new BigInteger(130, getRandom())` (`Util.java:397`), whose initialized generator is `SecureRandom` (`Util.java:1562-1567`). Token use is gated by non-null method and `ServerInfo.canUseToken`, which checks stock Subsonic, server version 1.14 and a block preference (`Util.java:393-405`, `ServerInfo.java:236-245`); the result and salt are placed in URL parameters `t` and `s`. Password and server URL come from preferences (`Util.java:362,378-380`).
- Confirmed: the image inputs are playlist/podcast title with prefixes, album directory path, username and URL (`FileUtil.java:268-296,322-323,349-350`; `ImageLoader.java:62-63`). The names are used as JPEG paths; readers check and decode them (`FileUtil.java:299-310,326-337,353-364`), and the network service writes to the supplied file (`RESTMusicService.java:870,1566,1598,1770-1790`). Album art can be renamed to the album directory (`FileUtil.java:278-286`). A path is also given to broadcasts (`Util.java:1460,1529`). Complete external readers and all paths of persisted images remain unknown; searched references to these methods and file names, not every filesystem consumer. No digest is written to preferences in the direct callers examined.
- Confirmed: README describes connecting to a Subsonic server, caching music and offline playback (`README.md:3-11,26`). The app has minSdk 24, targetSdk 36, two flavors, and Android instrumentation libraries (`app/build.gradle:4-10,42-51,101-103`); main manifest permits cleartext traffic (`app/src/main/AndroidManifest.xml:43-50`). No suppression at the digest or class was found by searching `Suppress|noinspection` in `Util.java`; no digest-specific explanation was found there. File header indicates origin in Subsonic (`Util.java:1-16`).
- Confirmed: search of `src/test` and `src/androidTest` for `md5Hex|MessageDigest` found no relevant tests in what I examined; Android tests exist, no unit-test directory found by `rg --files`. No PR template, contribution file, version catalog or AGENTS.md was found by filename search. Source and direct callers search complete by name; downstream file consumers and external contracts partial, build configuration examined, tests searched by name; stored readers partial. Constructor state, component export, IV/key, fixed-block, parser and deprecated-library checks are not applicable to this static digest method. The target file was read with output truncation; the digest and caller portions were read separately, so full-file examination is partial.

# Research

## General
- Confirmed: The primary rule source https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl specifies `java.security.MessageDigest`, `getInstance(algorithm)` or `getInstance(algorithm, _)`, updates on byte, byte array, range or ByteBuffer, and digest on input, no arguments, or output range. It requires `Get, (DigestInput | (Update+, Digest))+`, algorithm in `{"SHA-256", "SHA-384", "SHA-512"}`, and bounds/nonzero lengths for the range forms. Receiver is constrained by the SPEC, not an arbitrary namesake. The supplied RVSec message additionally accepts SHA256/SHA384/SHA512 for this finding. This primary rule is a master revision, not necessarily the bundled revision; it does not describe the purpose of this app's digest.
- Confirmed: Android's official https://developer.android.com/reference/java/security/MessageDigest documents message digests, algorithm selection and `digest(byte[])` as the final update and completion; SHA-256 is a documented algorithm. Changing the algorithm changes the digest and therefore any dependent wire or disk value; Android documentation does not supply a migration for this app. Its supported devices include the application's minimum API level (`app/build.gradle:7`).

## Case
- Confirmed: The primary Subsonic API specification https://www.forum.subsonic.org/pages/api.jsp, Authentication section, specifies `t` as MD5 of UTF-8 password concatenated with salt, lowercase hexadecimal, and `s` as the salt. This is the published peer contract for the app's token path (`Util.java:393-404`). A client-only SHA-256 replacement changes the wire token and does not meet that contract. The specification does not establish the security impact of this particular deployment, server behavior beyond the documented contract, or an algorithm migration path. OpenSubsonic's primary https://opensubsonic.github.io/docs/api-reference/ describes an optional API key extension, not a universal replacement for the original protocol. No advisory or deprecated library is named in the report.
- Confirmed: The rule source explains what it tests, the Android reference explains API behavior, and the Subsonic specification answers the protocol question; none proves what this code executes. Those uses are established by source above. Impact in this app and non-repository consumers remain open. The maintainer responses supplied with the task concern other projects, not this protocol; their checksum/cache observations do not change the peer contract here.

# Facts and decision

## Facts
1. Confirmed: `Util.java:79,1000-1009` calls `java.security.MessageDigest.getInstance("MD5")` and then `digest(byte[])`, encoding its input as UTF-8 and output as hex (`Constants.java:30`, `Util.java:983-991`).
2. Confirmed: `Util.java:393-405` computes a token from password plus generated salt and appends the salt and token to the request URL, when a non-null method and `ServerInfo.canUseToken` hold; `ServerInfo.java:236-245` gates that path on server type, version and a stored block flag.
3. Confirmed: `FileUtil.java:268-296,322-323,349-350` also uses this method to name image files; those names are read in `FileUtil.java:299-310,326-337,353-364`, written in `RESTMusicService.java:870,1566,1598,1770-1791`, and may be renamed (`FileUtil.java:278-286`).
4. Confirmed: the public Subsonic API Authentication section requires MD5 of the UTF-8 password and salt for its token: https://www.forum.subsonic.org/pages/api.jsp. README.md:3-11 describes this app as a Subsonic client.
5. Confirmed: the rule source https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl governs the platform MessageDigest and accepts SHA-256, SHA-384 and SHA-512 in its factory predicate. The supplied report also lists unhyphenated aliases as accepted.
6. Confirmed: `RESTMusicService.java:1833-1845` passes the URL into its request reader; `Util.java:1562-1567` creates a SecureRandom for salt generation. `AbstractParser.java:77` can set the token-blocking flag; its reader is `Util.java:435-441`.
7. Confirmed: a focused search for `apiKeyAuthentication`, API key spellings, `&t=`, `md5Hex`, `setBlockTokenUse`, and `CACHE_BLOCK_TOKEN_USE` in app main, ServerProxy and README found the token path and no API-key authentication implementation in what was examined. This does not establish what servers support.

## Missing evidence and follow-up
- Unknown: the precise invocation RVSec exercised: the runtime report provides no input or caller; only a run with tracing could distinguish the paths (facts 1–3). The literal argument is settled regardless.
- Unknown: all external image-file readers and deployed server capabilities; repository search cannot settle external consumers. Focused search above found no in-repository API-key path; the optional extension's availability depends on each server (https://opensubsonic.github.io/docs/api-reference/).
- Unknown: specific security impact of this use; repository code and protocol do not establish exploitation. A device run alone cannot establish general deployment impact.

## Decision
- Positive requirement, algorithm argument: a supported SHA-2 name reaches `getInstance`; does not hold (facts 1, 5). Call order: acquisition precedes `digest(byte[])`; holds on successful non-null path (fact 1; rule source in fact 5). Range bounds apply only to other overloads; not applicable (fact 1).
- Confirmed: the method hashes password plus salt for requests when token use is enabled, and hashes image naming inputs for file paths (facts 2–3). The other side is a user-configured Subsonic server for requests and the same device for image files (facts 2–4). It does not always run on the token path (fact 2). The server calculates or verifies the protocol token according to its specification (fact 4); a client-only replacement cannot preserve this contract. The exact runtime branch is unknown (missing evidence above).
- Confirmed cause: literal MD5. Confirmed rule violation: MD5 is outside the accepted list. Security impact: not established; the token is for authentication but no specific impact follows from that fact alone. Compatibility: regression risk confirmed for the specified server protocol, and existing image names would change (facts 2–4). Scope: complete for direct method invocations, incomplete for external consumers.
- Decision: NO_ACTION.md, external contract prevents the correction: impact not confirmed. The one reported acquisition serves both uses (facts 1–4), and changing that call breaks the prescribed token. A second algorithm for image names would leave the reported MD5 acquisition active for authentication and would not resolve this report; it would also change image names. The explicit alternative password path exists (`Util.java:405-409`) but forcing it changes the authentication scheme and is not a safe replacement of the specified token. The report is real, not a false positive. The external specification is not proof of any specific app security impact. This decision meets 3.17 and 3.31; the case is not the no-security-impact standard exception because this digest is used in authentication and impact has not been established.

# Plan

Skipped: stage 3 selected NO_ACTION.md because the external token contract prevents changing the reported acquisition without changing the protocol.

# Drafts

Skipped: no production patch was selected; the reported call must remain for the token contract.

# Checks

Skipped: no draft or production diff exists to check.

# Review

Skipped: no draft exists for behavioural review. The source and protocol compatibility concern is recorded in Facts and decision.

# Redrafts

Skipped: no draft failed and no replan was applicable.

# Build

Skipped: stage 9 calls for a build after a draft passes checks and review; no source patch was made.

# Text

NO_ACTION.md names the external-contract reason and cites the call and protocol. Checked against stage 10: no maintainer-facing issue or PR is sent, and no build or device test is claimed.
