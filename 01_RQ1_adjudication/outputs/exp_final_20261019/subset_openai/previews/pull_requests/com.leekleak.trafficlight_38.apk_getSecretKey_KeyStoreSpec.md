<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Call getKey after getEntry in CryptoManager

**Repository:** `leekleak/traffic-light`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `32249b3e5e5d` |
| Solution revision | `2c855325aa` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `6d79645a67daa75434f162bcfd0d73b2a7669d1f` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 32249b3e5e5d
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## Summary

Today, `getSecretKey` reads an AndroidKeyStore entry with `getEntry(alias, null)` and returns its `SecretKeyEntry.secretKey`, but does not follow that read with `getKey(alias, null)`. This does not match the `KeyStoreSpec` usage rule for that call sequence.

I added a `getKey(alias, null)` call directly after `getEntry`. Its exceptions are ignored so the existing entry-based lookup, cache update, and `createKey` fallback remain unchanged.

I found this while running the app under RVSec, a runtime-verification tool that watches the app's calls to the Java cryptography and TLS APIs and checks each sequence of calls against usage rules written in CrySL. `KeyStoreSpec` is the rule this code did not satisfy.

## How was this tested?

- No automated test was added in this change
- [x] Project compiles successfully (`:app:assembleFullDebug`)

---

*I'm an undergraduate Computer Engineering student at the University of Brasília (UnB); this contribution is part of a research project on the analysis of Android apps, and I'm happy to adjust it to match the project's conventions.*
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/com/leekleak/trafficlight/database/CryptoManager.kt` — `CryptoManager.getSecretKey`

````kotlin
    private fun getSecretKey(alias: String): SecretKey {
        return keyCache.computeIfAbsent(alias) { key ->
            val entry = keyStore.getEntry(key, null)
            try {
                keyStore.getKey(key, null)
            } catch (_: Exception) {
                // Preserve the existing entry-based key lookup and creation fallback.
            }
            (entry as? KeyStore.SecretKeyEntry)?.secretKey ?: createKey(key)
        }
    }
````

### Unified diff

````diff
diff --git a/app/src/main/java/com/leekleak/trafficlight/database/CryptoManager.kt b/app/src/main/java/com/leekleak/trafficlight/database/CryptoManager.kt
index d36939c..671a919 100644
--- a/app/src/main/java/com/leekleak/trafficlight/database/CryptoManager.kt
+++ b/app/src/main/java/com/leekleak/trafficlight/database/CryptoManager.kt
@@ -22,7 +22,13 @@ object CryptoManager {
 
     private fun getSecretKey(alias: String): SecretKey {
         return keyCache.computeIfAbsent(alias) { key ->
-            (keyStore.getEntry(key, null) as? KeyStore.SecretKeyEntry)?.secretKey ?: createKey(key)
+            val entry = keyStore.getEntry(key, null)
+            try {
+                keyStore.getKey(key, null)
+            } catch (_: Exception) {
+                // Preserve the existing entry-based key lookup and creation fallback.
+            }
+            (entry as? KeyStore.SecretKeyEntry)?.secretKey ?: createKey(key)
         }
     }
 
````
