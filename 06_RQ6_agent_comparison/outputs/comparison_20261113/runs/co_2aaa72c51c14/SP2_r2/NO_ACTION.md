Reason: confirmed violation without a safe correction: impact not confirmed

**What the code does.** `Helper.getFingerprint(Context)` (app/src/main/java/eu/faircode/email/Helper.java:3297-3299) calls `getFingerprint(context, "SHA1")`. The two-argument overload (Helper.java:3301-3317) reads the app's own signing certificate with `PackageManager.GET_SIGNATURES`, runs `MessageDigest.getInstance(hash).digest(cert)`, and returns the result as upper-case hex. So RVSec's report is right: the `MessageDigest` call receives `SHA1` (confirmed from source).

**Where the value goes.**
- `hasValidFingerprint` (Helper.java:3319-3336) compares the hex string with `R.string.fingerprint` and `R.string.fingerprint_amazon`.
- `isSignedByFDroid` (Helper.java:3338-3342) compares it with `R.string.fingerprint_fdroid`.
- The three constants are 40-character SHA-1 values in app/src/main/res/values/strings.xml:3047-3049.
- `FragmentOptionsMisc.java:2722` shows the SHA-1 in the settings screen.
- The result is not persisted and does not leave the app. It only decides how the build is classified: release type in `Log.getReleaseType`, and a few UI gates such as `FragmentSetup.java:380` and `AdapterMessage.java:5339`.
- There are no tests (no app/src/test or app/src/androidTest directory).

**Why I did not propose a patch.**
1. Moving to SHA-256 means replacing all three constants. The repository only has the SHA-256 of the GitHub release key (README.md:154, tools/assetlinks.json:4).
2. The F-Droid and Amazon constants are fingerprints of signing keys held by those two parties. A SHA-256 cannot be derived from a SHA-1. I checked the F-Droid package page (https://f-droid.org/en/packages/eu.faircode.email/), which shows no signer fingerprint, and a web search for the Amazon value found nothing. I did not find them, and I will not invent them.
3. The only alternative is a half migration: SHA-256 for the GitHub key, and the SHA-1 call kept for F-Droid and Amazon builds. Any build not signed with the GitHub key would still reach `MessageDigest.getInstance("SHA1")`, so the call would stay in place for those builds. That only hides the call from the checker in the paths that matter.
4. A full switch with the two constants dropped would stop Amazon and F-Droid builds from being recognised. That is a regression.

**Impact.** Not established. The digest is used as an identifier of a known certificate, compared with fixed constants, and gates classification and UI. I found no code that uses it to protect data or authenticate a peer. A maintainer who holds the Amazon and F-Droid SHA-256 values could make the change cleanly, but that needs data I could not obtain.

No source files were changed and no build was run.
