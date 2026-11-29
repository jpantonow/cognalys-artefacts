<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use a fresh KeyGenerator for each Keystore fallback

**Repository:** `thatSFguy/meshcore-mobile-app`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `7d98a07e751d` |
| Solution revision | `ffe36f10e4` |
| Preview status | `READY_FOR_PUBLICATION_WITH_NOTES` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `a26d4aba5a1e3310af113ec834c415d761a3e795` |

**Notes before approving** (for you; not part of the pull request):

- runtime_behavior: Review or device testing must verify that separate generator attempts preserve the provider's fallback behavior and that existing Keystore-backed blobs remain decryptable. The pipeline does not run instrumentation tests on a device.
- On Android, verify failed and successful generation tiers preserve fallback order and use a distinct generator with at most one initialization per attempt.
- On Android, verify sealing and unsealing, including decryption of a blob written before the change, and verify authentication failure for a modified blob.

This draft was generated for review and passed every check after validation; it is recommended for publication with the notes below. Read the diff, then authorize this exact finding with:

```bash
--approve-reviewed-finding 7d98a07e751d
```

Notes from the verdict after validation:

- On Android, verify failed and successful generation tiers preserve fallback order and use a distinct generator with at most one initialization per attempt.
- On Android, verify sealing and unsealing, including decryption of a blob written before the change, and verify authentication failure for a modified blob.

---

In `KeystoreSecretVault.getOrCreateKey`, the code shares a `KeyGenerator` across AES key generation attempts at different fallback tiers. RVSec reported that the `KeyGenerator` call sequence is not accepted by its rule.

I create a fresh generator for each attempt while keeping the alias, AES parameters and fallback order unchanged. Provider lookup failures still propagate.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `androidApp/src/main/kotlin/io/github/thatsfguy/meshcore/android/storage/KeystoreSecretVault.kt` — `getOrCreateKey`

````kotlin
// Deleted: getOrCreateKey
````

#### `androidApp/src/main/kotlin/io/github/thatsfguy/meshcore/android/storage/KeystoreSecretVault.kt` — `getOrCreateKey`

````kotlin
            val kg = KeyGenerator.getInstance(KeyProperties.KEY_ALGORITHM_AES, KEYSTORE_PROVIDER)
            val spec = KeyGenParameterSpec.Builder(
                KEY_ALIAS,
                KeyProperties.PURPOSE_ENCRYPT or KeyProperties.PURPOSE_DECRYPT,
            )
                .setBlockModes(KeyProperties.BLOCK_MODE_GCM)
                .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE)
                .setKeySize(256)
                .apply(tierConfig)
                .build()
````

### Unified diff

````diff
diff --git a/androidApp/src/main/kotlin/io/github/thatsfguy/meshcore/android/storage/KeystoreSecretVault.kt b/androidApp/src/main/kotlin/io/github/thatsfguy/meshcore/android/storage/KeystoreSecretVault.kt
index 45c41f5..1a9baa3 100644
--- a/androidApp/src/main/kotlin/io/github/thatsfguy/meshcore/android/storage/KeystoreSecretVault.kt
+++ b/androidApp/src/main/kotlin/io/github/thatsfguy/meshcore/android/storage/KeystoreSecretVault.kt
@@ -133,7 +133,6 @@ class KeystoreSecretVault : SecretVault {
      */
     private fun getOrCreateKey(): SecretKey {
         getKeyOrNull()?.let { return it }
-        val kg = KeyGenerator.getInstance(KeyProperties.KEY_ALGORITHM_AES, KEYSTORE_PROVIDER)
 
         val tiers = mutableListOf<KeyGenParameterSpec.Builder.() -> Unit>()
         // Tier 1: full strict spec. StrongBox + unlocked-device-required.
@@ -167,6 +166,7 @@ class KeystoreSecretVault : SecretVault {
 
         var lastError: Throwable? = null
         for ((tierIndex, tierConfig) in tiers.withIndex()) {
+            val kg = KeyGenerator.getInstance(KeyProperties.KEY_ALGORITHM_AES, KEYSTORE_PROVIDER)
             val spec = KeyGenParameterSpec.Builder(
                 KEY_ALIAS,
                 KeyProperties.PURPOSE_ENCRYPT or KeyProperties.PURPOSE_DECRYPT,
````
