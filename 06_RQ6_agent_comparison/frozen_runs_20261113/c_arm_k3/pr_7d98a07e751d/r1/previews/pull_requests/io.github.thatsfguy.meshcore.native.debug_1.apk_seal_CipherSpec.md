<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use a fresh key generator for each Keystore retry

**Repository:** `thatSFguy/meshcore-mobile-app`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `7d98a07e751d` |
| Solution revision | `4a057140d0` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `238002efec42d0b0595fa3a439b78c397a98ddca` |
| Draft rounds | `1 redraft after a refusal` |

**Read this draft first:** it stood only after 1 redraft after a refusal; the checks that refused this unit before passed it now, so read the diff closely before approving.

**Notes before approving** (for you; not part of the pull request):

- Confirm from runtime traces whether fresh generators per retry resolve the rejected KeyGenerator sequence, including how failed calls are counted. The current evidence does not establish this. [C2, C4]
- Identify the key source at the reported Cipher.init and establish a compatibility-preserving repair for that finding. The current evidence does not establish one. [C1, C2]
- On Android Keystore, verify existing-key retrieval and decryption of previously sealed values, successful generation at each retry tier, and complete generation failure.

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 7d98a07e751d
```

This flag is a publication authorization; build success alone does not approve the finding.

What keeps it review-only after validation:

- cause_unconfirmed: A build, unit tests, and source recheck cannot establish the missing key provenance or the sequence and exception handling behind the joint report.
- cause_unconfirmed: Establish a repairable cause for at least one finding: either the origin of the key implicated by the Cipher report, or the rejected KeyGenerator event sequence and treatment of failed calls. The current evidence does not establish that a particular change resolves either finding.

---

In `KeystoreSecretVault.getOrCreateKey`, the vault returns an existing AES key or tries to create one using three Keystore tiers. RVSec reported that the `KeyGenerator` call sequence does not follow its rule for using generators; a failed attempt can be followed by another initialization of the same generator.

I use a fresh generator for each attempt, while keeping provider lookup outside the retry catch and preserving the tier settings, order, and final exception. I added tests for the retry tiers, total failure, round-trip and existing-key behavior, including a generator that rejects reuse.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

I also added a test for it (`KeystoreSecretVaultRetryTest.kt`). The project builds with this change (`:androidApp:testDebugUnitTest`).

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
            val spec = KeyGenParameterSpec.Builder(
                KEY_ALIAS,
                KeyProperties.PURPOSE_ENCRYPT or KeyProperties.PURPOSE_DECRYPT,
            )
                .setBlockModes(KeyProperties.BLOCK_MODE_GCM)
                .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE)
                .setKeySize(256)
                .apply(tierConfig)
                .build()
            val kg = KeyGenerator.getInstance(KeyProperties.KEY_ALGORITHM_AES, KEYSTORE_PROVIDER)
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

#### `androidApp/src/test/kotlin/io/github/thatsfguy/meshcore/android/storage/KeystoreSecretVaultRetryTest.kt` — `KeystoreSecretVaultRetryTest`

````kotlin
package io.github.thatsfguy.meshcore.android.storage

import android.security.keystore.KeyGenParameterSpec
import java.io.InputStream
import java.io.OutputStream
import java.security.InvalidAlgorithmParameterException
import java.security.InvalidParameterException
import java.security.Key
import java.security.KeyStoreException
import java.security.KeyStoreSpi
import java.security.Provider
import java.security.SecureRandom
import java.security.Security
import java.security.cert.Certificate
import java.security.spec.AlgorithmParameterSpec
import java.util.Collections
import java.util.Date
import java.util.Enumeration
import javax.crypto.KeyGeneratorSpi
import javax.crypto.SecretKey
import javax.crypto.spec.SecretKeySpec
import kotlinx.coroutines.runBlocking
import org.junit.After
import org.junit.Assert.assertArrayEquals
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Before
import org.junit.Test
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.annotation.Config

@RunWith(RobolectricTestRunner::class)
@Config(sdk = [28])
class KeystoreSecretVaultRetryTest {
    private var previousProvider: Provider? = null
    private var previousPosition = -1
    private var installed = false

    @Before
    fun installProvider() {
        TestState.reset()
        val providers = Security.getProviders()
        previousPosition = providers.indexOfFirst { it.name == PROVIDER_NAME }
        previousProvider = providers.getOrNull(previousPosition)
        Security.removeProvider(PROVIDER_NAME)
        val position = if (previousPosition >= 0) previousPosition + 1 else 1
        installed = Security.insertProviderAt(TestProvider(), position) != -1
        assertTrue("Could not register the test provider", installed)
    }

    @After
    fun restoreProvider() {
        if (installed) Security.removeProvider(PROVIDER_NAME)
        previousProvider?.let { Security.insertProviderAt(it, previousPosition + 1) }
        TestState.reset()
    }

    @Test
    fun firstTierSucceeds() = successfulTier(0)

    @Test
    fun secondTierSucceedsWithFreshGenerator() = successfulTier(1)

    @Test
    fun thirdTierSucceedsWithFreshGenerator() = successfulTier(2)

    private fun successfulTier(failures: Int) {
        TestState.failuresBeforeSuccess = failures
        val vault = KeystoreSecretVault()
        val plaintext = "retry test".toByteArray(Charsets.UTF_8)

        val sealed = requireNotNull(runBlocking { vault.seal(plaintext) })
        assertArrayEquals(plaintext, runBlocking { vault.unseal(sealed) })
        assertEquals(failures + 1, TestState.initializedInstances.size)
        assertEquals(failures + 1, TestState.initializedInstances.distinct().size)
        assertEquals(1, TestState.generatedKeys)
    }

    @Test
    fun allTiersFailThroughSeal() {
        TestState.failuresBeforeSuccess = 3
        val failure = try {
            runBlocking { KeystoreSecretVault().seal(byteArrayOf(1, 2, 3)) }
            null
        } catch (e: RuntimeException) {
            e
        }

        assertNotNull("seal should report key-generation failure", failure)
        assertEquals("KeystoreUnavailableException", failure?.javaClass?.simpleName)
        assertEquals(3, TestState.initializedInstances.size)
        assertEquals(3, TestState.initializedInstances.distinct().size)
        assertEquals(0, TestState.generatedKeys)
        assertTrue(TestState.keys.isEmpty())
    }

    @Test
    fun existingKeyDecryptsAndIsReused() {
        val plaintext = "existing key".toByteArray(Charsets.UTF_8)
        val firstVault = KeystoreSecretVault()
        val sealed = requireNotNull(runBlocking { firstVault.seal(plaintext) })
        assertEquals(1, TestState.generatedKeys)
        val lookupsBefore = TestState.keyLookups

        val secondVault = KeystoreSecretVault()
        assertArrayEquals(plaintext, runBlocking { secondVault.unseal(sealed) })
        assertTrue(TestState.keyLookups > lookupsBefore)
        val secondSealed = requireNotNull(runBlocking { secondVault.seal(plaintext) })
        assertArrayEquals(plaintext, runBlocking { secondVault.unseal(secondSealed) })
        assertEquals(1, TestState.generatedKeys)
        assertEquals(1, TestState.initializedInstances.size)
    }

    private class TestProvider : Provider(PROVIDER_NAME, 1.0, "Retry test provider") {
        init {
            put("KeyStore.AndroidKeyStore", TestKeyStoreSpi::class.java.name)
            put("KeyGenerator.AES", TestKeyGeneratorSpi::class.java.name)
        }
    }

    private object TestState {
        val keys = linkedMapOf<String, SecretKey>()
        val initializedInstances = mutableListOf<Int>()
        var nextInstance = 0
        var failuresBeforeSuccess = 0
        var generatedKeys = 0
        var keyLookups = 0

        fun reset() {
            keys.clear()
            initializedInstances.clear()
            nextInstance = 0
            failuresBeforeSuccess = 0
            generatedKeys = 0
            keyLookups = 0
        }
    }

    class TestKeyGeneratorSpi : KeyGeneratorSpi() {
        private val instance = ++TestState.nextInstance
        private var failed = false
        private var alias: String? = null

        override fun engineInit(random: SecureRandom?) {
            throw InvalidParameterException("A key-generation spec is required")
        }

        override fun engineInit(keysize: Int, random: SecureRandom?) {
            throw InvalidParameterException("A key-generation spec is required")
        }

        override fun engineInit(params: AlgorithmParameterSpec?, random: SecureRandom?) {
            TestState.initializedInstances.add(instance)
            if (failed) throw InvalidAlgorithmParameterException("Failed generator was reused")
            if (TestState.initializedInstances.size <= TestState.failuresBeforeSuccess) {
                failed = true
                throw InvalidAlgorithmParameterException("Configured tier failure")
            }
            val spec = params as? KeyGenParameterSpec
                ?: throw InvalidAlgorithmParameterException("Expected KeyGenParameterSpec")
            alias = spec.keystoreAlias
        }

        override fun engineGenerateKey(): SecretKey {
            check(!failed)
            val keyAlias = checkNotNull(alias)
            val key = SecretKeySpec(ByteArray(32) { it.toByte() }, "AES")
            TestState.keys[keyAlias] = key
            TestState.generatedKeys++
            return key
        }
    }

    class TestKeyStoreSpi : KeyStoreSpi() {
        override fun engineGetKey(alias: String, password: CharArray?): Key? {
            TestState.keyLookups++
            return TestState.keys[alias]
        }

        override fun engineGetCertificateChain(alias: String): Array<Certificate>? = null
        override fun engineGetCertificate(alias: String): Certificate? = null
        override fun engineGetCreationDate(alias: String): Date? =
            if (TestState.keys.containsKey(alias)) Date(0) else null

        override fun engineSetKeyEntry(
            alias: String,
            key: Key,
            password: CharArray?,
            chain: Array<out Certificate>?,
        ) {
            if (key !is SecretKey) throw KeyStoreException("Expected a secret key")
            TestState.keys[alias] = key
        }

        override fun engineSetKeyEntry(alias: String, key: ByteArray, chain: Array<out Certificate>?) {
            throw KeyStoreException("Encoded key entries are not supported")
        }

        override fun engineSetCertificateEntry(alias: String, cert: Certificate) {
            throw KeyStoreException("Certificate entries are not supported")
        }

        override fun engineDeleteEntry(alias: String) {
            TestState.keys.remove(alias)
        }

        override fun engineAliases(): Enumeration<String> =
            Collections.enumeration(TestState.keys.keys.toList())

        override fun engineContainsAlias(alias: String): Boolean = TestState.keys.containsKey(alias)
        override fun engineSize(): Int = TestState.keys.size
        override fun engineIsKeyEntry(alias: String): Boolean = TestState.keys.containsKey(alias)
        override fun engineIsCertificateEntry(alias: String): Boolean = false
        override fun engineGetCertificateAlias(cert: Certificate): String? = null
        override fun engineStore(stream: OutputStream?, password: CharArray?) = Unit
        override fun engineLoad(stream: InputStream?, password: CharArray?) = Unit
    }

    companion object {
        private const val PROVIDER_NAME = "AndroidKeyStore"
    }
}
````

### Unified diff

````diff
diff --git a/androidApp/src/main/kotlin/io/github/thatsfguy/meshcore/android/storage/KeystoreSecretVault.kt b/androidApp/src/main/kotlin/io/github/thatsfguy/meshcore/android/storage/KeystoreSecretVault.kt
index 45c41f5..958cbb0 100644
--- a/androidApp/src/main/kotlin/io/github/thatsfguy/meshcore/android/storage/KeystoreSecretVault.kt
+++ b/androidApp/src/main/kotlin/io/github/thatsfguy/meshcore/android/storage/KeystoreSecretVault.kt
@@ -133,7 +133,6 @@ class KeystoreSecretVault : SecretVault {
      */
     private fun getOrCreateKey(): SecretKey {
         getKeyOrNull()?.let { return it }
-        val kg = KeyGenerator.getInstance(KeyProperties.KEY_ALGORITHM_AES, KEYSTORE_PROVIDER)
 
         val tiers = mutableListOf<KeyGenParameterSpec.Builder.() -> Unit>()
         // Tier 1: full strict spec. StrongBox + unlocked-device-required.
@@ -176,6 +175,7 @@ class KeystoreSecretVault : SecretVault {
                 .setKeySize(256)
                 .apply(tierConfig)
                 .build()
+            val kg = KeyGenerator.getInstance(KeyProperties.KEY_ALGORITHM_AES, KEYSTORE_PROVIDER)
             try {
                 kg.init(spec)
                 val key = kg.generateKey()
diff --git a/androidApp/src/test/kotlin/io/github/thatsfguy/meshcore/android/storage/KeystoreSecretVaultRetryTest.kt b/androidApp/src/test/kotlin/io/github/thatsfguy/meshcore/android/storage/KeystoreSecretVaultRetryTest.kt
new file mode 100644
index 0000000..1eb47ce
--- /dev/null
+++ b/androidApp/src/test/kotlin/io/github/thatsfguy/meshcore/android/storage/KeystoreSecretVaultRetryTest.kt
@@ -0,0 +1,224 @@
+package io.github.thatsfguy.meshcore.android.storage
+
+import android.security.keystore.KeyGenParameterSpec
+import java.io.InputStream
+import java.io.OutputStream
+import java.security.InvalidAlgorithmParameterException
+import java.security.InvalidParameterException
+import java.security.Key
+import java.security.KeyStoreException
+import java.security.KeyStoreSpi
+import java.security.Provider
+import java.security.SecureRandom
+import java.security.Security
+import java.security.cert.Certificate
+import java.security.spec.AlgorithmParameterSpec
+import java.util.Collections
+import java.util.Date
+import java.util.Enumeration
+import javax.crypto.KeyGeneratorSpi
+import javax.crypto.SecretKey
+import javax.crypto.spec.SecretKeySpec
+import kotlinx.coroutines.runBlocking
+import org.junit.After
+import org.junit.Assert.assertArrayEquals
+import org.junit.Assert.assertEquals
+import org.junit.Assert.assertNotNull
+import org.junit.Assert.assertTrue
+import org.junit.Before
+import org.junit.Test
+import org.junit.runner.RunWith
+import org.robolectric.RobolectricTestRunner
+import org.robolectric.annotation.Config
+
+@RunWith(RobolectricTestRunner::class)
+@Config(sdk = [28])
+class KeystoreSecretVaultRetryTest {
+    private var previousProvider: Provider? = null
+    private var previousPosition = -1
+    private var installed = false
+
+    @Before
+    fun installProvider() {
+        TestState.reset()
+        val providers = Security.getProviders()
+        previousPosition = providers.indexOfFirst { it.name == PROVIDER_NAME }
+        previousProvider = providers.getOrNull(previousPosition)
+        Security.removeProvider(PROVIDER_NAME)
+        val position = if (previousPosition >= 0) previousPosition + 1 else 1
+        installed = Security.insertProviderAt(TestProvider(), position) != -1
+        assertTrue("Could not register the test provider", installed)
+    }
+
+    @After
+    fun restoreProvider() {
+        if (installed) Security.removeProvider(PROVIDER_NAME)
+        previousProvider?.let { Security.insertProviderAt(it, previousPosition + 1) }
+        TestState.reset()
+    }
+
+    @Test
+    fun firstTierSucceeds() = successfulTier(0)
+
+    @Test
+    fun secondTierSucceedsWithFreshGenerator() = successfulTier(1)
+
+    @Test
+    fun thirdTierSucceedsWithFreshGenerator() = successfulTier(2)
+
+    private fun successfulTier(failures: Int) {
+        TestState.failuresBeforeSuccess = failures
+        val vault = KeystoreSecretVault()
+        val plaintext = "retry test".toByteArray(Charsets.UTF_8)
+
+        val sealed = requireNotNull(runBlocking { vault.seal(plaintext) })
+        assertArrayEquals(plaintext, runBlocking { vault.unseal(sealed) })
+        assertEquals(failures + 1, TestState.initializedInstances.size)
+        assertEquals(failures + 1, TestState.initializedInstances.distinct().size)
+        assertEquals(1, TestState.generatedKeys)
+    }
+
+    @Test
+    fun allTiersFailThroughSeal() {
+        TestState.failuresBeforeSuccess = 3
+        val failure = try {
+            runBlocking { KeystoreSecretVault().seal(byteArrayOf(1, 2, 3)) }
+            null
+        } catch (e: RuntimeException) {
+            e
+        }
+
+        assertNotNull("seal should report key-generation failure", failure)
+        assertEquals("KeystoreUnavailableException", failure?.javaClass?.simpleName)
+        assertEquals(3, TestState.initializedInstances.size)
+        assertEquals(3, TestState.initializedInstances.distinct().size)
+        assertEquals(0, TestState.generatedKeys)
+        assertTrue(TestState.keys.isEmpty())
+    }
+
+    @Test
+    fun existingKeyDecryptsAndIsReused() {
+        val plaintext = "existing key".toByteArray(Charsets.UTF_8)
+        val firstVault = KeystoreSecretVault()
+        val sealed = requireNotNull(runBlocking { firstVault.seal(plaintext) })
+        assertEquals(1, TestState.generatedKeys)
+        val lookupsBefore = TestState.keyLookups
+
+        val secondVault = KeystoreSecretVault()
+        assertArrayEquals(plaintext, runBlocking { secondVault.unseal(sealed) })
+        assertTrue(TestState.keyLookups > lookupsBefore)
+        val secondSealed = requireNotNull(runBlocking { secondVault.seal(plaintext) })
+        assertArrayEquals(plaintext, runBlocking { secondVault.unseal(secondSealed) })
+        assertEquals(1, TestState.generatedKeys)
+        assertEquals(1, TestState.initializedInstances.size)
+    }
+
+    private class TestProvider : Provider(PROVIDER_NAME, 1.0, "Retry test provider") {
+        init {
+            put("KeyStore.AndroidKeyStore", TestKeyStoreSpi::class.java.name)
+            put("KeyGenerator.AES", TestKeyGeneratorSpi::class.java.name)
+        }
+    }
+
+    private object TestState {
+        val keys = linkedMapOf<String, SecretKey>()
+        val initializedInstances = mutableListOf<Int>()
+        var nextInstance = 0
+        var failuresBeforeSuccess = 0
+        var generatedKeys = 0
+        var keyLookups = 0
+
+        fun reset() {
+            keys.clear()
+            initializedInstances.clear()
+            nextInstance = 0
+            failuresBeforeSuccess = 0
+            generatedKeys = 0
+            keyLookups = 0
+        }
+    }
+
+    class TestKeyGeneratorSpi : KeyGeneratorSpi() {
+        private val instance = ++TestState.nextInstance
+        private var failed = false
+        private var alias: String? = null
+
+        override fun engineInit(random: SecureRandom?) {
+            throw InvalidParameterException("A key-generation spec is required")
+        }
+
+        override fun engineInit(keysize: Int, random: SecureRandom?) {
+            throw InvalidParameterException("A key-generation spec is required")
+        }
+
+        override fun engineInit(params: AlgorithmParameterSpec?, random: SecureRandom?) {
+            TestState.initializedInstances.add(instance)
+            if (failed) throw InvalidAlgorithmParameterException("Failed generator was reused")
+            if (TestState.initializedInstances.size <= TestState.failuresBeforeSuccess) {
+                failed = true
+                throw InvalidAlgorithmParameterException("Configured tier failure")
+            }
+            val spec = params as? KeyGenParameterSpec
+                ?: throw InvalidAlgorithmParameterException("Expected KeyGenParameterSpec")
+            alias = spec.keystoreAlias
+        }
+
+        override fun engineGenerateKey(): SecretKey {
+            check(!failed)
+            val keyAlias = checkNotNull(alias)
+            val key = SecretKeySpec(ByteArray(32) { it.toByte() }, "AES")
+            TestState.keys[keyAlias] = key
+            TestState.generatedKeys++
+            return key
+        }
+    }
+
+    class TestKeyStoreSpi : KeyStoreSpi() {
+        override fun engineGetKey(alias: String, password: CharArray?): Key? {
+            TestState.keyLookups++
+            return TestState.keys[alias]
+        }
+
+        override fun engineGetCertificateChain(alias: String): Array<Certificate>? = null
+        override fun engineGetCertificate(alias: String): Certificate? = null
+        override fun engineGetCreationDate(alias: String): Date? =
+            if (TestState.keys.containsKey(alias)) Date(0) else null
+
+        override fun engineSetKeyEntry(
+            alias: String,
+            key: Key,
+            password: CharArray?,
+            chain: Array<out Certificate>?,
+        ) {
+            if (key !is SecretKey) throw KeyStoreException("Expected a secret key")
+            TestState.keys[alias] = key
+        }
+
+        override fun engineSetKeyEntry(alias: String, key: ByteArray, chain: Array<out Certificate>?) {
+            throw KeyStoreException("Encoded key entries are not supported")
+        }
+
+        override fun engineSetCertificateEntry(alias: String, cert: Certificate) {
+            throw KeyStoreException("Certificate entries are not supported")
+        }
+
+        override fun engineDeleteEntry(alias: String) {
+            TestState.keys.remove(alias)
+        }
+
+        override fun engineAliases(): Enumeration<String> =
+            Collections.enumeration(TestState.keys.keys.toList())
+
+        override fun engineContainsAlias(alias: String): Boolean = TestState.keys.containsKey(alias)
+        override fun engineSize(): Int = TestState.keys.size
+        override fun engineIsKeyEntry(alias: String): Boolean = TestState.keys.containsKey(alias)
+        override fun engineIsCertificateEntry(alias: String): Boolean = false
+        override fun engineGetCertificateAlias(cert: Certificate): String? = null
+        override fun engineStore(stream: OutputStream?, password: CharArray?) = Unit
+        override fun engineLoad(stream: InputStream?, password: CharArray?) = Unit
+    }
+
+    companion object {
+        private const val PROVIDER_NAME = "AndroidKeyStore"
+    }
+}
````
