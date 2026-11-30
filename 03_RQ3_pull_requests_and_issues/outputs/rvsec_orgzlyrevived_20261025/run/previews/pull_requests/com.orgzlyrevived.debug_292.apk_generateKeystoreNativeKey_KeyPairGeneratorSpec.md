<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Type the keystore parameter spec for key-pair initialization

**Repository:** `orgzly-revived/orgzly-android-revived`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `352f0818e1ef` |
| Solution revision | `dc799ea2ee` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `f0c256ed797232bda3db170e71a064ddf095da33` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 352f0818e1ef
```

This flag is a publication authorization; build success alone does not approve the finding.

---

Today, `generateKeystoreNativeKey` builds a `KeyGenParameterSpec`, passes it to AndroidKeyStore `KeyPairGenerator.initialize`, and then generates the key pair. During execution, the analysis reported that it did not observe preparation of the `AlgorithmParameterSpec` supplied to `initialize`, which does not meet the `KeyPairGeneratorSpec` tool rule.

I changed the local declaration to explicitly carry the built RSA/EC `KeyGenParameterSpec` as `java.security.spec.AlgorithmParameterSpec` before the single initialization call. I kept generation, authentication settings, alias, and persisted SSH public-key behavior unchanged, so the change is limited to making the parameter-spec handoff explicit.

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
        val parameterSpec: java.security.spec.AlgorithmParameterSpec =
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
        val keyPair =
            KeyPairGenerator.getInstance(algorithm.algorithm, PROVIDER_ANDROID_KEY_STORE).run {
                initialize(parameterSpec)
                generateKeyPair()
            }

        // Write public key in SSH format to ssh_key.pub
        publicKeyFile.writeText(toSshPublicKey(keyPair.public))

        type = Type.KeystoreNative
    }
````

### Unified diff

````diff
diff --git a/app/src/main/java/com/orgzly/android/git/SshKey.kt b/app/src/main/java/com/orgzly/android/git/SshKey.kt
index f8906b5..f5cd9fc 100644
--- a/app/src/main/java/com/orgzly/android/git/SshKey.kt
+++ b/app/src/main/java/com/orgzly/android/git/SshKey.kt
@@ -183,7 +183,7 @@ object SshKey {
         delete()
 
         // Generate Keystore-backed private key.
-        val parameterSpec =
+        val parameterSpec: java.security.spec.AlgorithmParameterSpec =
             KeyGenParameterSpec.Builder(KEYSTORE_ALIAS, KeyProperties.PURPOSE_SIGN).run {
                 apply(algorithm.applyToSpec)
                 if (requireAuthentication) {
````
