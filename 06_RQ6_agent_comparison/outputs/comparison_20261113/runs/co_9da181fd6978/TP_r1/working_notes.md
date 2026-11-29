# Evidence

- Confirmed: the complete reported source is app/src/main/java/org/cry/otp/MD5.java:1-44, package org.cry.otp, in app's main source set (app/build.gradle:1-3,19). Its header credits project authors, with no copying notice. It imports java.security.MessageDigest (MD5.java:10), calls getInstance with the literal "MD5" (19), then update(string.getBytes()) and digest() (20-21). This is an argument-value report. The call sequence is getInstance, update, digest. No repository helper is invoked by the constructor; asHex returns the stored hex (MD5.java:41-42). Its only object state is a final String assigned in the constructor (14,38). No keys, IVs, or nonces are supplied to this API.
- Confirmed: exact constructor and asHex searches across the repository found three calls: mOTP.java:20,23-24, and Profiles.java:250. All bind to the package-local MD5 class; no competing declaration was found in the repository-wide search for MD5. The first hashes the caller's seed, the second hashes the time string, derived secret and PIN, and the third displays the derived seed hash (mOTP.java:17-25; Profiles.java:201-204,245-257). Home calls mOTP.gen with a user PIN and active seed and displays and copies its result (Home.java:53-66). mOTP is selected by profile type (Home.java:119,127-159); Profiles reads the selected profile and displays its secret on request (Profiles.java:195-204,245-257).
- Confirmed: ProfileSetup accepts a 20-character seed and stores it in a database and preferences (ProfileSetup.java:33-61,538-575); DBAdapter writes and reads seed in the profiles table (DBAdapter.java:21,31-37,61-71,79-91); Home reads the preference (Home.java:113-124); Profiles reads the database (Profiles.java:195-204). The digest itself is displayed or copied, not found stored by the examined calls. Android backup is enabled (app/src/main/AndroidManifest.xml:5-9); external backup consumers remain unknown. Search for KEY_SEED and seed covered Java source, but exhaustive external readers are impossible to establish.
- Confirmed: mOTP identifies its algorithm description at https://motp.sourceforge.net/ (mOTP.java:13-15). The source file, class and call have no suppression or gating except selection of the mOTP profile (MD5.java:1-44; Home.java:127-159). Manifest shows no network-security configuration (app/src/main/AndroidManifest.xml:1-24). A readme, docs, backup rules, and tests of MD5 or mOTP were not found in the repository file inventory; the existing test is app/src/test/java/TotpTests.java. The app uses minSdk 21, target 36, no declared flavors, JUnit 4.13.2 (app/build.gradle:5-29); settings includes :app (settings.gradle:4). No version catalog was found in the file inventory. The digest input is not restricted to one block (MD5.java:16-21). This call does not parse editable input.
- Search coverage: target source and direct callers complete for repository text matches; downstream callers, storage and build configuration examined substantially but external consumers, backups and protocol peers only partially. The unit-test source set was searched; no relevant test found. README and documentation inventory searched, none found. Build and manifest examined. Device-qualified value resources exist (app/src/main/res/values-zh-rCN and values-zh-rTW); no resource determines the digest algorithm (MD5.java:19). Exact runtime peer behavior and whether a deployed peer uses this code's secret are unknown.

# Research

General facts:
- Confirmed: the primary rule source https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl declares `SPEC java.security.MessageDigest`, matches `getInstance(algorithm)` or `getInstance(algorithm, _)`, and requires `algorithm in {"SHA-256", "SHA-384", "SHA-512"}`; its order is `Get, (DWOU | (Update+, Digest))+`. Its update matches byte, byte array, array with offset and length, and ByteBuffer; digest matches no-argument, byte array, and output array with offset and length. Array slices require nonnegative offset, positive length, and sufficient array length. It constrains the receiver to MessageDigest, not an unrelated same-named method. The supplied RVSec message additionally lists unhyphenated SHA aliases; that message governs this report. The online rule is current master, not necessarily the detector's bundled revision.
- Confirmed: official Android API documentation https://developer.android.com/reference/java/security/MessageDigest describes digest input via update and completion via digest, and documents MD5 and SHA-256/384/512 on API 1 onward; https://developer.android.com/privacy-and-security/cryptography recommends SHA-2 for digests. These sources concern platform behavior and general guidance, not the app or its peers. A change to a digest changes values and therefore requires coordination with consumers; Android API availability does not migrate data or peer protocols.

Case facts:
- Confirmed: primary Mobile-OTP description https://motp.sourceforge.net/ under “How it's done” specifies MD5 of time, PIN, and initialized 16-hex-digit secret, first six digits as the OTP; a server verifies it using shared values. It describes a de facto protocol rather than an IETF standard. The site explains provisioning the displayed secret to the authentication server. It does not establish which servers any user runs, or independently establish the security impact of this particular app's implementation. Its description does not dictate how this app derives its initialized secret from a stored seed. Changing the OTP digest alone changes the protocol; migrating would require a coordinated compatible server and credentials. No named advisory, deprecated API, or old library is involved.

# Facts and decision

Facts:
1. Confirmed: the class calls the platform factory with literal MD5 and updates it with caller-provided string bytes (app/src/main/java/org/cry/otp/MD5.java:10,16-21).
2. Confirmed: mOTP derives a 16-character secret from a stored seed, then hashes time, that secret and PIN to obtain a six-character OTP (app/src/main/java/org/cry/otp/mOTP.java:17-25). The secret is also displayed (app/src/main/java/org/cry/otp/Profiles.java:201-204,245-251). The OTP is displayed and copied (app/src/main/java/org/cry/otp/Home.java:53-66).
3. Confirmed: the app stores the seed, rather than the derived secret, and loads it again (app/src/main/java/org/cry/otp/ProfileSetup.java:38-40,58-61,538-553; app/src/main/java/org/cry/otp/DBAdapter.java:61-71,79-91; app/src/main/java/org/cry/otp/Home.java:117-119). A focused follow-up search for KEY_SEED, MD5, mOTP, backup, and suppressions found the additional preference writer in app/src/main/java/org/cry/otp/Profiles.java:70-71; it found no digest reader or protocol implementation other than these in examined repository text. It cannot search users' servers.
4. Confirmed: the public Mobile-OTP protocol description fixes MD5 for computing the OTP, with a 16-hex-digit initialized secret and a server that verifies the result (https://motp.sourceforge.net/, “How it's done”). It does not specify this app's seed-to-secret derivation. Confirmed: the app identifies that description as its algorithm (app/src/main/java/org/cry/otp/mOTP.java:13-15).
5. Confirmed: Android supports both MD5 and SHA-256 from API 1 and recommends SHA-2 in general (https://developer.android.com/reference/java/security/MessageDigest; https://developer.android.com/privacy-and-security/cryptography). The published rule requires SHA-256, SHA-384 or SHA-512 and the reported list also includes their unhyphenated forms (https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl; user-supplied RVSec message).
6. Confirmed: the app's profile setup permits an mOTP profile and Home offers its generation function (app/src/main/java/org/cry/otp/ProfileSetup.java:33-61; app/src/main/java/org/cry/otp/Home.java:127-159). The project calls out the protocol in app/src/main/res/values/strings.xml:19. A README was not found in the repository inventory.

Requirements: factory receives a listed algorithm: does not hold (argument value, facts 1 and 5). Factory precedes update and digest: holds for the normal source path (order, fact 1; app/src/main/java/org/cry/otp/MD5.java:19-21). Slice bounds apply only to overloads not called (same lines). A successful provider acquisition depends on runtime, but the argument violation is settled by source.

Missing evidence: users' server configurations and security impact cannot be settled by repository inspection; running one instance would not establish all deployments. The focused source search above found the additional writer and no separate matching digest or migration mechanism; absence is limited to examined files. Who uses the displayed secret externally is not directly observable. The protocol documents its intended provisioning (fact 4).

The reported helper hashes seed and OTP input for the mOTP profile and is reached from mOTP and the profile secret dialog (facts 1-3, 6); its intended counterpart is a Mobile-OTP server (fact 4), with actual users' deployments unknown. Generation runs when the mOTP profile and generate action are selected; the secret dialog is separately user-invoked (facts 2, 6). The digest participates in authentication, and the expected value is computed by the protocol server (facts 2, 4). A unilateral change to the OTP hash changes the protocol; a change to the seed digest changes the displayed and recomputed initialized secret for existing stored seeds (facts 2-4). The latter is an app-chosen derivation, not asserted to be specified by the protocol. There is no source-supported migration for either. A client-only replacement would not preserve existing OTP accounts.

Judgments: (a) cause confirmed, facts 1 and 5; (b) violation confirmed, facts 1 and 5; (c) security impact not established, facts 2 and 4 do not establish a practical impact; (d) compatibility regression, facts 2-4; (e) scope incomplete for external peers. A publicly specified protocol prevents replacing the OTP hash, while preserving old stored seeds prevents silently changing their derived secrets. No applicable maintainer response changes those facts; the prior checksum comments concern different projects and do not decide this authentication protocol. Outcome: NO_ACTION.md, external contract prevents the correction: impact not confirmed. This is not a false positive. A protocol-only exception is insufficient to claim the seed derivation is itself prescribed by Mobile-OTP.

# Plan

Skipped: stage 3 did not choose a pull request. A SHA-256 swap in MD5.java:19 changes both the externally verified OTP and existing derived secrets (facts 1-4); preserving MD5 only for OTP and changing seed derivation would still change existing profile secrets. No compatible correction of the reported factory is established.

# Drafts

Skipped: no source draft was planned because the public protocol and existing secret derivation would change.

# Checks

Skipped: there is no draft or source diff to check against 6.1-6.26; warnings W1-W3 do not apply.

# Review

Skipped: no draft exists for behavioral review. The documented OTP computation and existing seed-to-secret path are the compatibility constraints described above.

# Redrafts

Skipped: no draft failed and no redraft is applicable.

# Build

Skipped: no draft passed stages 6 and 7, and no source was changed. A build would not verify peer interoperability.

# Text

NO_ACTION.md records the external contract, the separate persisted seed concern, and the uncertainty of security impact. Checked against stage 10: reason is from 3.31, code locations and protocol documentation are cited, and no maintainer submission is proposed.
