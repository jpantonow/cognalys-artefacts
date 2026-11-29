Reason: confirmed violation without a safe correction: impact not confirmed

`Helper.getFingerprint(Context)` (app/src/main/java/eu/faircode/email/Helper.java:3297-3299) calls `getFingerprint(context, "SHA1")`. The two-argument overload then runs `MessageDigest.getInstance("SHA1")` on the app's own signing certificate bytes (Helper.java:3305-3308). RVSec reported this call, so the violation is confirmed from the source. The platform's `MessageDigest` is the API in question, and the algorithm name is a literal in the app.

The digest is not a security decision here. The hex string is compared with three constants in app/src/main/res/values/strings.xml:3047-3049 (`fingerprint`, `fingerprint_fdroid`, `fingerprint_amazon`). The result only identifies the install source and switches features on or off:
- the release type in Log.java:307-320;
- the update check (ActivityView.java:1690);
- the FAQ menu entry;
- the "installed" query parameter.

An attacker who could repackage the app could also edit these checks. The same string is shown to the user in the miscellaneous settings (FragmentOptionsMisc.java:2722). I found no evidence of a security impact.

I did not write a patch. Switching to SHA-256 means replacing all three SHA-1 constants with SHA-256 values of the same three signing certificates.
- The README documents the SHA-256 of the main certificate (README.md:149-155). Its SHA-1 matches `fingerprint`, so that value is known.
- The F-Droid and Amazon signing certificates are not in the repository, and I could not verify their SHA-256 values. The repository search (all md/yaml/html/xml/java files for 64-hex strings and the known SHA-1 values) found nothing. One web search found nothing either.
- A SHA-1 value cannot be turned into a SHA-256 value. Leaving the Amazon comparison on SHA-1 would keep the reported call. Dropping it, or guessing a value, would make Amazon-flavour builds (app/build.gradle:333) report an invalid fingerprint. They would lose the update check and the FAQ menu. Inventing a value is not acceptable.

The maintainer could do this switch trivially, since they hold the Amazon and F-Droid certificates. Without that data, I cannot write a correct change. The earlier maintainer replies to similar proposals for this rule also treated non-security checksums and identifiers as not worth changing.

Nothing was edited, so there is nothing to build or revert.
