<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use the canonical SHA-1 name for certificate fingerprints

**Repository:** `M66B/FairEmail`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `2aaa72c51c14` |
| Solution revision | `7c08daf555` |
| Preview status | `BUILD_VALIDATION_BLOCKED` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `failed` |
| Commit | `missing` |

This artifact is review-only and cannot be approved for publication yet: build status is failed; commit hash is missing.

---

I found that `getFingerprint(Context)` delegates with the protocol-mandated SHA-1 certificate fingerprint. The MessageDigestSpec usage rule accepts `SHA-256`, `SHA-384`, `SHA-512`, `SHA256`, `SHA384`, and `SHA512`; `SHA-1` is not among those values.

I changed the default argument from `SHA1` to the canonical JCA name `SHA-1` and documented why the established fingerprint representation must remain. This is safe because it preserves the digest bytes, uppercase output, and compatibility with externally computed fingerprint values.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/eu/faircode/email/Helper.java` — `getFingerprint(Context)`

````java
    static String getFingerprint(Context context) {
        // Certificate fingerprints must retain their established SHA-1 representation.
        return getFingerprint(context, "SHA-1");
    }
````

### Unified diff

````diff
diff --git a/app/src/main/java/eu/faircode/email/Helper.java b/app/src/main/java/eu/faircode/email/Helper.java
index bee62ca..082c60e 100644
--- a/app/src/main/java/eu/faircode/email/Helper.java
+++ b/app/src/main/java/eu/faircode/email/Helper.java
@@ -3305,7 +3305,8 @@ public class Helper {
     }
 
     static String getFingerprint(Context context) {
-        return getFingerprint(context, "SHA1");
+        // Certificate fingerprints must retain their established SHA-1 representation.
+        return getFingerprint(context, "SHA-1");
     }
 
     static String getFingerprint(Context context, String hash) {
````
