# Evidence

- Confirmed: `app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt:21,46,96` maps the reported package and Kotlin file facade to the top-level extension; the entire file was read first. The header credits Feeder (`:1-5`), a sign of copied origin, though the exact provenance is unknown. The source belongs to the app module (`settings.gradle.kts:17`, `app/build.gradle.kts:38`).
- Confirmed: the report concerns the TrustManager[] argument of `javax.net.ssl.SSLContext.init`, imported at `OkHttpClientModule.kt:46` and called on `SSLContext.getInstance("TLS")` at `:153-154`. The source order is getInstance then init then socketFactory (`:153-157`); no engine occurs there. The separate rule's exact protocol constraint is not met by the literal `TLS`; the random argument is null and the key-manager array contains a nullable application manager (`:102-130,153-154`).
- Confirmed: the reported trust array is `arrayOf(trustManager)`; when `trustAllCerts` is true it contains an anonymous application `X509TrustManager` with empty checks (`:132-148`), not a factory product. When false it comes from OkHttp `Platform.get().platformTrustManager()` (`:149-150`), whose implementation was not examined. Its `SSLContext` socket factory and same trust manager are installed in the builder (`:155-157`).
- Confirmed: the only `setupSsl` name match searched across app/src is the certain call in `cachingHttpClient` (`:89-90`); it uses caller inputs. Both certain `cachingHttpClient` calls are `provideOkHttpClient` (`:59-66`) and `ProviderAPI` (`app/src/main/java/me/ash/reader/infrastructure/rss/provider/ProviderAPI.kt:10-18`); both omit `trustAllCerts`, whose default is true (`:73`). The latter passes its certificate alias; the former defaults it to null (`:76`). Search was `rg` for both names, aliases, trust flag and OkHttpClient across app/src; no other declarations found in what I examined.
- Confirmed: the singleton client is injected into RSS requests (`app/src/main/java/me/ash/reader/infrastructure/rss/RssHelper.kt:45,253-254`) and the image loader (`app/src/main/java/me/ash/reader/infrastructure/di/ImageLoaderModule.kt:30-36`); the provider client makes Fever requests (`app/src/main/java/me/ash/reader/infrastructure/rss/provider/fever/FeverAPI.kt:21-26`). README.md:29,43-65 describes an RSS reader and Fever, Google Reader and FreshRSS accounts. External peers and their certificate configurations remain unknown.
- Confirmed: deliberate relaxation appears as `trustAllCerts: Boolean = true` and `hostnameVerifier { _, _ -> true }` and `@SuppressLint("CustomX509TrustManager")` (`OkHttpClientModule.kt:73,132-145`); no explanation or UI switch was found in searches for those terms and certificate/self-signed text in app/src/main/java, resources and README.md. This is a programmatic option, not an established user setting. Main manifest allows cleartext (`app/src/main/AndroidManifest.xml:42`); the Google Play manifest also does (`app/src/googlePlay/AndroidManifest.xml:26`). No networkSecurityConfig reference was found in the examined manifests and source search.
- Confirmed: minSdk 26, targetSdk 34, github/fdroid/googlePlay flavors are in app/build.gradle.kts:40-72; direct OkHttp version is 5.0.0-alpha.12 (`app/build.gradle.kts`, `gradle/libs.versions.toml:45,103`). Unit tests use JUnit and Mockito (`app/build.gradle.kts` testing dependencies); src/test exists, but a test directly covering setupSsl was not found in the app/src search. README credits Feeder (README.md:145). No PR template or contributing file was found by filename search.
- Confirmed: setupSsl has no repository helper calls other than the Android KeyChain, OkHttp and standard APIs (`OkHttpClientModule.kt:96-163`). No generated secret, stored value or return value is involved; it mutates the builder. Key/IV/seed provenance, cipher size, parse hazards and stored-format migration are not applicable to this report. The manager's client certificate alias comes from the caller and can reach Android KeyChain (`:102-128`); the change under consideration does not alter that alias.
- Coverage: target source and direct callers complete for textual names in repository; tests, build configuration and transitive client consumers partial; stored data not applicable to the trust manager itself; external contracts partial by nature. Enabled and negotiated TLS versions are unknown; no relevant setting was found in the target file. No later repository history or hosting-site discussions were read.

# Research

## General facts
- Confirmed, primary rule: https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SSLContext.crysl declares `SPEC javax.net.ssl.SSLContext`, `getInstance(protocol)` or `getInstance(protocol, _)`, `init(km, tm, random)`, optional `createSSLEngine()` or `createSSLEngine(_,_)`, order `Get, Init, Engine?`, `protocol in {"TLSv1.2", "TLSv1.3"}`, and `generatedKeyManagers[km]`, `generatedTrustManagers[tm]`, `randomized[random]`; `getDefault()` is forbidden. It is scoped to SSLContext, not merely a same-named app method. It expresses provenance, not certificate verification quality; it does not describe handshake protocol negotiation.
- Confirmed, official Android API https://developer.android.com/reference/javax/net/ssl/SSLContext : init supplies peer trust decisions through its trust managers; null arguments select provider defaults. API added at level 1. Source documents API behavior, not this app's runtime state.
- Confirmed, official https://developer.android.com/reference/javax/net/ssl/X509TrustManager : checkServerTrusted builds and validates a path to a trusted root and rejects untrusted chains. Official https://developer.android.com/privacy-and-security/security-ssl warns against a no-op trust manager and recommends trusting the issuer, including a network security configuration for self-signed certificates. These sources establish general safety, not a deployed attack.
- Confirmed: no standard, advisory or external protocol fixing the manager is identified by this report; no advisory or deprecation research applies. Changing trust decisions affects which connections succeed, not the representation of stored data; the sources do not establish the app's deployed peers or a universal migration path for their certificates. Supported app versions are repository facts, not an external source conclusion.

## Case facts
- Confirmed: Android's documented server check contrasts with the no-op body in `app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt:142-145`. The external documentation cannot establish what connections this app actually makes or whether a peer depends on skipped verification. Unknown: actual enabled and negotiated protocol versions and server certificates; a device and peer would be needed.

# Facts and decision

## Facts
1. Confirmed: the application creates an X509TrustManager whose server check returns Unit, and passes it to SSLContext.init when trustAllCerts is true (`app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt:132-154`).
2. Confirmed: both repository calls of cachingHttpClient omit that flag, whose default is true (`app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt:59-76`, `app/src/main/java/me/ash/reader/infrastructure/rss/provider/ProviderAPI.kt:10-18`).
3. Confirmed: the code explicitly labels the behavior `trustAllCerts`, suppresses the custom-manager lint and also accepts all hostnames (`app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt:73,132-145`).
4. Confirmed: the clients are used for RSS and provider requests and images (`app/src/main/java/me/ash/reader/infrastructure/rss/RssHelper.kt:45,253-254`, `app/src/main/java/me/ash/reader/infrastructure/rss/provider/fever/FeverAPI.kt:21-26`, `app/src/main/java/me/ash/reader/infrastructure/di/ImageLoaderModule.kt:30-36`). README describes third-party account integrations (`README.md:57-65`).
5. Confirmed: Android documents the purpose of server chain validation and warns against a no-op manager (https://developer.android.com/reference/javax/net/ssl/X509TrustManager, https://developer.android.com/privacy-and-security/security-ssl). SSLContext uses the supplied manager for peer trust decisions (https://developer.android.com/reference/javax/net/ssl/SSLContext).
6. Confirmed: the rule requires generated trust managers at init and the literal protocol alternatives; the source calls `getInstance("TLS")`, init with an app manager and null random, then obtains the socket factory (`app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt:132-157`, https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/refs/heads/master/JavaCryptographicArchitecture/src/SSLContext.crysl).
7. Confirmed: a focused follow-up `rg` over app/src and README.md for `trustAllCerts =`, callers, suppressions, self-signed, networkSecurityConfig, certificate pins and connectionSpecs found no explicit flag assignments, certificate pin or self-signed explanation in what was examined; the only flag branch and suppression are in the target (`app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt:69-150`). It cannot establish external peer configurations.

## Missing evidence and decision
Unknown: deployed server certificates and whether users depend on accepting them; only runtime or maintainer/user knowledge can settle this. The focused repository search in fact 7 found no further in-repository explanation; a search cannot disprove external dependencies. Unknown: effective TLS versions on devices and negotiated versions; only runtime can establish these. The context requests negotiating `TLS` (fact 6), not one pinned version; no legacy negotiation is inferred.

Confirmed: the required factory provenance for the manager does not hold on the true branch (argument value, facts 1, 6); the protocol literal requirement does not hold (argument value, fact 6), and null random lacks the stated provenance (argument value, fact 6). The key-manager predicate is undecided for the custom alias path and does not hold for the null member on the default path (fact 6 and `app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt:102-130,154`). Confirmed: local order holds and getDefault is absent from the whole target method (fact 6); optional engine is absent. Other requirements are separate from the reported condition and are not the cause being addressed.

Confirmed: setupSsl configures the clients called by the singleton provider and ProviderAPI (facts 1, 2); they connect to feed sites and third-party or user-configured service accounts (fact 4). The behavior runs by default, with a programmatic flag that explicitly enables it (facts 2, 3). Unknown: the other side's actual trust configuration. Confirmed: these passages show the design: `trustAllCerts: Boolean = true`, `hostnameVerifier { _, _ -> true }`, and `@SuppressLint("CustomX509TrustManager")` (`app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt:73,133,135`).

Judgements: cause confirmed (1, 2); reported violation confirmed (1, 6); security impact confirmed as absent server certificate validation for these clients, with hostname verification also disabled (1-5), not a claim of an actual attack; compatibility regression risk because the deliberate unconditional trust behavior is removed by a platform trust manager (2, 3); scope incomplete for external peers (4, 7). The flag expresses deliberate insecure behavior and the repository calls it by default; replacing the manager would remove that behavior for everyone, while preserving its true branch would leave the report unchanged. An opt-in or certificate-pinning design needs maintainer direction and cannot be invented here. Therefore ISSUE.md is appropriate under 3.21 and 3.31, not a claim of false positive. The supplied other-project maintainer response about an explicit skip-check option supports preserving such a path, but does not establish any facts about this app. The OkHttp response about another version does not establish this app's enabled protocols. No proposal or history from this repository was consulted.

# Plan

Skipped: stage 3 selected an issue because the deliberate default cannot be removed under the stated constraints without a compatibility decision. No source edit or test is planned.

# Drafts

Skipped: no pull request draft was selected.

# Checks

Skipped: no source diff exists to check.

# Review

Skipped: no source draft exists to review; the issue describes the observed server validation and asks for a policy decision.

# Redrafts

Skipped: no drafts were attempted and no edits need reverting.

# Build

Skipped: the specified build applies after a source draft passes checks and review; no source draft was made. No build or device test is claimed.

# Text

Confirmed: ISSUE.md names the source method and SSLContext, describes the default behavior and RVSec's report, explains the compatibility decision, asks one question, and offers a next step. It makes no build or exploit claim and does not refer to these notes. It contains no rule identifier or forbidden terminology. No repository issue template was found in the filename search; the prompt's issue format was followed.
