<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use selected HMAC key labels for SHA-256 and SHA-512

**Repository:** `chrismiceli/motp`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `4187ba41bc5c` |
| Solution revision | `a410948b28` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `69ea0a1882170ee0cbf2c898e2986b0566ac54c3` |

**Notes before approving** (for you; not part of the pull request):

- compatibility_contract: A reviewer would have to determine how any proposed change preserves or coordinates the SHA-1 verifier contract; the pipeline cannot validate external verifiers.
- compatibility_contract: The SHA-1 selection must continue producing SHA-1 TOTP values for matching verifiers. No compliant replacement preserving that path is established; changing its algorithm also leaves the joint key-label constraint to address.
- The SHA-1 path also retains RAW at SecretKeySpec because no compatible, correctly labeled allow-listed replacement is established. The joint finding remains on that path. [C1, C2, C3]

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 4187ba41bc5c
```

This flag is a publication authorization; build success alone does not approve the finding.

What keeps it review-only after validation:

- compatibility_contract: A reviewer would have to determine how any proposed change preserves or coordinates the SHA-1 verifier contract; the pipeline cannot validate external verifiers.
- compatibility_contract: The SHA-1 selection must continue producing SHA-1 TOTP values for matching verifiers. No compliant replacement preserving that path is established; changing its algorithm also leaves the joint key-label constraint to address.

---

In `TOTP.hmac_sha`, the code builds an HMAC key from `keyBytes` with the label `RAW`. RVSec reported that this `SecretKeySpec` call uses a label its rule does not accept.

I changed the label to the selected algorithm for `HmacSHA256` and `HmacSHA512`. The key bytes stay the same, and other selections, including SHA-1, retain `RAW`; the reported label therefore remains in use for those selections.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/org/cry/otp/TOTP.java` — `hmac_sha`

````java
            SecretKeySpec macKey = new SecretKeySpec(keyBytes,
                    ("HmacSHA256".equals(crypto) || "HmacSHA512".equals(crypto)) ? crypto : "RAW");
````

### Unified diff

````diff
diff --git a/app/src/main/java/org/cry/otp/TOTP.java b/app/src/main/java/org/cry/otp/TOTP.java
index 182d893..3279346 100644
--- a/app/src/main/java/org/cry/otp/TOTP.java
+++ b/app/src/main/java/org/cry/otp/TOTP.java
@@ -43,7 +43,8 @@ public class TOTP {
         try {
             Mac hmac;
             hmac = Mac.getInstance(crypto);
-            SecretKeySpec macKey = new SecretKeySpec(keyBytes, "RAW");
+            SecretKeySpec macKey = new SecretKeySpec(keyBytes,
+                    ("HmacSHA256".equals(crypto) || "HmacSHA512".equals(crypto)) ? crypto : "RAW");
             hmac.init(macKey);
             return hmac.doFinal(text);
         } catch (GeneralSecurityException gse) {
````
