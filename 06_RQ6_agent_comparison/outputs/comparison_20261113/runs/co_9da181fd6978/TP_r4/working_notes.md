## Evidence

- Confirmed: `app/src/main/java/org/cry/otp/MD5.java:8-44` is the complete reported class, owned by the `:app` Android application (`settings.gradle:4`, `app/build.gradle:1-14`); its header names the project copyright and no copying notice. The import at line 10 resolves the factory at line 19 to `java.security.MessageDigest`. The report concerns its algorithm argument, the literal `MD5` (line 19). Source order is getInstance, update(byte[]), digest() (lines 19-21). The constructor uses platform and standard-library methods only; `asHex` returns the final field (lines 38-42). No key, IV, salt or nonce is passed to this call.
- Confirmed: all constructor references found by `rg -n '\bMD5\b|\.asHex\(' .` are `mOTP.java:20,23-24` and `Profiles.java:250`; they bind to this package-private class. The former hashes the seed, truncates its hex to 16 characters, then hashes time, that secret and PIN and truncates to six; the latter displays the same derived secret (`Profiles.java:249-252`). `Home.java:54-66` calls `mOTP.gen`, displays the result and can copy it. `mOTP.java:13-15` links an algorithm description. This is a user-selected mOTP profile (`Profiles.java:43-45`, `Home.java:152-155`). The external verifier and its inputs are not in what I examined.
- Confirmed: user-entered seed is saved in the profiles database and preferences (`ProfileSetup.java:33-61,537-572`, `DBAdapter.java:60-70`); the database reader and preference copy are in `Profiles.java:64-83,198-204`, and `Home.java:118-119` reads preferences. `Profiles.java:249-252` reads a database seed to display its derived value. Backup is enabled (`app/src/main/AndroidManifest.xml:5`). The digest itself is displayed or used to derive an OTP, not written as a database field in these paths. Search for `KEY_SEED`, `getAll(`, `MD5`, and `asHex` was repository-wide; external readers and backup consumers remain partial.
- Confirmed: target source and all its direct callers were examined, and references searched repository-wide; tests search (`rg --files` and `rg MD5 app/src/test`) found no MD5 or mOTP test in the sole test source set, only `app/src/test/java/TotpTests.java`. Build configuration examined: min SDK 21, target/compile 36, no product flavors declared, JUnit 4.13.2 (`app/build.gradle:5-29`); `settings.gradle:4` includes app. Manifest examined, with launcher Profiles exported and other activities having no explicit exported or permission attributes (`app/src/main/AndroidManifest.xml:9-22`). No suppression, network-security configuration, or algorithm gate found in `rg` searches of main source and manifest; the selected profile gates execution. No README or design documentation found in `rg --files` and root listing; `app/src/main/res/values/strings.xml:19` lists mOTP, HOTP and TOTP references. External contracts are partial; runtime reachability is reported by RVSec, not independently reproduced.
- Confirmed: exact input size and shared mutable state are not relevant to this digest constructor; no parsing occurs there (`MD5.java:13-44`). Dependency migration, R references and rename analysis are not required unless a patch is selected. The project has no README in files examined; its OTP UI and algorithm types establish its function (`Home.java:36-38,54-60`).

## Research

General facts:
- Confirmed, primary rule source: https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl declares `SPEC java.security.MessageDigest`, `g1: getInstance(algorithm);`, `g2: getInstance(algorithm, _);`, `Get := g1 | g2;`, update overloads byte, byte array, array with offset and length, ByteBuffer, and digest overloads no argument, byte array and output array with offset and length. Its order is `Get, (DWOU | (Update+, Digest))+`; constraint is `algorithm in {"SHA-256", "SHA-384", "SHA-512"};` with nonnegative offsets, positive lengths and array bounds for offset overloads. The specification names the receiver type, so it is not just any namesake. The supplied report separately lists SHA256, SHA384 and SHA512 as accepted spellings too. The source is the current published rule, not proven to be the bundled revision.
- Confirmed, official Android API https://developer.android.com/reference/java/security/MessageDigest: getInstance selects the algorithm, update supplies data and digest completes the calculation; SHA-256 and MD5 are available from API 1. Android recommends SHA-2, such as SHA-256, for general message digests: https://developer.android.com/privacy-and-security/cryptography. These sources describe API behavior and recommendations, not this app's compatibility. Changing algorithms changes the resulting digest; Android documentation does not prescribe migration for this external protocol or its stored seed.

Case facts:
- Confirmed, primary protocol author https://motp.sourceforge.net/ section “How it's done”: Mobile-OTP specifies MD5 over epoch, PIN and a 16-hex-digit initialization secret, with the first six hex digits used as the OTP and checked by a server. Its installation section places the initialization secret on the authentication server. This documents the OTP wire contract; it does not establish which server this user operates or that seed derivation is required by the protocol. The same page discusses Mobile-OTP's security assumptions; these are not a demonstration of deployed impact. A coordinated move to a different algorithm would require a different protocol/peer agreement; no such migration is documented there. No advisory or deprecated API was named, so advisory research was inapplicable.

## Facts and decision

Facts:
1. Confirmed: the app's `MD5` constructor acquires `java.security.MessageDigest` with literal `MD5`, updates it with the supplied string bytes and produces hex (`app/src/main/java/org/cry/otp/MD5.java:10,16-42`).
2. Confirmed: `mOTP.gen` hashes the stored seed for a 16-character secret, then hashes epoch, secret and PIN for a six-character OTP (`app/src/main/java/org/cry/otp/mOTP.java:17-25`). `Home` obtains the seed from preferences and displays and copies the OTP (`app/src/main/java/org/cry/otp/Home.java:53-66,118`).
3. Confirmed: profile setup stores the entered seed (`app/src/main/java/org/cry/otp/ProfileSetup.java:33-61,538-568`); Profiles displays the derived secret (`app/src/main/java/org/cry/otp/Profiles.java:195-204,245-251`). Its instructions say: “this is the seed which generates your secret key” and tell users to select “View Secret” (`app/src/main/res/values/strings.xml:36`).
4. Confirmed: Mobile-OTP's “How it's done” specifies MD5 of time, PIN and initialization secret and the first six hex digits for the OTP; its installation directs the secret to the authentication server (https://motp.sourceforge.net/). The rule requires an algorithm from its SHA-2 set and the reported message additionally lists unhyphenated names (https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl; user-provided RVSec report).
5. Confirmed: the project's mOTP class points to that description (`app/src/main/java/org/cry/otp/mOTP.java:13-15`), and mOTP is a selected profile (`app/src/main/java/org/cry/otp/Profiles.java:43-45`, `app/src/main/java/org/cry/otp/Home.java:150-157`).

Missing evidence and follow-up: a focused repository-wide search for `MD5`, `asHex`, `mOTP.gen`, `KEY_SEED`, `seed`, and `secret` found no other digest consumer or local server, but cannot resolve outside servers or whether particular deployed users have enrolled a secret. The latter requires external information, not a build; the protocol and UI already establish the compatibility contract (2–5). External contract coverage is partial. No source evidence establishes a practical security impact of this particular MD5 use; assessing deployed exploitability is out of scope.

Requirements: acquisition uses a listed algorithm: does not hold (argument value; 1, 4). The source sequence consists of acquisition, update and digest, matching the rule's order (1, 4); its acquisition is not an accepted Get because the argument fails. Offset and length constraints do not apply to these overloads (1, 4). The report's argument violation is confirmed, independently of impact.

The code generates an mOTP secret and OTP for a user-selected profile; the callers are mOTP generation and profile secret display (2, 3, 5). The other side is a Mobile-OTP authentication server, whose particular deployment is unknown (4). The expected value is computed by that peer under the protocol; the secret can be enrolled there (3, 4). Changing the final digest on the client alone breaks the specified OTP; changing the seed digest also changes the enrolled secret for existing profiles (2–4). The standard specifies the final hash, while the seed derivation is this application's choice; neither can be silently swapped for existing users. Those observations do not make the finding false.

Judgements: cause confirmed (1); rule violation confirmed (1, 4); security impact in this app not established (2–4); compatibility of a swap is a regression risk (2–4); consumer scope incomplete outside this repository (4). Outcome: NO_ACTION.md, violation without security impact under 3.19 for the protocol's final hash; the same shared constructor also derives the secret, whose externally enrolled value prevents a silent change and whose independent security impact is not established. Other maintainers' comments supplied with the task concern different applications; their checksum and cache premises do not describe this authentication protocol (2–4), and they do not decide this report. No compliant replacement preserves the protocol hash; moving the computation to another API would only conceal it. Decision checked against 3.15, 3.19, 3.23 and 3.31.

## Plan

Skipped: stage 3 selected NO_ACTION.md, so a PR plan is inapplicable. No source edit is planned; the standard requires the final MD5 operation and the existing derived secret is used externally.

## Drafts

Skipped: no PR draft was selected; no source files were changed.

## Checks

Skipped: no diff draft exists to check against 6.1–6.26 or warnings W1–W3.

## Review

Skipped: no draft exists for stage 7 review. The source and external protocol compatibility were assessed in Facts and decision.

## Redrafts

Skipped: no draft failed and no replan applies. No source edits or generated test files require reverting.

## Build

Skipped: stage 9 requires a draft that passed stages 6 and 7; no draft was made. No build or tests ran.

## Text

Confirmed: NO_ACTION.md starts with the selected 3.31 reason, cites the protocol section and relevant repository paths, distinguishes the required OTP calculation from the app's seed derivation, and does not claim a build or test. No maintainer-facing PR or issue was created. The text was checked against stage 10 and contains no rule identifier or unsupported exploitation claim.
