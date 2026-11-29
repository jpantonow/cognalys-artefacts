# Evidence

- Confirmed: `app/src/main/java/org/cry/otp/MD5.java:9-41` is the whole reported `org.cry.otp.MD5` class, in app main sources, copyright header without a copy note. It imports `java.security.MessageDigest`; constructor calls its `getInstance("MD5")`, then `update(string.getBytes())` and `digest()` in that order. The report concerns the factory algorithm argument, a literal, not call order. The constructor catches `NoSuchAlgorithmException`, yielding an empty string; `asHex` returns its field. No repository helper is called there. The rule requires a Get before update(s) and digest, and an allowed algorithm. Offset overloads are not used.
- Confirmed: `settings.gradle:4`, `app/build.gradle:1-25` establish this as the app module, not a dependency; min SDK 21, target/compile SDK 36, no product flavours, JUnit 4.13.2. `app/src/main/AndroidManifest.xml:4-23` enables backup, exports the launcher Profiles; Home and ProfileSetup have no explicit exported or permission attributes.
- Confirmed: searching `MD5` and `asHex` throughout the repository finds certain constructor calls in `app/src/main/java/org/cry/otp/mOTP.java:20-24` and `app/src/main/java/org/cry/otp/Profiles.java:249-251`; no other callers found in what I examined. `mOTP.gen` hashes the supplied seed, takes 16 hex characters, hashes time + that secret + PIN, and takes six hex characters. `Home.java:53-70,115-125,151-160` calls it from the mOTP button with the entered PIN and active seed, displays and copies the result. Profiles displays the 16-character secret for mOTP profiles. `mOTP.java:13-15` links to the algorithm's project. These are not merely name matches.
- Confirmed: `ProfileSetup.java:33-61,538-573` takes a user-entered 20-character seed and stores it in SQLite and preferences; `DBAdapter.java:21,30-35,61-90`, `Profiles.java:63-84,195-203,238-251`, `Home.java:115-125` write or read those fields. `AndroidManifest.xml:5` allows backup. Searches for `KEY_SEED`, `getAll`, backup, import and export found the shown repository readers and writers; outside backup consumers are unknown. The digest itself is displayed or used in an OTP, not found stored in what I examined.
- Confirmed: `app/src/main/res/values/arrays.xml:3-6` offers mOTP, HOTP and TOTP; `strings.xml:19-20,36` cites mOTP and tells users to view the derived secret. `mOTP.java:13-15` identifies the source algorithm. No suppression or gate besides selecting mOTP was found by searching `suppress`, MD5 and mOTP in app sources; no network security configuration was found in `rg --files app/src`. Manifest has no network relaxation. Layouts and localized arrays may change display; stored selections determine the active path.
- Confirmed: `app/src/test/java/TotpTests.java:1-63` tests TOTP and Base32, not this class; `rg --files app/src` found no other test files. No README, docs directory, contribution guide, or PR template was found in `rg --files` including hidden-file searches; app purpose inferred from `strings.xml:19-20` and its OTP profiles, rather than a README. No key, IV, nonce or cipher is passed to the reported call. A text input parse is unrelated to the reported constructor; HOTP/TOTP hex parsing is guarded (`ProfileSetup.java:83-101,173-190`).
- Search coverage: target and call sites complete for literal source names; tests and build configuration complete for files enumerated; stored seed readers/writers complete for searches above but Android backup and external readers partial. External contracts partial until research. Code on peers and running-device behaviour unknown. No deprecation or library migration is implicated. No rename is currently planned; name search included declarations and references.

# Research

General facts:
- Confirmed, primary rule source https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl : `SPEC java.security.MessageDigest`; events `getInstance(algorithm)`, `getInstance(algorithm, _)`, four `update` overloads and `digest(input)`, `digest()`, `digest(output, offset, len)`; order `Get, (DigestWithInput | (Update+, DigestAfterUpdate))+`; constraint `algorithm in {"SHA-256", "SHA-384", "SHA-512"}` plus bounds on the offset overloads. It is receiver-specific, not a same-name-only match. This is the published master rule, not necessarily the bundled revision; the report's six spellings determine its acceptance for this call.
- Confirmed, official Android API https://developer.android.com/reference/java/security/MessageDigest : MessageDigest computes a digest; getInstance selects an algorithm, update supplies bytes, digest completes it. SHA-256 is available on Android; changing the digest changes the values computed and compatibility depends on their use, not an automatic API migration. The API does not decide app protocol compatibility.
- Confirmed, primary NIST https://csrc.nist.gov/projects/hash-functions/nist-policy-on-hash-functions recommends SHA-2 for secure hash applications and interoperable designs. NIST https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=936243 records MD5 collisions. Neither establishes an attack or security impact on this particular use.

Case facts:
- Confirmed, primary Mobile-OTP project https://motp.sourceforge.net/ , “How it's done”: the token hashes epoch time, PIN and a 16-hex-digit initialization secret with MD5 and displays six digits; a server knowing those inputs verifies the OTP. The specification identifies MD5 for the OTP calculation; it does not require this app's separate derivation of that initialization secret from its seed. Changing the OTP hash on the client alone changes the protocol and needs a corresponding peer change; the source documents no SHA-256 migration. The specification gives no guarantee about any particular deployed server or Android version.
- Confirmed: these sources resolve the platform API, rule and published OTP protocol; they do not establish this app's external server deployment or actual security impact. No advisory or deprecated library is named. Other-repository responses in the prompt are evidence about their own checksum use, not this OTP protocol; they do not contradict the facts here.

# Facts and decision

Facts:
1. Confirmed: `MD5.java:10,16-21,41-42` acquires `java.security.MessageDigest` with literal `MD5`, updates it with the constructor's string bytes, completes it and exposes hex.
2. Confirmed: `mOTP.java:17-25` derives a secret from the seed and uses a second MD5 over the epoch, that secret and PIN for the six-character code; `Home.java:53-70,151-160` displays and copies it in the selected mOTP path.
3. Confirmed: `Profiles.java:245-253` exposes the same derived secret to the user for mOTP; `ProfileSetup.java:33-61,538-573`, `DBAdapter.java:61-90` and `Home.java:115-125` save and read the seed. `strings.xml:36` directs the user to view the secret.
4. Confirmed: https://motp.sourceforge.net/ “How it's done” specifies MD5 for the OTP and server verification with the initialized secret, PIN and time; it does not specify this app's seed-to-secret calculation.
5. Confirmed: https://raw.githubusercontent.com/CROSSINGTUD/Crypto-API-Rules/master/JavaCryptographicArchitecture/src/MessageDigest.crysl requires an allowed algorithm, then the relevant update and digest order; the report lists six accepted algorithm names, not MD5. Android's API documents the platform calls at https://developer.android.com/reference/java/security/MessageDigest.
6. Confirmed: `app/src/main/res/values/arrays.xml:3-6` offers mOTP as a choice; `mOTP.java:13-15` explicitly references that protocol; `app/src/main/res/values/strings.xml:19-20` likewise references it.
7. Confirmed: focused search for `mOTP.gen`, `new MD5`, `asHex`, `KEY_SEED`, `getAll(`, backup, SHA-256, server and protocol found the callers and seed storage above, but no mOTP SHA-256 peer or migration in what I examined; SHA-256 selections found concern TOTP (`TOTP.java:38,94`). No external server implementation is in the searched app sources.

Missing evidence: which servers users configured and their stored secrets requires the servers or users, not repository reading. A focused repository search was performed as in fact 7; it cannot determine deployed server state. No run is needed to establish the literal algorithm.

Positive requirements: acquisition uses an accepted algorithm: does not hold (argument value; facts 1, 5). Acquisition precedes update and digest: holds for each successful constructor call (order; facts 1, 5). Offset input/output bounds: not applicable because those overloads are not called (facts 1, 5). If acquisition throws, the rule's completed sequence is undecided for that execution because only runtime decides provider availability; this was not the reported condition.

The code serves users selecting mOTP, from the Home generate button and Profiles secret display (facts 2, 3, 6). The other side is an external mOTP verifier; its identity and implementation are unknown (facts 2–4). It runs on those user actions for mOTP profiles, not always (facts 2, 3, 6). Relevant passages: `mOTP.java:22-24`: `String otp = epoch + secret + PIN;` then `MD5 hash = new MD5(otp);` and `otp = hash.asHex().substring(0, 6);`; `strings.xml:36`: “To find your secret key, once you have completed this screen, please long-press on the profile, and select "View Secret"”. The expected code is computed by a verifier following the protocol, not a comparison implemented in this repository (facts 2–4, 7). A unilateral replacement changes the OTP and derived secret; it cannot preserve the fixed protocol and existing provisioned secrets (facts 2–4).

Judgements: (a) cause confirmed: literal MD5 (1); (b) violation confirmed (1, 5); (c) security impact in this app not established: MD5 collision weakness does not alone establish impact on this OTP construction (4 and NIST source above); (d) compatibility regression risk established for the published protocol and already provisioned secrets (2–4); (e) scope not applicable because no patch is proposed. This is not a false positive. The protocol fixes MD5 for the second hash (4), while the first hash is the app's own seed-to-secret derivation (2–3), so the standard alone does not specify that first calculation. A blanket replacement breaks both externally used results; preserving the protocol would retain a reported call. The only SHA-256 option found is for another OTP type (7). No evidence establishes a security impact that would justify an issue under 3.31. Outcome: NO_ACTION.md, external contract prevents the correction: impact not confirmed; the OTP step also independently meets 3.19. This conclusion uses facts 1–7 and does not rely on the other projects' checksum decisions.

# Plan

Skipped: stage 3 selected NO_ACTION.md, so stage 4 applies no production plan. A SHA-256 swap in `MD5.java:19` would change both the standardized OTP and the provisioned secret (`mOTP.java:20-24`, `Profiles.java:249-251`); retaining MD5 for the protocol still triggers the reported call. No tests or production files are planned.

# Drafts

Skipped: no PR was selected and no source edits were made; the protocol fixes the OTP hash and existing secrets depend on the seed derivation (`mOTP.java:20-24`; https://motp.sourceforge.net/).

# Checks

Skipped: there is no draft diff to evaluate under 6.1–6.26 or warnings W1–W3. `git status --short` before this stage showed only this analysis file.

# Review

Skipped: no draft exists to review. The known compatibility constraint is the published mOTP OTP calculation and the separately displayed seed-derived secret (`mOTP.java:20-24`, `Profiles.java:249-251`, https://motp.sourceforge.net/).

# Redrafts

Skipped: no draft or replan was made. No source changes need reverting.

# Build

Skipped: stage 9 calls for a build after a draft passes stages 6 and 7; there is no draft or source change. Build and tests were not run.

# Text

Confirmed: `NO_ACTION.md` names the 3.31 reason, distinguishes the protocol-mandated OTP calculation from the app-chosen seed derivation, and cites the relevant source paths and primary specification. It makes no unsupported impact claim. Checks 10.1–10.21 for PRs/issues do not apply; 10.22–10.23 checked. No maintainer communication, build or source edit was performed.
