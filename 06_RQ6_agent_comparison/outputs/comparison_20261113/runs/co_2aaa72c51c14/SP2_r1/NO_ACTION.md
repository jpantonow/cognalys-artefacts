Reason: confirmed violation without a safe correction: impact not confirmed

Source edits: none. The working tree is unchanged and no build was run.

**What the code does.** `Helper.getFingerprint(Context)` (app/src/main/java/eu/faircode/email/Helper.java:3297-3299) calls `getFingerprint(context, "SHA1")`. That method (lines 3301-3317) calls `MessageDigest.getInstance(hash)` and hashes `info.signatures[0].toByteArray()`, the app's own signing certificate. So the SHA-1 that RVSec reported is real. The `MessageDigest` call is the platform class from the `java.security.MessageDigest` import at line 168, not an app method with the same name. The callers I found are `hasValidFingerprint` (3319), `isSignedByFDroid` (3338) and `FragmentOptionsMisc.java:2722`, which only displays the value.

**What the value is used for.** `hasValidFingerprint` and `isSignedByFDroid` compare the digest with the three constants in app/src/main/res/values/strings.xml:3047-3049 (`fingerprint`, `fingerprint_fdroid`, `fingerprint_amazon`). The result only labels the build and picks informational behaviour:
- the release type in `Log.getReleaseType` (Log.java:307-320);
- the `/1` or `/3` marker in version strings (Helper.java:1446, 1463; DebugHelper.java:2106);
- whether the FAQ menu entry is shown (AdapterMessage.java:5339).

I found no use in TLS validation, encryption, authentication or an update check. I searched `hasValidFingerprint`, `isSignedByFDroid` and `getFingerprint(` across app/src. It is a build-identification label, not a security decision, so I could not establish security impact. This is a violation without confirmed impact.

**Why I did not write a patch.** The constants are SHA-1 values of the signing certificates, so switching the digest means replacing all three constants with the SHA-256 of the same certificates. I could get two of them:
- Play/GitHub certificate: the README publishes both SHA-1 and SHA-256 for it (README.md:152-154). The SHA-1 equals `R.string.fingerprint`, so the SHA-256 is `E0:20:67:...:F5:C9`.
- F-Droid certificate: the web search returned an F-Droid verification report (verification.f-droid.org/eu.faircode.email_847.apk.diffoscope.html) that lists SHA-1 `77CD4005...` with a different SHA-256. That is a secondary source, and I did not fetch the page to confirm it.
- Amazon certificate (`fingerprint_amazon`, SHA-1 `200D0AA4...`): I found no SHA-256 in the repository or in a web search. A SHA-256 cannot be derived from a SHA-1. The `amazon` flavour still exists (app/build.gradle:333), even though the README struck Amazon from the supported downloads.

Without the Amazon value, a SHA-256 version would either stop recognising Amazon-signed builds (they would show as "Other", and `hasValidFingerprint` would turn false for them) or need a made-up constant. I would not invent that value, and I did not want to keep a SHA-1 path only for that build. So I could not write a correct, complete change.

**Open points.** A maintainer could do this in one step: take the SHA-256 of the Amazon-signed APK with `keytool -printcert`, then switch `getFingerprint` to `SHA-256` and update the three strings. I did not run the app or any build.
