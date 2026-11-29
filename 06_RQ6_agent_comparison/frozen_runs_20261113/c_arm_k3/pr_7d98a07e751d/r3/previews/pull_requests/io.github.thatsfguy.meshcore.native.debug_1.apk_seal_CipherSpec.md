<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use a fresh KeyGenerator for each keystore retry

**Repository:** `thatSFguy/meshcore-mobile-app`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `7d98a07e751d` |
| Solution revision | `b89743bda2` |
| Preview status | `READY_FOR_PUBLICATION_WITH_NOTES` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `63d39141d031087d38e83f96443e03ee6d0c0998` |

**Notes before approving** (for you; not part of the pull request):

- runtime_behavior: Review or test on a device that a fresh generator per attempt preserves successful key creation, retry handling, and access to existing alias-backed keys. The automated pipeline does not run instrumentation tests.
- Review or test on an Android device: first-attempt generation, retries after initialization and generation failures, fresh generator identity per attempt, unchanged parameters and error handling, and unsealing previously stored values with an existing alias-backed key.
- Review assumption: the exact reported retry trace and monitor treatment of throwing calls are unavailable. Verify the joint finding against the runtime monitor; the retry change does not establish provenance for an existing alias-backed key.
- No unit-test edit is planned: the changed generator lifecycle is observable through the Android Keystore provider. The pipeline does not run device instrumentation tests.

This draft was generated for review and passed every check after validation; it is recommended for publication with the notes below. Read the diff, then authorize this exact finding with:

```bash
--approve-reviewed-finding 7d98a07e751d
```

Notes from the verdict after validation:

- Review or test on an Android device: first-attempt generation, retries after initialization and generation failures, fresh generator identity per attempt, unchanged parameters and error handling, and unsealing previously stored values with an existing alias-backed key.
- Review assumption: the exact reported retry trace and monitor treatment of throwing calls are unavailable. Verify the joint finding against the runtime monitor; the retry change does not establish provenance for an existing alias-backed key.
- No unit-test edit is planned: the changed generator lifecycle is observable through the Android Keystore provider. The pipeline does not run device instrumentation tests.

---

In `KeystoreSecretVault.getOrCreateKey`, the app returns an existing key or tries to generate an AES key using successive keystore configurations. RVSec reports that the `KeyGenerator` call sequence is not accepted by its rule.

I use a fresh generator for each initialization and generation attempt. The tier configurations and retry handling remain unchanged, and generator-creation failures still propagate immediately.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `androidApp/src/main/kotlin/io/github/thatsfguy/meshcore/android/storage/KeystoreSecretVault.kt` — `getOrCreateKey`

````kotlin
    private fun getOrCreateKey(): SecretKey {
        getKeyOrNull()?.let { return it }

        val tiers = mutableListOf<KeyGenParameterSpec.Builder.() -> Unit>()
        // Tier 1: full strict spec. StrongBox + unlocked-device-required.
        tiers += {
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.P) {
                setUnlockedDeviceRequired(true)
                setIsStrongBoxBacked(true)
            }
        }
        // Tier 2: drop StrongBox (devices without a discrete SE
        // throw StrongBoxUnavailableException at kg.init time).
        // Keep unlocked-device-required.
        tiers += {
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.P) {
                setUnlockedDeviceRequired(true)
            }
        }
        // Tier 3: drop unlocked-device-required. Some Samsung
        // firmware quirks (and any device without a secure lock
        // screen set up) reject this constraint with a generic
        // ProviderException. Key still lives in the TEE; we just
        // lose the "locked phone in a forensic kit can't decrypt"
        // property. App-private-storage scoping + Auto Backup off
        // still apply.
        tiers += {
            // Minimal spec — no extra constraints. The
            // BLOCK_MODE_GCM / ENCRYPTION_PADDING_NONE / KEY_SIZE
            // are non-negotiable for AES-GCM correctness so they're
            // set on the base builder below.
        }

        var lastError: Throwable? = null
        for ((tierIndex, tierConfig) in tiers.withIndex()) {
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
            try {
                kg.init(spec)
                val key = kg.generateKey()
                // Record + surface the achieved tier (audit 2026-07-28 L9).
                // Previously a device that fell back to tier 3 lost the
                // locked-device property SILENTLY — the alias then persists,
                // so it never retries a stricter tier and the user has no
                // indication. Tier 3 = no setUnlockedDeviceRequired.
                lastAchievedTier = tierIndex
                if (tierIndex >= 2) {
                    android.util.Log.w(
                        "MeshCoreVault",
                        "Identity-vault key created at tier ${tierIndex + 1} (minimal): " +
                            "setUnlockedDeviceRequired is NOT active on this device. The key " +
                            "still lives in the TEE with app-private storage + Auto Backup off, " +
                            "but a powered-on, locked, seized device is not forensic-proof.",
                    )
                } else {
                    android.util.Log.i(
                        "MeshCoreVault",
                        "Identity-vault key created at tier ${tierIndex + 1} (locked-device protection active).",
                    )
                }
                return key
            } catch (t: Throwable) {
                lastError = t
                // Try the next tier. We deliberately swallow the
                // stack here — the final-tier failure is surfaced
                // below with the accumulated lastError as cause.
            }
        }
        // Tier 4: all Keystore-backed tiers exhausted.
        //
        // This message used to promise a fallback to "plaintext-column
        // storage". There is none, and there must not be:
        // SecretsRepository returns false and stores NOTHING, so a
        // password or PSK that cannot be sealed is not kept at all.
        // (The message database is the one place with a plaintext
        // fallback — see DatabaseKey — because losing message history
        // is worse than storing it unencrypted, and that degradation is
        // shown in Settings.)
        throw KeystoreUnavailableException(
            "Android Keystore rejected every key-spec tier on this device " +
                "(StrongBox / unlocked-device-required / minimal). Secrets will NOT " +
                "be stored: passwords must be re-entered each session, and channel " +
                "PSKs are held only by the radio. Nothing is written in the clear.",
            lastError,
        )
    }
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
