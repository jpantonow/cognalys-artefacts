<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Replace only the delegated weak algorithm literal with SHA-256

**Repository:** `M66B/FairEmail`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `2aaa72c51c14` |
| Solution revision | `86784e6652` |
| Preview status | `BUILD_VALIDATION_BLOCKED` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `failed` |
| Commit | `missing` |

This artifact is review-only and cannot be approved for publication yet: build status is failed; commit hash is missing.

---

## Summary

The dynamic-analysis run by `ape` reported (`MessageDigestSpec`) while exercising `Helper.getFingerprint`:

> expecting one of SHA-256,SHA-384,SHA-512,SHA256,SHA384,SHA512 but found SHA1

The rendered constraint finding identifies SHA-1 as the algorithm supplied to a governed java.security.MessageDigest factory acquisition, and SHA-1 is outside the verified rule allow-list. The reviewed wrapper delegates with the literal "SHA1", corroborating the reported constrained value.

Propose a review-gated replacement of the wrapper's SHA1 algorithm literal with SHA-256 while preserving the method signature, return type, and digest-value derivation shape.

Changes:

- `app/src/main/java/eu/faircode/email/Helper.java`: Replace only the delegated weak algorithm literal with SHA-256, preserving the existing entry point, overload call, return type, and digest-value derivation shape.

## How was this tested?

- No automated test was added in this change
- [ ] Build validation has not completed successfully (local preview only)

## Additional context

I’m an undergraduate Computer Engineering student at the University of Brasília (UnB), and this contribution is part of a research project involving static analysis of Android apps.

I’m happy to adjust the implementation to better match the project’s architecture, coding conventions, or maintainers’ recommendations.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/eu/faircode/email/Helper.java` — `getFingerprint(Context)`

````java
    static String getFingerprint(Context context) {
        return getFingerprint(context, "SHA-256");
    }
````

### Unified diff

````diff
diff --git a/app/src/main/java/eu/faircode/email/Helper.java b/app/src/main/java/eu/faircode/email/Helper.java
index 7d67b5c..0e70e85 100644
--- a/app/src/main/java/eu/faircode/email/Helper.java
+++ b/app/src/main/java/eu/faircode/email/Helper.java
@@ -3291,7 +3291,7 @@ public class Helper {
     }
 
     static String getFingerprint(Context context) {
-        return getFingerprint(context, "SHA1");
+        return getFingerprint(context, "SHA-256");
     }
 
     static String getFingerprint(Context context, String hash) {
````
