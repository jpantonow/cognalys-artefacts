## Evidence

- Confirmed: `app/src/main/java/com/password/monitor/koin_di/AppModule.kt:19-33` is the whole reported top-level source file, in the reported package, with GPL header and no copied-from note. It imports `java.security.MessageDigest` and the one relevant lambda calls its `getInstance` with literal `"SHA-1"` (line 32). The report concerns the algorithm argument, not call order. No repository helper is called by that expression. `settings.gradle.kts:37` and `app/build.gradle.kts:18-35` identify the app module, not a library.
- Confirmed: the factory call is followed in a separate consumer by `digest(password.toByteArray())` (`app/src/main/java/com/password/monitor/utils/HashUtils.kt:32-41`); the factory lambda does not itself perform update or digest. Bounds-specific overloads do not occur in the examined code. The Koin module is registered in `app/src/main/java/com/password/monitor/appmanager/ApplicationManager.kt:31-36`.
- Confirmed: the digest's hexadecimal uppercase value is split at five characters (`HashUtils.kt:34-41`). The certain callers are `app/src/main/java/com/password/monitor/fragments/main/ScanFragment.kt:190-203,251-256` and `app/src/main/java/com/password/monitor/activities/MultiPwdActivity.kt:105-127`: the first hashes entered text on button click, the second hashes each password in the in-memory list during a scan. They send the prefix via `ApiRepository.getHashes` (`app/src/main/java/com/password/monitor/repositories/ApiRepository.kt:22-25`) and `ApiService.getHashes` (`app/src/main/java/com/password/monitor/api/ApiService.kt:24-27`) to a third-party endpoint; they compare returned lines against the suffix (`HashUtils.kt:45-50`). These declarations and receiving files were read in full. `MultiPwd` contains password and result fields (`app/src/main/java/com/password/monitor/models/MultiPwd.kt:23-27`); `MultiPwdList` is in memory (`app/src/main/java/com/password/monitor/objects/MultiPwdList.kt:26-34`). No hash persistence was found in searches for `MessageDigest`, `digest`, `SHA-1`, `HashUtils`, `getHashPrefixAndSuffix`, `getHashCount`, `hashPrefix`, `hashSuffix`, `prefix`, and `suffix` across `app/src`; this does not prove no external reader exists.
- Confirmed: the README identifies breach scanning and Have I Been Pwned as the service (`README.md:28-30`); `PRIVACY.md:11-23` describes the service and privacy; `CHANGELOG.md:1-14` contains no format migration; `CONTRIBUTING.md:21-24` requests testing and excludes dependency/SDK update PRs. The manifest names the application and internet permissions (`app/src/main/AndroidManifest.xml:22-30`) and has no network security configuration reference. Suppression searches found none on this digest, only an unrelated settings UI suppression (`app/src/main/java/com/password/monitor/fragments/main/SettingsFragment.kt:86`). No digest selection flag or SHA-1 explanatory comment was found in the examined target and callers. The documented service is evidence of a deliberate integration, not itself proof of its wire contract.
- Confirmed: minSdk 26, target/compileSdk 37, release build type and no product flavors in the full module script (`app/build.gradle.kts:27-51`); Koin 4.1.1 (`gradle/libs.versions.toml:26,39`) is a direct dependency (`app/build.gradle.kts:71`). No test dependencies appear in `app/build.gradle.kts:68-77`; no test source files were found by `rg --files app/src` or filename searches. No PR template was found by filename search. Build settings and catalog were read in full.
- Confirmed: key, cipher, IV, component-input parsing and deprecated API questions do not apply to the reported factory argument (`AppModule.kt:24-32`). No rename is planned at this stage. The factory's output is supplied by Koin; exact runtime resolution and any execution timing beyond the two source call paths remain inferred, not proven by source alone (`AppModule.kt:27-32`, `HashUtils.kt:32-34`).
- Search coverage: target source complete; direct source callers and relevant service chain complete for searched names and types; tests and build configuration complete for files found; storage search partial (searched named values, all readers outside examined paths unknown); external contracts partial pending primary-source research. Search absence means only not found in what I examined. RVSec independently reports a runtime SHA-1 value; source identifies a matching expression but does not by itself prove the compiled lambda mapping.

## Research

General facts:
- Confirmed: the primary rule https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl specifies `SPEC java.security.MessageDigest`; events are `g1: getInstance(algorithm);`, `g2: getInstance(algorithm, _);`, updates with byte, byte array, array/offset/length, and ByteBuffer; digests are `output = digest();`, `output = digest(input);`, and `digest(output, offset, len);`. Its exact order is `Get, (DWOU | (Update+, Digest))+`; algorithm constraint is `algorithm in {"SHA-256", "SHA-384", "SHA-512"};`, with `length[preInput] >= preLen + preOffset`, `preOffset >= 0`, `preLen > 0`, `length[output] >= len + offset`, `offset >= 0`, `len > 0`. The supplied rule description limits matching to the specified receiver, not a namesake. The source defines its own policy and does not establish application impact or the installed rule revision. The supplied runtime message additionally lists SHA256, SHA384, SHA512 as accepted aliases; that list decides this report.
- Confirmed: Android's official https://developer.android.com/reference/java/security/MessageDigest documents that getInstance selects the named digest algorithm, digest(byte[]) performs an update and completes the computation, and SHA-1 and SHA-2 variants are supported from API 1. This is relevant to API semantics and minSdk, not the app's runtime provider. Android's official https://developer.android.com/privacy-and-security/cryptography recommends SHA-2 when free to choose and explicitly distinguishes third-party compatibility. It does not say a client may unilaterally change a service format.

Case facts:
- Confirmed: the service's primary documentation https://haveibeenpwned.com/API/v3#SearchingPwnedPasswordsByRange says passwords are represented as SHA-1 or NTLM hashes of UTF-8 text; the range endpoint uses the first five characters and returns matching suffixes and counts. Default responses are SHA-1; `mode=ntlm` selects NTLM. It describes the wire contract, not this app's actual calls; the app's source establishes those. It provides no SHA-2 range format or client-only migration path. A change requires the service to publish/support a compatible alternative; Android version support alone does not solve wire compatibility. Neither an advisory nor a deprecated library was reported. Source and documentation leave deployed service behavior and app security impact beyond this specific lookup unsettled.

## Facts and decision

Facts:
1. Confirmed: `java.security.MessageDigest.getInstance("SHA-1")` appears in the app's Koin module (`app/src/main/java/com/password/monitor/koin_di/AppModule.kt:24-32`).
2. Confirmed: password bytes are digested, converted to uppercase hexadecimal and split after five characters (`app/src/main/java/com/password/monitor/utils/HashUtils.kt:32-41`).
3. Confirmed: single and multiple scans use these parts to request a range and compare the response (`app/src/main/java/com/password/monitor/fragments/main/ScanFragment.kt:190-203,251-256`; `app/src/main/java/com/password/monitor/activities/MultiPwdActivity.kt:105-127`; `app/src/main/java/com/password/monitor/utils/HashUtils.kt:45-50`).
4. Confirmed: that range is sent to the third-party endpoint `https://api.pwnedpasswords.com/range/$prefix` (`app/src/main/java/com/password/monitor/api/ApiService.kt:24-27`); the README describes breach scanning through this service (`README.md:28-30`).
5. Confirmed: HIBP documents SHA-1 as the default range format, returning SHA-1 suffixes, or NTLM via explicit mode; it specifies no SHA-2 format (https://haveibeenpwned.com/API/v3#SearchingPwnedPasswordsByRange).
6. Confirmed: the supplied report rejects SHA-1 and lists SHA-256, SHA-384, SHA-512 and aliases as expected; the primary rule lists the three hyphenated names and digest-input is a permitted branch (https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl).
7. Confirmed: Android supports both SHA-1 and SHA-2 from API 1 and recommends SHA-2 when third-party compatibility does not constrain the choice (https://developer.android.com/reference/java/security/MessageDigest; https://developer.android.com/privacy-and-security/cryptography).
8. Confirmed: the app's minimum Android level is 26 (`app/build.gradle.kts:31-34`); the module registers one digest singleton (`app/src/main/java/com/password/monitor/koin_di/AppModule.kt:27-32`).
9. Confirmed: the focused follow-up `rg -n -i 'hash|digest|pwnedpasswords|range/|sha.?1|sha.?256' app/src README.md PRIVACY.md CONTRIBUTING.md CHANGELOG.md` found the lookup paths and an unrelated release-file checksum; no alternative SHA-2 service or hash persistence reader was found in that search. This only bounds the search, not external consumers.

Missing: actual deployed response and concurrent execution effects require running against a service/device; no such run is needed to establish the argument. The repository can be searched for alternative endpoints and persisted hash readers; the focused search in fact 9 did so and found no alternative or hash storage in what was examined. The external service's future formats cannot be resolved from this repository.

Requirements: the acquisition target is `java.security.MessageDigest.getInstance` (holds, argument target; fact 1); its algorithm is one of the listed values (does not hold, argument value; facts 1 and 6). The array/offset bounds apply when those overloads occur; they are not invoked in the examined digest path (facts 1–3). A permitted event sequence follows acquisition (undecided as a full runtime trace: only runtime decides actual interleaving; the source uses the permitted digest(byte[]) branch, facts 2 and 6). No additional violation is established.

Who and purpose: the module supplies a digest to the single-password and multiple-password scans, which look up a password hash against a breach list (facts 1–4). The other side is the third-party HIBP service, on user-initiated scan paths (facts 3–4). README: “This app seamlessly integrates with [Have I Been Pwned?](https://haveibeenpwned.com) to help you verify whether your passwords have been compromised in any publicly disclosed data breaches.” (`README.md:29`). The digest is a protocol lookup value, not a stored verifier or a cache key; expected suffixes come from the service (facts 2–5). Client-only SHA-2 would produce a different lookup value than the service's documented SHA-1 data, so it cannot preserve this lookup (facts 2–5, 7). No claim of a demonstrated security impact follows from SHA-1's selection alone.

Judgments: (a) cause confirmed (1); (b) argument violation confirmed (1, 6), not a false positive; (c) security impact in this app not established (2–5); (d) replacement compatibility regression risk, since the external contract fixes the digest (2–5); (e) scope not applicable because no patch is proposed. Maintainer responses supplied about other apps' cache keys and checksums do not establish this service's contract; their concern about values compared across releases reinforces preserving consumers, but does not change the decision (facts 2–5). Decision: NO_ACTION, external contract prevents the correction: impact not confirmed. A rule-accepted SHA-2 change would not meet the service format; moving the SHA-1 calculation to another API would only conceal the call. This decision satisfies 3.31 and does not dismiss the violation.

## Plan

Skipped: stage 3 chose no pull request; no safe client-only algorithm substitution was identified because the external range service fixes the comparison format (facts 2–5). No production edit or test is planned.

## Drafts

Skipped: no patch planned; `AppModule.kt:32` remains unchanged to preserve the service lookup described in facts 2–5.

## Checks

Skipped: no draft or production diff exists, so checks 6.1–6.26 and warnings W1–W3 are not applicable. The repository status is checked again at the end.

## Review

Skipped: no source diff to review. The compatibility conclusion rests on the HIBP contract and source consumers in facts 2–5, not on an assumed server.

## Redrafts

Skipped: no initial draft was made and no draft failed. No source edits require reversal.

## Build

Skipped: stage 9 applies only to a draft that passes stages 6 and 7; no draft exists. No build or tests were run.

## Text

NO_ACTION.md records the external-contract reason, cites the actual source and primary service documentation, and does not claim a proven vulnerability or a successful build. The alternative SHA-2 value would change the protocol lookup, while the reported violation is real.
