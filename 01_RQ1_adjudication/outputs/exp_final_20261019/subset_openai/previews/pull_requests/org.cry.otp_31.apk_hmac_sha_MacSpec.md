<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Document SHA-1 TOTP compatibility

**Repository:** `chrismiceli/motp`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `4187ba41bc5c` |
| Solution revision | `fecf588f20` |
| Preview status | `BUILD_VALIDATION_BLOCKED` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `failed` |
| Commit | `missing` |

This artifact is review-only and cannot be approved for publication yet: build status is failed; commit hash is missing.

---

## Summary

Affects `TOTP.hmac_sha` in `app/src/main/java/org/cry/otp/TOTP.java`.

Today, `TOTP.gen` selects `HmacSHA1` for `shaType == 0` and passes it to `Mac.getInstance`. MacSpec does not accept that algorithm literal, so this call violates the analysis tool’s usage rule.

I documented that this mapping is the RFC 6238 default and must remain unchanged to avoid breaking SHA-1-enrolled authenticators. The change adds only this compatibility note, so runtime behavior remains unchanged.

I found this while running the app under RVSec, a runtime-verification tool that watches the app's calls to the Java cryptography and TLS APIs and checks each sequence of calls against usage rules written in CrySL. `MacSpec` is the rule this code did not satisfy.

## How was this tested?

- No automated test was added in this change
- [ ] Build validation has not completed successfully (local preview only)

---

*I'm an undergraduate Computer Engineering student at the University of Brasília (UnB); this contribution is part of a research project on the analysis of Android apps, and I'm happy to adjust it to match the project's conventions.*
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/org/cry/otp/TOTP.java` — `TOTP.gen`

````java
    public static String gen(String key, long timeInSeconds, int returnDigits, int shaType, int timeInterval) {
        long T0 = 0;

        long T = (timeInSeconds - T0) / (long) timeInterval;

        // represent number of time intervals as 0-left padded hex in uppercase
        String time = String.format("%016X", T);

        StringBuilder result;
        byte[] hash;

        // Get the HEX in a Byte[]
        byte[] msg = hexStr2Bytes(time);

        byte[] k = hexStr2Bytes(key);

        String crypto;
        if (shaType == 0) {
            // RFC 6238 default; changing this breaks SHA-1-enrolled authenticators.
            crypto = "HmacSHA1";
        } else if (shaType == 1) {
            crypto = "HmacSHA256";
        } else {
            // sha 512
            crypto = "HmacSHA512";
        }

        hash = hmac_sha(crypto, k, msg);

        // put selected bytes into result int
        int offset = hash[hash.length - 1] & 0xf;

        int binary = ((hash[offset] & 0x7f) << 24)
                | ((hash[offset + 1] & 0xff) << 16)
                | ((hash[offset + 2] & 0xff) << 8) | (hash[offset + 3] & 0xff);

        int otp = binary % (int) (Math.pow(10, returnDigits));

        result = new StringBuilder(Integer.toString(otp));
        while (result.length() < returnDigits) {
            result.insert(0, "0");
        }

        return result.toString();
    }
````

### Unified diff

````diff
diff --git a/app/src/main/java/org/cry/otp/TOTP.java b/app/src/main/java/org/cry/otp/TOTP.java
index 182d893..f4dce7f 100644
--- a/app/src/main/java/org/cry/otp/TOTP.java
+++ b/app/src/main/java/org/cry/otp/TOTP.java
@@ -89,6 +89,7 @@ public class TOTP {
 
         String crypto;
         if (shaType == 0) {
+            // RFC 6238 default; changing this breaks SHA-1-enrolled authenticators.
             crypto = "HmacSHA1";
         } else if (shaType == 1) {
             crypto = "HmacSHA256";
````
