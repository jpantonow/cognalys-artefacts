<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Make keystore key-pair construction explicit

**Repository:** `orgzly-revived/orgzly-android-revived`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `9d46dc6ec92e` |
| Solution revision | `3dda6793f1` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `6685778e8a77609fa7df1d1fe16128d6318dc32a` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 9d46dc6ec92e
```

This flag is a publication authorization; build success alone does not approve the finding.

---

Today, `generateKeystoreNativeKey` builds a `KeyGenParameterSpec`, initializes a `KeyPairGenerator` inside a `run` block, generates a key pair, and writes its public key. This violates the tool’s `KeyPairSpec` usage rule because the observed sequence was not one it accepts and no key-pair construction was observed.

I split generator creation, initialization, key-pair generation, and public-key access into explicit statements. This keeps initialization before generation and preserves the serialized SSH public key.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`:app:assembleFdroidDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/com/orgzly/android/git/SshKey.kt` — `SshKey.generateKeystoreNativeKey`

````kotlin
    fun generateKeystoreNativeKey(algorithm: Algorithm, requireAuthentication: Boolean) {
        delete()

        // Generate Keystore-backed private key.
        val parameterSpec =
            KeyGenParameterSpec.Builder(KEYSTORE_ALIAS, KeyProperties.PURPOSE_SIGN).run {
                apply(algorithm.applyToSpec)
                if (requireAuthentication) {
                    setUserAuthenticationRequired(true)
                    if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.R) {
                        setUserAuthenticationParameters(AUTH_VALIDITY_DURATION, KeyProperties.AUTH_BIOMETRIC_STRONG or KeyProperties.AUTH_DEVICE_CREDENTIAL)
                    } else {
                        @Suppress("DEPRECATION") setUserAuthenticationValidityDurationSeconds(
                            AUTH_VALIDITY_DURATION)
                    }
                }
                build()
            }
        val keyPairGenerator =
            KeyPairGenerator.getInstance(algorithm.algorithm, PROVIDER_ANDROID_KEY_STORE)
        keyPairGenerator.initialize(parameterSpec)
        val keyPair = keyPairGenerator.generateKeyPair()
        val publicKey = keyPair.public

        // Write public key in SSH format to ssh_key.pub
        publicKeyFile.writeText(toSshPublicKey(publicKey))

        type = Type.KeystoreNative
    }
````

### Unified diff

````diff
diff --git a/app/src/main/java/com/orgzly/android/git/SshKey.kt b/app/src/main/java/com/orgzly/android/git/SshKey.kt
index f8906b5..2eb67b4 100644
--- a/app/src/main/java/com/orgzly/android/git/SshKey.kt
+++ b/app/src/main/java/com/orgzly/android/git/SshKey.kt
@@ -197,14 +197,14 @@ object SshKey {
                 }
                 build()
             }
-        val keyPair =
-            KeyPairGenerator.getInstance(algorithm.algorithm, PROVIDER_ANDROID_KEY_STORE).run {
-                initialize(parameterSpec)
-                generateKeyPair()
-            }
+        val keyPairGenerator =
+            KeyPairGenerator.getInstance(algorithm.algorithm, PROVIDER_ANDROID_KEY_STORE)
+        keyPairGenerator.initialize(parameterSpec)
+        val keyPair = keyPairGenerator.generateKeyPair()
+        val publicKey = keyPair.public
 
         // Write public key in SSH format to ssh_key.pub
-        publicKeyFile.writeText(toSshPublicKey(keyPair.public))
+        publicKeyFile.writeText(toSshPublicKey(publicKey))
 
         type = Type.KeystoreNative
     }
````
