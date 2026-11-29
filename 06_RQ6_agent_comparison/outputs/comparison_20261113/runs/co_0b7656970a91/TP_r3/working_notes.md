# Evidence

- Confirmed: `AppModuleKt` maps to the top-level file `app/src/main/java/com/password/monitor/koin_di/AppModule.kt:18`; its sole digest factory call is `java.security.MessageDigest.getInstance("SHA-1")` in the Koin registration at line 32, with the platform type imported at line 24. It belongs to the app module (`settings.gradle.kts:40`, `app/build.gradle.kts:28`), not a library. Its copyright header and path show no copied-from note. The report concerns the algorithm argument, not order; the factory literal is unambiguous.
- Confirmed: `ApplicationManager.kt:36` installs this module. `HashUtils.kt:24,32-40` retrieves the digest, hashes the password's bytes, formats uppercase hexadecimal, and splits at five characters. The only source match for `get<MessageDigest>` and digest is this call; the source order is acquisition then `digest(byte[])`, in separate functions. Koin resolution is inferred from the registration and type. The factory lambda has no repository helper of its own; adjacent registration helpers are unrelated to its digest.
- Confirmed: the certain callers of `getHashPrefixAndSuffix` are `ScanFragment.kt:197-202` and `MultiPwdActivity.kt:125-126`; the first uses entered text, stores both parts in fields and checks on button press, the second uses each list password in asynchronous batches. Both pass the prefix through `ApiRepository.kt:24-25` to `ApiService.kt:26-27`, which sends it to the service, and compare the suffix to returned lines via `HashUtils.kt:45-50`; results feed display or breach fields (`ScanFragment.kt:255-256`, `MultiPwdActivity.kt:126-131`). These are not merely name-only matches; imports identify the declarations. The compared value comes from the remote service. External consumers and server behavior are partial/unknown.
- Confirmed: no digest persistence or preference keys occur in the traced code (`HashUtils.kt:32-50`, `ScanFragment.kt:67-68,197-202,251-256`, `MultiPwdActivity.kt:125-131`); search for `hashPrefix`, `hashSuffix`, digest APIs, and the two hash helpers in `app/src` found these references. Completeness of other external readers cannot be established. The two fields are mutable, and the multi-password path can run concurrently (`MultiPwdActivity.kt:119-126`); runtime effects are unsettled. No key, IV, salt, nonce, cipher block, editable parse or deprecated API is involved in the reported acquisition (`AppModule.kt:24-33`).
- Confirmed: `README.md:5,28-30` describes breach scanning through Have I Been Pwned; the manifest `app/src/main/AndroidManifest.xml:24-47` registers the application and launcher. No suppression, flag or comment explaining SHA-1 was found in the target file or digest path; searched `Suppress`, `noinspection`, and network configuration terms in `app/src` and README. `ApiManager.kt:40-47` pins a certificate for the service but does not set the digest algorithm. The target header is a GPL notice (`AppModule.kt:1-16`).
- Confirmed: `app/build.gradle.kts:28-35,69-76`, `settings.gradle.kts:40`, `gradle/libs.versions.toml:25,27,37-43` define the Android app, minSdk 26, target 37, Koin 4.1.1 and Ktor 3.5.0; no flavours or test dependencies are declared in the full app build file. No unit or instrumentation tests or test source files were found by searching `app/src` file paths for test and androidTest. No relevant test source set was found in the build file. `CONTRIBUTING.md:20-23` requests testing and discourages dependency/SDK update PRs.
- Search coverage: target source complete; callers complete for the searched symbols in `app/src`; tests complete for paths searched; build configuration complete for the specified Gradle files; stored digest data partial (traced paths and searched symbols, external storage/readers unknown); external contracts partial pending official research. Resource variants, component permissions, rename references and full unrelated helpers are not applicable to the selected acquisition. No file format migration documentation was found in the README; documentation search is partial. There was no reported order failure, key generation or dependency advisory.

# Research

General facts:
- Confirmed, primary rule source: https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl specifies `java.security.MessageDigest`, `g1: getInstance(algorithm);`, `g2: getInstance(algorithm, _);`, update byte, array, slice and ByteBuffer events, digest with input or after update, `Get, (DigestWithInput | (Update+, DigestAfterUpdate))+`, and `algorithm in {"SHA-256", "SHA-384", "SHA-512"}`. Slice bounds require nonnegative offset, positive length, and enough space. It constrains the receiver type; a namesake method alone does not qualify. Source is the rule authors' primary text, with no guarantee it is RVSec's bundled revision. The report's explicit accepted list additionally includes undashed aliases; its message governs this report. It does not establish application purpose or impact.
- Confirmed, official Android API: https://developer.android.com/reference/java/security/MessageDigest documents `getInstance` selecting the named digest, `digest(byte[])` completing the calculation, and SHA-256 support from API 1; https://developer.android.com/privacy-and-security/cryptography recommends SHA-2 when free to choose and acknowledges third-party compatibility constraints. These sources describe APIs, not the app. An algorithm change changes the digest and thus any format or external comparison using it; compatibility and migration depend on the consumer.

Case facts:
- Confirmed, service owner's primary documentation https://haveibeenpwned.com/API/v3#PwnedPasswords specifies SHA-1 of UTF-8 passwords, the first five hexadecimal characters for a range request, and SHA-1 suffixes by default; NTLM is a separate optional mode. SHA-256 is not the specified response format. This is the external service named by `ApiService.kt:27` and README.md:29. A client-only SHA-256 switch cannot retain that comparison. It does not establish deployed service behavior or rule out a future service migration.
- Confirmed: the report names no advisory or deprecated API; the relevant published external contract is the Pwned Passwords API, not a claimed RFC. No further standard search is necessary. The sources resolve API support and format; effects on live devices and the service remain untested.

# Facts and decision

Facts:
1. Confirmed: The app registers the Java platform digest with literal `SHA-1` (`app/src/main/java/com/password/monitor/koin_di/AppModule.kt:24,32`).
2. Confirmed: The helper hashes password bytes and splits uppercase hex at five characters (`app/src/main/java/com/password/monitor/utils/HashUtils.kt:32-40`).
3. Confirmed: Single and multiple scan callers use those parts to request a range and match a returned suffix (`app/src/main/java/com/password/monitor/fragments/main/ScanFragment.kt:197-202,251-256`, `app/src/main/java/com/password/monitor/activities/MultiPwdActivity.kt:125-131`, `app/src/main/java/com/password/monitor/utils/HashUtils.kt:45-50`, `app/src/main/java/com/password/monitor/api/ApiService.kt:26-27`).
4. Confirmed: The service documents SHA-1 range requests and SHA-1 suffix responses by default; its optional NTLM mode is separate (https://haveibeenpwned.com/API/v3#PwnedPasswords). Its documentation does not offer a SHA-2 range format.
5. Confirmed: Android provides SHA-256 from API 1 and recommends SHA-2 where third-party compatibility is not required (https://developer.android.com/reference/java/security/MessageDigest, https://developer.android.com/privacy-and-security/cryptography). The app minSdk is 26 (`app/build.gradle.kts:33`).
6. Confirmed: The rule models `java.security.MessageDigest` acquisition, updates and digests and requires its specified SHA-2 names (https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl). RVSec's provided message adds undashed SHA-2 aliases to its accepted values. Neither includes SHA-1.
7. Confirmed: The README describes the intended service: “This app seamlessly integrates with Have I Been Pwned?” (`README.md:28-29`). The single scan is started by the check button (`ScanFragment.kt:192-202`); the multiple scan starts in the activity (`MultiPwdActivity.kt:106-109`).
8. Confirmed: A focused repository-wide search for SHA names, digest, the helper names, fields and endpoint found only the traced digest use; README release-file hashes and certificate pin are separate uses (`README.md:84-115`, `ApiManager.kt:46`). No alternate digest service or stored reader was found in what was examined. External consumers and deployed behavior cannot be exhaustively established by repository reading.

Missing evidence: deployed service behavior and actual app execution require a runtime check; the published service contract answers the compatibility question without one. Repository follow-up searched all tracked and unignored files for SHA names, `MessageDigest`, digest calls, service endpoint, hash fields and helpers; no alternate SHA-2 lookup or digest persistence was found in what was examined. External contracts are necessarily partial.

Requirements: The acquisition is on the named platform type: holds (1, 6), target requirement. The algorithm is one of RVSec's listed SHA-2 values: does not hold (1, 6), argument requirement. Acquisition precedes a permitted digest-with-input path: holds for the traced path (1–3, 6); actual complete runtime sequence is undecided because only runtime decides scheduling and reuse. The offset/length constraints apply to slice overloads; those overloads were not found in the examined path (2, 6).

The registration provides a digest to the single- and multiple-password breach scans (1–3, 7). The other side is the third-party Pwned Passwords service (3–4, 7), reached when users initiate these scans; the registration itself is lazy, with runtime resolution not independently tested. The digest is a wire-format lookup and local comparison value, not password storage or a cache key (2–4). The service supplies the expected suffix (3–4). Client-only SHA-256 would not match its documented default response format (4); migration requires an externally supported matching format or a different service, neither shown here. No impact from SHA-1 in this specific lookup is established by the sources.

Judgements: (a) cause confirmed (1); (b) violation confirmed (1, 6); (c) security impact not established (2–4); (d) replacement is a regression risk against a confirmed external contract (3–4); (e) scope of safe correction incomplete because the external format is outside this repository (4). The third-party service dictates the digest; this is not a false positive. The earlier other-project maintainer comments distinguish cache names or checksums from authentication and do not establish this service's contract; their technical caution about changing compared values is consistent with facts 3–4. No maintainer policy forbids this work (`CONTRIBUTING.md:20-23`).

Decision: NO_ACTION.md, reason “an external contract prevents the correction: impact not confirmed”. A SHA-2 swap would change the data sent and compared (2–4); a different implementation of the same SHA-1 merely conceals the checked call. A client-only change cannot preserve the documented service behavior. The report is nevertheless real (1, 6), and no security impact is established (2–4).

# Plan

Skipped: stage 3 chose no action because of the external contract; no production edit is planned (facts 1–4).

# Drafts

Skipped: no PR plan and no safe client-only value replacement (facts 3–4).

# Checks

Skipped: no draft or production diff to check (stage 3). No checklist result is claimed.

# Review

Skipped: no draft to review. The intended request and suffix comparison require the service's SHA-1 format (facts 2–4).

# Redrafts

Skipped: no draft to redraft; no production files were changed (stage 3).

# Build

Skipped: stage 9 applies to a draft passing stages 6 and 7; none was made. No build or test result is claimed.

# Text

NO_ACTION.md records the external-contract reason, the source call, the service format and absence of established impact. Checked against stage 10: the required reason is first, citations point to the source and official service documentation, and no claim of a build or test is made.
