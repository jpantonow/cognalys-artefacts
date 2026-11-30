<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Create a fresh Cipher for each key operation

**Repository:** `gigabytedevelopers/CometOTP`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `689272974dc1` |
| Solution revision | `baf36eb7c1` |
| Preview status | `READY_FOR_PUBLICATION_WITH_NOTES` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `1b473b4c7c02f72eb41feeb2d21cedf97eb08865` |

**Notes before approving** (for you; not part of the pull request):

- runtime_behavior: Verify on supported Android devices or providers that existing persisted wrapped keys still unwrap and that fresh-Cipher wrap/unwrap operations work with the existing AndroidKeyStore key pair. The pipeline does not exercise instrumentation tests on a device.
- Verify on supported Android devices or providers that existing persisted wrapped keys still unwrap and fresh-Cipher wrap and unwrap operations work with the existing AndroidKeyStore key pair.

This draft was generated for review and passed every check after validation; it is recommended for publication with the notes below. Read the diff, then authorize this exact finding with:

```bash
--approve-reviewed-finding 689272974dc1
```

Notes from the verdict after validation:

- Verify on supported Android devices or providers that existing persisted wrapped keys still unwrap and fresh-Cipher wrap and unwrap operations work with the existing AndroidKeyStore key pair.

---

## What this changes

In `SecretKeyWrapper`, the app wraps a secret key with the public key and unwraps a blob as an AES secret key with the private key. RVSec reported that `SecretKeyWrapper.unwrap` reinitializes the Java `Cipher` after wrapping on the missing-key-file path; its rule does not permit that order.

I changed `wrap` and `unwrap` to create a fresh `Cipher` for each operation instead of sharing one. The transformation, keys, modes, and wrapped-key representation remain unchanged.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.

## How it was checked

- [ ] Ran the app and exercised the change
- [ ] Checked the light, dark and black themes if the change is visual
- [ ] Added or updated a test where the change is testable

## Commit subject prefix

The changelog is generated from commit subjects. Use a prefix so the entry lands in the right
section, or leave it off and it will be filed under Improvement:

`feat:` new  ·  `fix:` fix  ·  `perf:` / `refactor:` / `build:` improvement  ·  `docs:` / `chore:`
/ `test:` / `ci:` left out  ·  add `!` before the colon for a breaking change.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/com/gigabytedevelopersinc/app/cometOTP/Utilities/SecretKeyWrapper.kt` — `SecretKeyWrapper.mCipher`

````kotlin
// Deleted: SecretKeyWrapper.mCipher
````

#### `app/src/main/java/com/gigabytedevelopersinc/app/cometOTP/Utilities/SecretKeyWrapper.kt` — `SecretKeyWrapper.constructor`

````kotlin
    @Throws(GeneralSecurityException::class, IOException::class)
    constructor(keyPair: KeyPair) {
        mPair = keyPair
    }
````

#### `app/src/main/java/com/gigabytedevelopersinc/app/cometOTP/Utilities/SecretKeyWrapper.kt` — `SecretKeyWrapper.wrap`

````kotlin
    @SuppressLint("GetInstance")
    @Throws(GeneralSecurityException::class)
    fun wrap(key: SecretKey): ByteArray {
        val cipher = Cipher.getInstance(Constants.ALGORITHM_ASYMMETRIC)
        cipher.init(Cipher.WRAP_MODE, mPair.public)
        return cipher.wrap(key)
    }
````

#### `app/src/main/java/com/gigabytedevelopersinc/app/cometOTP/Utilities/SecretKeyWrapper.kt` — `SecretKeyWrapper.unwrap`

````kotlin
    @SuppressLint("GetInstance")
    @Throws(GeneralSecurityException::class)
    fun unwrap(blob: ByteArray): SecretKey {
        val cipher = Cipher.getInstance(Constants.ALGORITHM_ASYMMETRIC)
        cipher.init(Cipher.UNWRAP_MODE, mPair.private)

        return cipher.unwrap(blob, "AES", Cipher.SECRET_KEY) as SecretKey
    }
````

### Unified diff

````diff
diff --git a/app/src/main/java/com/gigabytedevelopersinc/app/cometOTP/Utilities/SecretKeyWrapper.kt b/app/src/main/java/com/gigabytedevelopersinc/app/cometOTP/Utilities/SecretKeyWrapper.kt
index e7a2198..8f4dc12 100644
--- a/app/src/main/java/com/gigabytedevelopersinc/app/cometOTP/Utilities/SecretKeyWrapper.kt
+++ b/app/src/main/java/com/gigabytedevelopersinc/app/cometOTP/Utilities/SecretKeyWrapper.kt
@@ -20,17 +20,14 @@ import javax.crypto.SecretKey
  * Not inherently thread safe.
  */
 class SecretKeyWrapper {
-    private val mCipher: Cipher
     private val mPair: KeyPair
 
     /**
      * Create a wrapper using the public/private key pair with the given alias.
      * If no pair with that alias exists, it will be generated.
      */
-    @SuppressLint("GetInstance")
     @Throws(GeneralSecurityException::class, IOException::class)
     constructor(keyPair: KeyPair) {
-        mCipher = Cipher.getInstance(Constants.ALGORITHM_ASYMMETRIC)
         mPair = keyPair
     }
 
@@ -42,10 +39,12 @@ class SecretKeyWrapper {
      * @return a wrapped version of the given [SecretKey] that can be
      *         safely stored on untrusted storage.
      */
+    @SuppressLint("GetInstance")
     @Throws(GeneralSecurityException::class)
     fun wrap(key: SecretKey): ByteArray {
-        mCipher.init(Cipher.WRAP_MODE, mPair.public)
-        return mCipher.wrap(key)
+        val cipher = Cipher.getInstance(Constants.ALGORITHM_ASYMMETRIC)
+        cipher.init(Cipher.WRAP_MODE, mPair.public)
+        return cipher.wrap(key)
     }
 
     /**
@@ -55,10 +54,12 @@ class SecretKeyWrapper {
      * @param blob a wrapped [SecretKey] as previously returned by
      *            [wrap].
      */
+    @SuppressLint("GetInstance")
     @Throws(GeneralSecurityException::class)
     fun unwrap(blob: ByteArray): SecretKey {
-        mCipher.init(Cipher.UNWRAP_MODE, mPair.private)
+        val cipher = Cipher.getInstance(Constants.ALGORITHM_ASYMMETRIC)
+        cipher.init(Cipher.UNWRAP_MODE, mPair.private)
 
-        return mCipher.unwrap(blob, "AES", Cipher.SECRET_KEY) as SecretKey
+        return cipher.unwrap(blob, "AES", Cipher.SECRET_KEY) as SecretKey
     }
 }
````
