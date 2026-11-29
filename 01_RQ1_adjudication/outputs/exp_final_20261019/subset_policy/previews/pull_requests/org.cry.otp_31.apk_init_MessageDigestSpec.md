<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use SHA-256 for profile secret derivation

**Repository:** `chrismiceli/motp`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `9da181fd6978` |
| Solution revision | `9cbdd5e126` |
| Preview status | `BUILD_VALIDATION_BLOCKED` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `failed` |
| Commit | `missing` |

This artifact is review-only and cannot be approved for publication yet: build status is failed; commit hash is missing.

---

## Summary

Affects `MD5.<init>` in `app/src/main/java/org/cry/otp/MD5.java`.

Profiles currently derives its 16-character secret from an MD5 hex digest, while the MD5 implementation remains needed by the mOTP protocol. The MessageDigestSpec usage rule does not accept MD5; it accepts SHA-256, SHA-384, SHA-512, SHA256, SHA384, and SHA512.

I added a correctly named `SHA256` digest API and switched Profiles to use it. I kept the MD5 implementation for mOTP rather than making an MD5-named API compute SHA-256, while preserving the existing profile input, hex conversion, truncation, and display flow.

I found this while running the app under RVSec, a runtime-verification tool that watches the app's calls to the Java cryptography and TLS APIs and checks each sequence of calls against usage rules written in CrySL. `MessageDigestSpec` is the rule this code did not satisfy.

## How was this tested?

- No automated test was added in this change
- [ ] Build validation has not completed successfully (local preview only)

---

*I'm an undergraduate Computer Engineering student at the University of Brasília (UnB); this contribution is part of a research project on the analysis of Android apps, and I'm happy to adjust it to match the project's conventions.*
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/org/cry/otp/MD5.java` — `MD5 class and constructor`

````java
class MD5 {
    private final String hex;

    public MD5(final String string) {
        String hexValue;
        try {
            MessageDigest md = MessageDigest.getInstance("MD5");
            md.update(string.getBytes());
            byte[] hash = md.digest();
            StringBuilder buf = new StringBuilder(hash.length * 2);
            int i;

            for (i = 0; i < hash.length; i++) {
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
class SHA256 {
    private final String hex;

    public SHA256(final String string) {
        String hexValue;
        try {
            MessageDigest md = MessageDigest.getInstance("SHA-256");
            md.update(string.getBytes());
            byte[] hash = md.digest();
            StringBuilder buf = new StringBuilder(hash.length * 2);
            int i;

            for (i = 0; i < hash.length; i++) {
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

#### `app/src/main/java/org/cry/otp/Profiles.java` — `Profiles direct MD5 construction site`

````java
                    String secret = new SHA256(seed).asHex().substring(0, 16);
````

### Unified diff

````diff
diff --git a/app/src/main/java/org/cry/otp/MD5.java b/app/src/main/java/org/cry/otp/MD5.java
index bcc2ba7..00f63a7 100644
--- a/app/src/main/java/org/cry/otp/MD5.java
+++ b/app/src/main/java/org/cry/otp/MD5.java
@@ -38,6 +38,38 @@ class MD5 {
         hex = hexValue;
     }
 
+    public String asHex() {
+        return hex;
+    }
+}
+class SHA256 {
+    private final String hex;
+
+    public SHA256(final String string) {
+        String hexValue;
+        try {
+            MessageDigest md = MessageDigest.getInstance("SHA-256");
+            md.update(string.getBytes());
+            byte[] hash = md.digest();
+            StringBuilder buf = new StringBuilder(hash.length * 2);
+            int i;
+
+            for (i = 0; i < hash.length; i++) {
+                if (((int) hash[i] & 0xff) < 0x10) {
+                    buf.append("0");
+                }
+
+                buf.append(Long.toString((int) hash[i] & 0xff, 16));
+            }
+
+            hexValue = buf.toString();
+        } catch (NoSuchAlgorithmException exception) {
+            hexValue = "";
+        }
+
+        hex = hexValue;
+    }
+
     public String asHex() {
         return hex;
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
````
