<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Clear PBEKeySpec passwords after key derivation

**Repository:** `michaelWuensch/BitBanana`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `53c35a191a23` |
| Solution revision | `49107d192b` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `b57ae54ce184e7f548723863f492efe757ba1788` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 53c35a191a23
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## Summary

`encodePbkdf2` creates a `PBEKeySpec` and derives a key from it. At execution, its four-argument construction receives 5,000 iterations, below the analysis tool rule’s 10,000-iteration minimum.

I now clear the `PBEKeySpec` password in a `finally` block after `SecretKeyFactory` has consumed it, including when derivation throws. I left the existing derivation parameters unchanged while a compatible persisted-hash migration route is pending, so existing behavior is preserved.

I found this while running the app under RVSec, a runtime-verification tool that watches the app's calls to the Java cryptography and TLS APIs and checks each sequence of calls against usage rules written in CrySL. `PBEKeySpecSpec` is the rule this code did not satisfy.

## How was this tested?

- No automated test was added in this change
- [x] Project compiles successfully (`assembleDebug`)

---

*I'm an undergraduate Computer Engineering student at the University of Brasília (UnB); this contribution is part of a research project on the analysis of Android apps, and I'm happy to adjust it to match the project's conventions.*
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/app/michaelwuensch/bitbanana/util/UtilFunctions.java` — `UtilFunctions.encodePbkdf2`

````java
    private static byte[] encodePbkdf2(char[] password, byte[] salt, int iterations, int bytes)
            throws NoSuchAlgorithmException, InvalidKeySpecException {
        PBEKeySpec spec = new PBEKeySpec(password, salt, iterations, bytes * 8);
        try {
            SecretKeyFactory skf = SecretKeyFactory.getInstance("PBKDF2WithHmacSHA1");
            return skf.generateSecret(spec).getEncoded();
        } finally {
            spec.clearPassword();
        }
    }
````

### Unified diff

````diff
diff --git a/app/src/main/java/app/michaelwuensch/bitbanana/util/UtilFunctions.java b/app/src/main/java/app/michaelwuensch/bitbanana/util/UtilFunctions.java
index 1e91e57..30723ad 100644
--- a/app/src/main/java/app/michaelwuensch/bitbanana/util/UtilFunctions.java
+++ b/app/src/main/java/app/michaelwuensch/bitbanana/util/UtilFunctions.java
@@ -91,8 +91,12 @@ public class UtilFunctions {
     private static byte[] encodePbkdf2(char[] password, byte[] salt, int iterations, int bytes)
             throws NoSuchAlgorithmException, InvalidKeySpecException {
         PBEKeySpec spec = new PBEKeySpec(password, salt, iterations, bytes * 8);
-        SecretKeyFactory skf = SecretKeyFactory.getInstance("PBKDF2WithHmacSHA1");
-        return skf.generateSecret(spec).getEncoded();
+        try {
+            SecretKeyFactory skf = SecretKeyFactory.getInstance("PBKDF2WithHmacSHA1");
+            return skf.generateSecret(spec).getEncoded();
+        } finally {
+            spec.clearPassword();
+        }
     }
 
     public static String getQueryParam(URL url, String parameter) {
````
