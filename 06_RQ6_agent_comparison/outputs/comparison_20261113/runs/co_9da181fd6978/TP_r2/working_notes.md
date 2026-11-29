# Evidence

- Confirmed: `app/src/main/java/org/cry/otp/MD5.java:8-43` is the reported app class, not a dependency or generated class. Its header identifies project authors, not an upstream copy. It imports `java.security.MessageDigest` and passes the literal `"MD5"` to `getInstance` at line 19. The report concerns the algorithm argument. The source order is getInstance, update(byte[]), digest() (lines 19-21); no offset overloads are used. The only repository method it calls is its own `asHex`, whose body returns the field (lines 41-42); other calls are platform methods.
- Confirmed: exhaustive repository text searches for `MD5`, `asHex` and `mOTP.gen` found constructor calls at `mOTP.java:20,23` and `Profiles.java:250`. All are certain matches in the same package. `mOTP.gen` derives a secret from the seed, then hashes epoch + secret + PIN and returns six hex characters (`mOTP.java:17-25`). `Home.java:54-70,152-159` invokes it on the mOTP button, displays and copies the result. `Profiles.java:199-204,245-255` shows the first 16 hex characters of the seed digest as the secret for mOTP. These are authentication-related values leaving the app; the verifier and its implementation are unknown.
- Confirmed: the seed is user-entered and length-checked (`ProfileSetup.java:33-61`), stored in the database and preferences (`ProfileSetup.java:538-574`, `DBAdapter.java:21-35,61-93`), and read by `Profiles.java:65-77,199-204` and `Home.java:114-124`. `AndroidManifest.xml:5` enables backup. Search for KEY_SEED and backup in app/src found these readers/writers; external backup consumers and restored data were not examined. No digest is stored under the seed key in these paths.
- Confirmed: mOTP is a selectable type (`app/src/main/res/values/arrays.xml:3-7`, `Profiles.java:41-55`), and the code points to its algorithm description (`mOTP.java:13-15`). No suppressions or noinspection markers were found by searching app/src/main/java and the manifest; no network-security configuration or explicit backup rules were found in app/src by filename search. Search is partial regarding all possible policy mechanisms. The reported code has no key, IV, salt, nonce or random seed generation; its named seed is user input.
- Confirmed: `settings.gradle:4` includes app; `app/build.gradle:1-29` declares application namespace org.cry.otp, minSdk 21, target/compile 36, no product flavours and JUnit 4.13.2. `app/src/test/java/TotpTests.java:1-67` tests TOTP and Base32, not MD5 or mOTP. Search of test filenames and references found no test for this class. `AndroidManifest.xml:8-25` declares ProfileSetup and Home with no explicit exported or permission attribute, and launcher Profiles exported true without permission. Values resources have Chinese variants; mOTP setup and home layouts provide the relevant controls (`app/src/main/res/layout/motp_setup.xml`, `motp_main.xml`).
- Confirmed: no README, docs directory, contribution guide or PR template was found in repository file-name searches. Thus the README's app description is unknown; resources identify mOTP, HOTP and TOTP (`app/src/main/res/values/strings.xml:19-20`). No exact cipher block size, shared mutable digest or deprecated-library migration is implicated (`MD5.java:14-21`). Editable PIN/seed are not passed to a parse operation on this path (`mOTP.java:17-25`, `ProfileSetup.java:33-61`).
- Search coverage: target source and direct constructor callers complete for repository text matches; consumers and persisted seed paths substantially examined, external contracts necessarily partial; tests and build configuration examined, device-qualified resources and backup behavior partial. Runtime verifier/peer and its configuration remain unknown. The supplied report is independent of this source trace, not proof of its security impact.

# Research

General facts:
- Confirmed: [rule source](https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl), primary rule author, states `SPEC java.security.MessageDigest`, events `g1: getInstance(algorithm);`, `g2: getInstance(algorithm, _);`, update on byte, byte[], offset/length or ByteBuffer, and digest(), digest(input), digest(output, offset, len); order `Get, (DWOU | (Update+, Digest))+`; condition `algorithm in {"SHA-256", "SHA-384", "SHA-512"}` and bounds on the offset overloads. It targets that receiver type, not just a same-named method. Its current master revision may differ from the checker revision; the report's own list additionally accepts SHA256, SHA384 and SHA512.
- Confirmed: [Android MessageDigest reference](https://developer.android.com/reference/java/security/MessageDigest), official API documentation, says the API computes message digests and describes update followed by digest; MD5 and SHA-256 are available from API 1. [Android cryptography guidance](https://developer.android.com/privacy-and-security/cryptography) recommends SHA-2 when free to choose without third-party compatibility constraints. These sources document platform behavior and general recommendations, not this application's verifier or migration.

Case facts:
- Confirmed: [Mobile-OTP, “How it's done”](https://motp.sourceforge.net/), primary protocol project documentation referenced in `mOTP.java:14`, specifies MD5 of time, a four-digit PIN and a 16-hex-digit initialization secret, with the first six hex digits used as the password and a server verifying it. It does not specify the app's seed-to-secret conversion in this passage or prove what any deployed server does. A unilateral switch of the final digest changes the protocol value; no protocol migration is documented there. The initialization secret is separately displayed to provision peers (`Profiles.java:249-251`); changing its derivation would change existing credentials computed from stored seeds. The app's minimum API does not prevent SHA-256, but protocol and credential compatibility do. The protocol site states its own view of MD5 impact; that claim does not establish impact in this particular app.
- Unknown: which actual service users use, and how it is provisioned or migrated. Repository and source do not establish deployed systems or a migration path. No advisory or deprecated library was named; research into one is inapplicable.

# Facts and decision

Facts:
1. Confirmed: `MD5.java:10,19-21` acquires the platform MessageDigest with literal MD5, updates it and calls digest on that object.
2. Confirmed: the rule's target, order and predicate are as quoted in Research (https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl); the report lists MD5 as found and six accepted values, none MD5 (user-provided report).
3. Confirmed: `mOTP.java:17-25` derives the initialization secret from the stored seed and hashes time, that secret and PIN; `Home.java:53-66` displays and copies the result. `Profiles.java:245-251` displays the same derived secret. `app/src/main/res/values/strings.xml:36` tells users how to view the secret.
4. Confirmed: `ProfileSetup.java:33-61,538-575`, `DBAdapter.java:61-93`, `Profiles.java:63-71,201-204` and `Home.java:116-119` establish storage and subsequent reads of the seed, not its digest.
5. Confirmed: the documented Mobile-OTP algorithm specifies MD5 for OTP generation and server verification (https://motp.sourceforge.net/ section “How it's done”); `mOTP.java:13-25` identifies and implements this protocol. The documentation does not mandate this app's initial seed hashing.
6. Confirmed: Android recommends SHA-2 where third-party compatibility is not required and supports both MD5 and SHA-256 since API 1 (https://developer.android.com/privacy-and-security/cryptography, https://developer.android.com/reference/java/security/MessageDigest). The application supports API 21 onward (`app/build.gradle:7-12`).
7. Confirmed: selectable mOTP is used for a profile and the user triggers generation (`Profiles.java:41-45`, `Home.java:53-66,150-159`); the displayed secret is intended for a user to retrieve (`app/src/main/res/values/strings.xml:36`). The project resource points to the protocol (`app/src/main/res/values/strings.xml:19`).
8. Confirmed: focused follow-up search of app/src/main and app/src/test for mOTP, MD5, seed, secret, SHA-256, migration and backup found no mOTP migration or alternate verifier in what was examined; TOTP's SHA selection is separate (`Home.java:137-148`). A search cannot establish absence of an external consumer.

Missing: actual peer, stored peer credentials and deployment choices are outside the repository and require inquiry or operation of the relevant service. Focused repository search above did not find a server or migration; that search cannot resolve external use. A runtime visit could show whether a particular profile executes a path, but cannot establish all consumers.

Rule requirements: the factory is on MessageDigest (holds, receiver: 1,2); its algorithm is among the allowed values (does not hold, argument: 1,2); get precedes update and digest (holds in this source sequence, order: 1,2); offset/length conditions apply when their overloads are used (not applicable, 1,2). The supplied algorithm finding is confirmed, independent of impact. The digest is used for a displayed enrollment secret and an OTP for an external verifier (3,5,7); the expected peer value and exact deployed peer are unknown, but the published protocol defines its computation (5). It runs when a user chooses mOTP and generates or views the secret (7). The other side is an external verifier, specific operator unknown (5). Client-only replacement changes the protocol and existing secret derivation (3-5); this is a concrete compatibility problem, not merely a hypothetical old server.

Judgements: (a) cause confirmed (1); (b) violation confirmed (1,2); (c) security impact in this app not established, as the digest participates in authentication but impact from this particular choice is not established (3,5); (d) replacement has regression risk for existing enrolled credentials and violates the published OTP algorithm (3-5); (e) scope not applicable because no change is proposed. The final OTP digest is fixed by the published protocol (5, 3.19); the seed digest is additionally tied to the externally provisioned secret and the stored seed (3,4), and is not independently established as mandated by the protocol. Existing maintainer responses supplied for other projects do not establish behavior here; their concern about values compared across releases reinforces the need to retain the credential (3,4). Decision: NO_ACTION, external contract prevents the correction, impact not confirmed. This is a real violation, not a false positive. No safe client-only correction satisfies the report while preserving these values. The standard exception and external credential are distinct reasons for retaining the two uses of the same constructor.

# Plan

Skipped: stage 3 selected NO_ACTION rather than PR. Confirmed: replacing the constructor literal would change both the protocol digest and the derived enrollment secret (`MD5.java:19`, `mOTP.java:20-24`, `Profiles.java:249-251`, https://motp.sourceforge.net/). No production edit is planned.

# Drafts

Skipped: no source draft is appropriate under the stage 3 outcome. Confirmed: the same constructor serves both usages (`mOTP.java:20-23`, `Profiles.java:250`).

# Checks

Skipped: no draft or production diff exists to assess under 6.1–6.26 or W1–W3. Confirmed: no source changes were made in this task; final status will be checked after the text is written.

# Review

Skipped: no diff exists for stage 7 behavioral review. Confirmed: the source behavior and compatibility obstacle were assessed in Facts and decision (`mOTP.java:17-25`, `Profiles.java:245-251`, https://motp.sourceforge.net/).

# Redrafts

Skipped: no draft failed and no replan applies. Confirmed: no production edit was made (`MD5.java:19`).

# Build

Skipped: stage 9 calls for a build only after a draft passes stages 6 and 7; no draft was made. Build status unknown.

# Text

Confirmed: NO_ACTION.md is the selected output; its reason is “an external contract prevents the correction: impact not confirmed” (Facts 1–7). It cites the protocol's “How it's done” section and the source paths, distinguishing the protocol-mandated OTP hash from the app's seed-derived enrollment secret. It makes no claim that a build ran. The stage 10 review checks the named reason, short explanation, code and documentation citations, and exactly one maintainer outcome file.
