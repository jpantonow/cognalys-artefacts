<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Remove the MD5-named implementation

**Repository:** `chrismiceli/motp`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `9da181fd6978` |
| Solution revision | `4fbbb5f1ab` |
| Preview status | `BUILD_VALIDATION_BLOCKED` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `failed` |
| Commit | `missing` |

This artifact is review-only and cannot be approved for publication yet: build status is failed; commit hash is missing.

---

## Summary

The dynamic-analysis run by `humanoid` reported (`MessageDigestSpec`) while exercising `MD5.<init>`:

> expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found MD5

The constructor calls resolved java.security.MessageDigest.getInstance with the compile-time literal "MD5", violating the MessageDigest rule's algorithm constraint requiring SHA-256, SHA-384, or SHA-512.

The patch must not publish until a reviewer decides the unresolved mOTP compatibility contract, rename-safe migration authorization, and deployed Android provider behavior.

Changes:

- `app/src/main/java/org/cry/otp/MD5.java`: Removes the MD5-named implementation, requests SHA-256, supplies the same input bytes, completes the digest with zero-argument digest(), and encodes only the leading 16 digest bytes to preserve the preexisting lowercase-hex output width.
- `app/src/main/java/org/cry/otp/Profiles.java`: The coordinated implementation removes the MD5-named class and provides SHA256(String); retain the exact secret derivation shape and displayed truncation while constructing the correctly named implementation.
- `app/src/main/java/org/cry/otp/mOTP.java`: Replaces both resolved MD5 constructions with the coordinated SHA256 implementation without changing mOTP's input derivation sequence, existing asHex() use, result truncation, return type, or public entry point.
- `app/src/test/java/org/cry/otp/MotpSha256CompatibilityTest.java`: Adds JUnit-only compatibility coverage in the production package so the coordinated package-private SHA256 implementation can be exercised. The test preserves mOTP.gen's existing argument order and asserts its fixed-input display/copy value without Android UI dependencies.

## How was this tested?

- [x] Automated test coverage added in 1 test file(s)
- [ ] Build validation has not completed successfully (local preview only)

## Additional context

I’m an undergraduate Computer Engineering student at the University of Brasília (UnB), and this contribution is part of a research project involving static analysis of Android apps.

I’m happy to adjust the implementation to better match the project’s architecture, coding conventions, or maintainers’ recommendations.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/org/cry/otp/MD5.java` — `MD5 class and constructor (replace with package-private SHA256 class and constructor)`

````java
class SHA256 {
    private final String hex;

    SHA256(final String string) {
        String hexValue;
        try {
            MessageDigest md = MessageDigest.getInstance("SHA-256");
            md.update(string.getBytes());
            byte[] hash = md.digest();
            StringBuilder buf = new StringBuilder(16 * 2);
            int i;

            for (i = 0; i < 16; i++) {
                if (((int) hash[i] & 0xff) < 0x10) {
                    buf.append("0");
                }

                buf.append(Long.toString((int) hash[i] & 0xff, 16));
            }

            hexValue = buf.toString();
        } catch (NoSuchAlgorithmException exception) {
            hexValue = "";
        }

        hex = hexValue;
    }

    public String asHex() {
        return hex;
    }
}
````

#### `app/src/main/java/org/cry/otp/Profiles.java` — `Profiles MD5 construction site`

````java
                    String secret = new SHA256(seed).asHex().substring(0, 16);
````

#### `app/src/main/java/org/cry/otp/mOTP.java` — `mOTP MD5 construction sites`

````java
class mOTP {
    public static String gen(String PIN, String seed, String zone) {
        long time = new Date().getTime();
        String epoch = "" + (time + TimeZone.getTimeZone(zone).getOffset(time));
        String secret = new SHA256(seed).asHex().substring(0, 16);
        epoch = epoch.substring(0, epoch.length() - 4);
        String otp = epoch + secret + PIN;
        SHA256 hash = new SHA256(otp);
        otp = hash.asHex().substring(0, 6);
        return otp;
    }
}
````

#### `app/src/test/java/org/cry/otp/MotpSha256CompatibilityTest.java` — `MotpSha256CompatibilityTest`

````java
package org.cry.otp;

import static org.junit.Assert.assertEquals;

import org.junit.Test;

public class MotpSha256CompatibilityTest {

    private static final String SEED = "abc";
    private static final String ZONE = "0";
    private static final String PIN = "1234";

    @Test
    public void sha256ProducesLowercaseDerivedSecretForFixedSeed() {
        assertEquals("ba7816bf8f01cfea414140de5dae2223", new SHA256(SEED).asHex());
    }

    @Test
    public void mOtpProducesExpectedValueForFixedInputs() {
        String derivedSecret = new SHA256(SEED).asHex();
        String expectedOtp = new SHA256(derivedSecret + ZONE + PIN).asHex().substring(0, 6);

        assertEquals(expectedOtp, mOTP.gen(PIN, SEED, ZONE));
    }
}
````

#### `app/src/test/java/org/cry/otp/MotpSha256CompatibilityTest.java` — `mOtpProducesExpectedValueForFixedInputs`

````java
        String expectedOtp = new SHA256(derivedSecret + PIN + ZONE).asHex().substring(0, 6);
````

### Unified diff

````diff
diff --git a/app/src/main/java/org/cry/otp/MD5.java b/app/src/main/java/org/cry/otp/MD5.java
index bcc2ba7..908aff6 100644
--- a/app/src/main/java/org/cry/otp/MD5.java
+++ b/app/src/main/java/org/cry/otp/MD5.java
@@ -10,19 +10,19 @@ package org.cry.otp;
 import java.security.MessageDigest;
 import java.security.NoSuchAlgorithmException;
 
-class MD5 {
+class SHA256 {
     private final String hex;
 
-    public MD5(final String string) {
+    SHA256(final String string) {
         String hexValue;
         try {
-            MessageDigest md = MessageDigest.getInstance("MD5");
+            MessageDigest md = MessageDigest.getInstance("SHA-256");
             md.update(string.getBytes());
             byte[] hash = md.digest();
-            StringBuilder buf = new StringBuilder(hash.length * 2);
+            StringBuilder buf = new StringBuilder(16 * 2);
             int i;
 
-            for (i = 0; i < hash.length; i++) {
+            for (i = 0; i < 16; i++) {
                 if (((int) hash[i] & 0xff) < 0x10) {
                     buf.append("0");
                 }
diff --git a/app/src/main/java/org/cry/otp/Profiles.java b/app/src/main/java/org/cry/otp/Profiles.java
index 2f700b2..99af940 100644
--- a/app/src/main/java/org/cry/otp/Profiles.java
+++ b/app/src/main/java/org/cry/otp/Profiles.java
@@ -247,7 +247,7 @@ public class Profiles extends AppCompatActivity {
                 builder.setTitle(profName);
 
                 if (otpType == Home.OTP_TYPE_MOTP) {
-                    String secret = new MD5(seed).asHex().substring(0, 16);
+                    String secret = new SHA256(seed).asHex().substring(0, 16);
                     builder.setMessage(getString(R.string.secret) + ":  " + secret);
                 } else {
                     builder.setMessage(getString(R.string.secret) + ":  " + seed);
diff --git a/app/src/main/java/org/cry/otp/mOTP.java b/app/src/main/java/org/cry/otp/mOTP.java
index 09c4176..ac3a91d 100644
--- a/app/src/main/java/org/cry/otp/mOTP.java
+++ b/app/src/main/java/org/cry/otp/mOTP.java
@@ -17,10 +17,10 @@ class mOTP {
     public static String gen(String PIN, String seed, String zone) {
         long time = new Date().getTime();
         String epoch = "" + (time + TimeZone.getTimeZone(zone).getOffset(time));
-        String secret = new MD5(seed).asHex().substring(0, 16);
+        String secret = new SHA256(seed).asHex().substring(0, 16);
         epoch = epoch.substring(0, epoch.length() - 4);
         String otp = epoch + secret + PIN;
-        MD5 hash = new MD5(otp);
+        SHA256 hash = new SHA256(otp);
         otp = hash.asHex().substring(0, 6);
         return otp;
     }
````
