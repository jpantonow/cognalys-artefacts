<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use KeyStore.getKey to read Android secret keys

**Repository:** `jenspfahl/anotherpass`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `1381cd4ddb3f` |
| Solution revision | `64fe2f73d8` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `040206734abc69eeb47c8a2e625720f4bd1b9897` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 1381cd4ddb3f
```

This flag is a publication authorization; build success alone does not approve the finding.

---

I found that `getAndroidSecretKey` loads the Android keystore and reads an alias through `getEntry`, extracting the key from `SecretKeyEntry`. That call sequence does not meet the `KeyStoreSpec` usage rule: the read branch requires `getKey` after loading the keystore.

I replaced the entry lookup with `getKey(androidKey.alias, null)` and retained the `SecretKey` cast, key-initialization fallback, method signature, and `SecretKeyHolder` construction. This keeps the existing behavior when no usable secret key is returned while using the required key-read call.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/de/jepfa/yapm/service/secret/SecretService.kt` — `SecretService.getAndroidSecretKey`

````kotlin
    fun getAndroidSecretKey(androidKey: AndroidKey, context: Context): SecretKeyHolder {
        androidKeyStore.load(null)
        val sk = androidKeyStore.getKey(androidKey.alias, null) as? SecretKey
            ?: initAndroidSecretKey(androidKey, context)

        return SecretKeyHolder(sk, DEFAULT_CIPHER_ALGORITHM, androidKey, context)
    }
````

### Unified diff

````diff
diff --git a/app/src/main/java/de/jepfa/yapm/service/secret/SecretService.kt b/app/src/main/java/de/jepfa/yapm/service/secret/SecretService.kt
index 1799668..930129d 100644
--- a/app/src/main/java/de/jepfa/yapm/service/secret/SecretService.kt
+++ b/app/src/main/java/de/jepfa/yapm/service/secret/SecretService.kt
@@ -510,9 +510,8 @@ object SecretService {
      */
     fun getAndroidSecretKey(androidKey: AndroidKey, context: Context): SecretKeyHolder {
         androidKeyStore.load(null)
-        val entry: KeyStore.Entry? = androidKeyStore.getEntry(androidKey.alias, null)
-
-        val sk = (entry as? KeyStore.SecretKeyEntry)?.secretKey ?: initAndroidSecretKey(androidKey, context)
+        val sk = androidKeyStore.getKey(androidKey.alias, null) as? SecretKey
+            ?: initAndroidSecretKey(androidKey, context)
 
         return SecretKeyHolder(sk, DEFAULT_CIPHER_ALGORITHM, androidKey, context)
     }
````
