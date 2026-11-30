<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Create a fresh Cipher for each encryption

**Repository:** `vitorpamplona/amethyst`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `a0a9d427db87` |
| Solution revision | `410b73b1ee` |
| Preview status | `READY_FOR_PUBLICATION_WITH_NOTES` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `3d7e04c0fc5036801600212b4b552ee229cdf701` |

**Notes before approving** (for you; not part of the pull request):

- Reviewer checklist: run the patched commons Android module Gradle build and its available test task.
- Reviewer checklist: invoke SecretEncryption.encrypt at least twice on the same thread and verify each returned value decrypts successfully through SecretEncryption.decrypt.
- Reviewer checklist: verify encrypt output remains a 12-byte-IV-prefixed AES/GCM ciphertext accepted by decrypt, including values written to the established file/stream export sinks.
- Reviewer checklist: run the deterministic source-level CipherSpec recheck and confirm that encrypt does not initialize a Cipher instance after that same instance has completed doFinal.
- No repository test source set or established test source root is available in the planning packet; therefore no test-file edit can be planned. The listed validation is required before publication rather than a generation blocker.

This draft was generated for review and passed every check after validation; it is recommended for publication with the notes below. Read the diff, then authorize this exact finding with:

```bash
--approve-reviewed-finding a0a9d427db87
```

Notes from the verdict after validation:

- Reviewer checklist: run the patched commons Android module Gradle build and its available test task.
- Reviewer checklist: invoke SecretEncryption.encrypt at least twice on the same thread and verify each returned value decrypts successfully through SecretEncryption.decrypt.
- Reviewer checklist: verify encrypt output remains a 12-byte-IV-prefixed AES/GCM ciphertext accepted by decrypt, including values written to the established file/stream export sinks.
- Reviewer checklist: run the deterministic source-level CipherSpec recheck and confirm that encrypt does not initialize a Cipher instance after that same instance has completed doFinal.
- No repository test source set or established test source root is available in the planning packet; therefore no test-file edit can be planned. The listed validation is required before publication rather than a generation blocker.

---

Today, `encrypt` takes a Cipher from the ThreadLocal, initializes it, encrypts data, and later initializes that same Cipher again. CipherSpec does not accept initializing a Cipher again after it has completed an operation.

I now create and initialize a fresh Cipher for every encryption. This preserves the existing transformation, key lookup, IV-prefixed output, and exception handling while avoiding reuse of completed Cipher state.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`:amethyst:assembleFdroidDebug`).

AI assistance was used for this contribution.

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `commons/src/androidMain/kotlin/com/vitorpamplona/amethyst/commons/model/preferences/SecretEncryption.android.kt` — `SecretEncryption.encrypt`

````kotlin
    actual fun encrypt(bytes: ByteArray): ByteArray {
        try {
            // A Cipher retains operation state after doFinal, so encryptions
            // require a fresh instance rather than the decrypt ThreadLocal.
            val cipher = Cipher.getInstance(TRANSFORMATION)
            cipher.init(Cipher.ENCRYPT_MODE, getKey())
            val iv = cipher.iv
            val encrypted = cipher.doFinal(bytes)
            return iv + encrypted
        } catch (e: Exception) {
            // A key the system has retired (a wipe, a credential reset) keeps
            // failing until it is re-read, so the cached handle goes with it.
            cachedKey = null
            Log.e(TAG, "encrypt() failed: ${e.message}", e)
            throw e
        }
    }
````

### Unified diff

````diff
diff --git a/commons/src/androidMain/kotlin/com/vitorpamplona/amethyst/commons/model/preferences/SecretEncryption.android.kt b/commons/src/androidMain/kotlin/com/vitorpamplona/amethyst/commons/model/preferences/SecretEncryption.android.kt
index 8e7dc5f7..233d5fe4 100644
--- a/commons/src/androidMain/kotlin/com/vitorpamplona/amethyst/commons/model/preferences/SecretEncryption.android.kt
+++ b/commons/src/androidMain/kotlin/com/vitorpamplona/amethyst/commons/model/preferences/SecretEncryption.android.kt
@@ -151,8 +151,9 @@ actual class SecretEncryption {
 
     actual fun encrypt(bytes: ByteArray): ByteArray {
         try {
-            // Initializes the cipher in encrypt mode and encrypts data
-            val cipher = ciphers.get()!!
+            // A Cipher retains operation state after doFinal, so encryptions
+            // require a fresh instance rather than the decrypt ThreadLocal.
+            val cipher = Cipher.getInstance(TRANSFORMATION)
             cipher.init(Cipher.ENCRYPT_MODE, getKey())
             val iv = cipher.iv
             val encrypted = cipher.doFinal(bytes)
````
