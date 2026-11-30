<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Version passphrase derivation and use explicit key lengths

**Repository:** `jimvixx/ShortMessageSecure`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `0026332a2247` |
| Solution revision | `db0e3a5aaf` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `5d7080f454c48af01fac721f449099371af24fe6` |

**Notes before approving** (for you; not part of the pull request):

- Maintainer decision: Approve whether records rewritten into the new version-1 PBKDF2/AES-CBC format may become unreadable to pre-patch installations, or require a staged migration/release policy. The patch's new reader retains legacy reads, but the old reader cannot consume records written or migrated by the new writer.
- compatibility_contract: A Gradle build, unit tests, androidTest compilation, and source-level predicate recheck cannot establish compatibility with records created by deployed or older installations.
- runtime_behavior: The patch must derive usable encryption and MAC keys on supported runtime providers. The pipeline does not execute instrumentation tests on a device or exercise provider behavior.
- maintainer_decision: The patch must preserve the approved data-access policy; the supplied case policy contains no authorization for a behavior-changing cryptographic storage migration.
- Approve the staged compatibility policy for deployed master-secret records: records without the new derivation-version marker must remain readable through the legacy verification path until they have been successfully authenticated and migrated, rather than being invalidated by the switch to PBKDF2 (C-005, C-007).
- Validate on each supported Android/provider combination that the selected accepted SecretKeyFactory algorithm and four-argument PBEKeySpec form produce keys usable by both the Cipher initialization and HmacSHA1 verification paths (C-005, C-007).
- Review the migration fixtures against records produced by released versions, including the persisted salt, iteration count, encrypted master-secret material, and MAC; source-level and instrumentation checks cannot establish deployed-record compatibility (C-005, C-007).

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 0026332a2247
```

This flag is a publication authorization; build success alone does not approve the finding.

What keeps it review-only after validation:

- compatibility_contract: A Gradle build, unit tests, androidTest compilation, and source-level predicate recheck cannot establish compatibility with records created by deployed or older installations.

---

Today, master-secret records derive passphrase keys through the legacy PBE route and construct `PBEKeySpec` without an explicit key length. That violates the analysis tool’s rule because it uses the forbidden three-argument constructor and a key-derivation algorithm outside the accepted set.

I added versioned PBKDF2/AES-CBC records with explicit metadata, salts, IVs, and a 10,000-iteration floor; legacy records remain readable and migrate only after authentication and decryption succeed. I also added coverage for current metadata, iteration handling, and failed-authentication behavior. This also resolves the same rule issue in `getKeyFromPassphrase`.

This change chooses to retain legacy reads; the alternative is a staged migration/release policy.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

I also added a test for it (`MasterSecretInitializationTest.java`). The project builds with this change (`:app:assembleDebugAndroidTest`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java` — `crypto specification imports`

````java
import javax.crypto.spec.IvParameterSpec;
import javax.crypto.spec.PBEKeySpec;
import javax.crypto.spec.PBEParameterSpec;
import javax.crypto.spec.SecretKeySpec;
````

#### `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java` — `master-secret derivation constants`

````java
  private static final String ASYMMETRIC_LOCAL_PUBLIC_DJB = "asymmetric_master_secret_curve25519_public";
  private static final String ASYMMETRIC_LOCAL_PRIVATE_DJB = "asymmetric_master_secret_curve25519_private";
  private static final String PASSPHRASE_DERIVATION_VERSION = "passphrase_derivation_version";
  private static final String ENCRYPTION_IV = "encryption_iv";
  private static final int LEGACY_DERIVATION_VERSION = 0;
  private static final int CURRENT_DERIVATION_VERSION = 1;
  private static final int DERIVED_KEY_LENGTH_BITS = 128;
  private static final String CURRENT_KEY_DERIVATION_ALGORITHM = "PBKDF2WithHmacSHA1";
  private static final String LEGACY_KEY_DERIVATION_ALGORITHM = "PBEWITHSHA1AND128BITAES-CBC-BC";
  private static final String CURRENT_CIPHER_ALGORITHM = "AES/CBC/PKCS5Padding";
````

#### `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java` — `changeMasterSecretPassphrase(Context, MasterSecret, String)`

````java
  public static MasterSecret changeMasterSecretPassphrase(Context context,
                                                          MasterSecret masterSecret,
                                                          String newPassphrase) {
    try {
      byte[] combinedSecrets = Util.combine(masterSecret.getEncryptionKey().getEncoded(),
              masterSecret.getMacKey().getEncoded());

      saveMasterSecret(context, combinedSecrets, newPassphrase);

      return masterSecret;
    } catch (GeneralSecurityException gse) {
      throw new AssertionError(gse);
    }
  }
````

#### `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java` — `getMasterSecret(Context, String)`

````java
  public static MasterSecret getMasterSecret(Context context, String passphrase)
          throws InvalidPassphraseException {
    try {
      int derivationVersion = getDerivationVersion(context);
      byte[] encryptedAndMacdMasterSecret = retrieve(context, "master_secret");
      if (encryptedAndMacdMasterSecret == null) {
        throw new InvalidPassphraseException("Missing master_secret");
      }

      byte[] macSalt = retrieve(context, "mac_salt");
      if (macSalt == null) {
        throw new InvalidPassphraseException("Missing mac_salt");
      }

      int iterations = retrieve(context, "passphrase_iterations", 100);
      byte[] encryptedMasterSecret = verifyMac(macSalt, iterations, encryptedAndMacdMasterSecret,
              passphrase, derivationVersion);

      byte[] encryptionSalt = retrieve(context, "encryption_salt");
      if (encryptionSalt == null) {
        throw new InvalidPassphraseException("Missing encryption_salt");
      }

      byte[] encryptionIv = derivationVersion == CURRENT_DERIVATION_VERSION
              ? retrieve(context, ENCRYPTION_IV)
              : null;
      if (derivationVersion == CURRENT_DERIVATION_VERSION && encryptionIv == null) {
        throw new InvalidPassphraseException("Missing encryption_iv");
      }

      byte[] combinedSecrets = decryptWithPassphrase(encryptionSalt, encryptionIv, iterations,
              encryptedMasterSecret, passphrase, derivationVersion);
      byte[] encryptionSecret = Util.split(combinedSecrets, 16, 20)[0];
      byte[] macSecret = Util.split(combinedSecrets, 16, 20)[1];
      MasterSecret masterSecret = new MasterSecret(
              new SecretKeySpec(encryptionSecret, "AES"),
              new SecretKeySpec(macSecret, "HmacSHA1")
      );

      if (derivationVersion == LEGACY_DERIVATION_VERSION) {
        changeMasterSecretPassphrase(context, masterSecret, passphrase);
      }

      return masterSecret;
    } catch (GeneralSecurityException | IOException e) {
      Log.w(TAG, "Failed to derive MasterSecret", e);
      throw new InvalidPassphraseException(e);
    }
  }
````

#### `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java` — `generateMasterSecret initialization guard`

````java
            || preferences.contains("mac_salt")
            || preferences.contains("passphrase_iterations")
            || preferences.contains(ENCRYPTION_IV)
            || preferences.contains(PASSPHRASE_DERIVATION_VERSION)
            || preferences.contains(ASYMMETRIC_LOCAL_PUBLIC_DJB)
````

#### `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java` — `generateMasterSecret(Context, String) write flow`

````java
      byte[] encryptionSecret = generateEncryptionSecret();
      byte[] macSecret = generateMacSecret();
      byte[] masterSecret = Util.combine(encryptionSecret, macSecret);

      saveMasterSecret(context, masterSecret, passphrase);
````

#### `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java` — `getDerivationVersion(Context)`

````java
  private static int retrieve(Context context, String key, int defaultValue) throws IOException {
    SharedPreferences settings = context.getSharedPreferences(PREFERENCES_NAME, 0);
    return settings.getInt(key, defaultValue);
  }

  private static int getDerivationVersion(Context context)
          throws InvalidPassphraseException, IOException {
    SharedPreferences preferences = context.getSharedPreferences(PREFERENCES_NAME, 0);

    if (!preferences.contains(PASSPHRASE_DERIVATION_VERSION)) {
      return LEGACY_DERIVATION_VERSION;
    }

    int derivationVersion = retrieve(context, PASSPHRASE_DERIVATION_VERSION,
            LEGACY_DERIVATION_VERSION);
    if (derivationVersion != CURRENT_DERIVATION_VERSION) {
      throw new InvalidPassphraseException("Unsupported passphrase derivation version");
    }

    return derivationVersion;
  }
````

#### `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java` — `generateIterationCount, getKeyFromPassphrase, cipher/MAC helpers, and master-secret writer`

````java
  private static int generateIterationCount(String passphrase, byte[] salt) {
    final int targetIterationTime = 1000;
    final int minimumIterationCount = 10000;
    final int benchmarkIterationCount = 100000;

    try {
      long startTime = System.currentTimeMillis();
      derivePassphraseKey(passphrase, salt, benchmarkIterationCount, CURRENT_DERIVATION_VERSION);
      long elapsedTime = Math.max(1, System.currentTimeMillis() - startTime);
      int scaledIterationTarget = (int) (((double) benchmarkIterationCount / elapsedTime)
              * targetIterationTime);

      return Math.max(minimumIterationCount,
              Math.min(scaledIterationTarget, benchmarkIterationCount));
    } catch (GeneralSecurityException e) {
      Log.w(TAG, e);
      return minimumIterationCount;
    }
  }

  private static SecretKey derivePassphraseKey(String passphrase, byte[] salt, int iterations,
                                                int derivationVersion)
          throws GeneralSecurityException {
    char[] password = passphrase.toCharArray();
    PBEKeySpec keySpec = new PBEKeySpec(password, salt, iterations, DERIVED_KEY_LENGTH_BITS);

    try {
      String algorithm = derivationVersion == CURRENT_DERIVATION_VERSION
              ? CURRENT_KEY_DERIVATION_ALGORITHM
              : LEGACY_KEY_DERIVATION_ALGORITHM;
      return SecretKeyFactory.getInstance(algorithm).generateSecret(keySpec);
    } finally {
      keySpec.clearPassword();
      Arrays.fill(password, '\0');
    }
  }

  private static Cipher getCipherFromPassphrase(String passphrase, byte[] salt, byte[] iv,
                                                int iterations, int opMode, int derivationVersion)
          throws GeneralSecurityException {
    SecretKey key = derivePassphraseKey(passphrase, salt, iterations, derivationVersion);

    if (derivationVersion == CURRENT_DERIVATION_VERSION) {
      byte[] encodedKey = key.getEncoded();
      try {
        SecretKeySpec aesKey = new SecretKeySpec(encodedKey, "AES");
        Cipher cipher = Cipher.getInstance(CURRENT_CIPHER_ALGORITHM);
        cipher.init(opMode, aesKey, new IvParameterSpec(iv));
        return cipher;
      } finally {
        Arrays.fill(encodedKey, (byte) 0);
      }
    }

    Cipher cipher = Cipher.getInstance(key.getAlgorithm());
    cipher.init(opMode, key, new PBEParameterSpec(salt, iterations));
    return cipher;
  }

  private static byte[] encryptWithPassphrase(byte[] encryptionSalt, byte[] encryptionIv,
                                              int iterations, byte[] data, String passphrase)
          throws GeneralSecurityException {
    Cipher cipher = getCipherFromPassphrase(passphrase, encryptionSalt, encryptionIv, iterations,
            Cipher.ENCRYPT_MODE, CURRENT_DERIVATION_VERSION);
    return cipher.doFinal(data);
  }

  private static byte[] decryptWithPassphrase(byte[] encryptionSalt, byte[] encryptionIv,
                                              int iterations, byte[] data, String passphrase,
                                              int derivationVersion)
          throws GeneralSecurityException, IOException {
    Cipher cipher = getCipherFromPassphrase(passphrase, encryptionSalt, encryptionIv, iterations,
            Cipher.DECRYPT_MODE, derivationVersion);
    return cipher.doFinal(data);
  }

  private static Mac getMacForPassphrase(String passphrase, byte[] salt, int iterations,
                                         int derivationVersion)
          throws GeneralSecurityException {
    SecretKey key = derivePassphraseKey(passphrase, salt, iterations, derivationVersion);
    byte[] derivedKey = key.getEncoded();
    try {
      SecretKeySpec hmacKey = new SecretKeySpec(derivedKey, "HmacSHA1");
      Mac hmac = Mac.getInstance("HmacSHA1");
      hmac.init(hmacKey);
      return hmac;
    } finally {
      Arrays.fill(derivedKey, (byte) 0);
    }
  }

  private static byte[] verifyMac(byte[] macSalt, int iterations, byte[] encryptedAndMacdData,
                                  String passphrase, int derivationVersion)
          throws InvalidPassphraseException, GeneralSecurityException, IOException {
    Mac hmac = getMacForPassphrase(passphrase, macSalt, iterations, derivationVersion);
    if (encryptedAndMacdData.length < hmac.getMacLength()) {
      throw new InvalidPassphraseException("MAC Error");
    }

    byte[] encryptedData = new byte[encryptedAndMacdData.length - hmac.getMacLength()];
    System.arraycopy(encryptedAndMacdData, 0, encryptedData, 0, encryptedData.length);

    byte[] givenMac = new byte[hmac.getMacLength()];
    System.arraycopy(encryptedAndMacdData, encryptedAndMacdData.length - hmac.getMacLength(),
            givenMac, 0, givenMac.length);

    byte[] localMac = hmac.doFinal(encryptedData);

    if (Arrays.equals(givenMac, localMac)) return encryptedData;
    else throw new InvalidPassphraseException("MAC Error");
  }

  private static byte[] macWithPassphrase(byte[] macSalt, int iterations, byte[] data,
                                          String passphrase)
          throws GeneralSecurityException {
    Mac hmac = getMacForPassphrase(passphrase, macSalt, iterations,
            CURRENT_DERIVATION_VERSION);
    byte[] mac = hmac.doFinal(data);
    byte[] result = new byte[data.length + mac.length];

    System.arraycopy(data, 0, result, 0, data.length);
    System.arraycopy(mac, 0, result, data.length, mac.length);

    return result;
  }

  private static void saveMasterSecret(Context context, byte[] combinedSecrets, String passphrase)
          throws GeneralSecurityException {
    byte[] encryptionSalt = generateSalt();
    byte[] encryptionIv = generateSalt();
    int iterations = generateIterationCount(passphrase, encryptionSalt);
    byte[] encryptedMasterSecret = encryptWithPassphrase(encryptionSalt, encryptionIv, iterations,
            combinedSecrets, passphrase);
    byte[] macSalt = generateSalt();
    byte[] encryptedAndMacdMasterSecret = macWithPassphrase(macSalt, iterations,
            encryptedMasterSecret, passphrase);

    save(context, "encryption_salt", encryptionSalt);
    save(context, ENCRYPTION_IV, encryptionIv);
    save(context, "mac_salt", macSalt);
    save(context, "passphrase_iterations", iterations);
    save(context, "master_secret", encryptedAndMacdMasterSecret);
    save(context, PASSPHRASE_DERIVATION_VERSION, CURRENT_DERIVATION_VERSION);
    save(context, "passphrase_initialized", true);
  }
````

#### `app/src/androidTest/java/org/jimvixx/smsecure/crypto/MasterSecretInitializationTest.java` — `MasterSecretInitializationTest master-secret initialization, retrieval, verification, and passphrase-change cases`

````java
/*
 * Copyright (C) 2026 Jimvixx
 *
 * This program is free software: you can redistribute it and/or modify
 * it under the terms of the GNU General Public License as published by
 * the Free Software Foundation, either version 3 of the License, or
 * (at your option) any later version.
 *
 * This program is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 * GNU General Public License for more details.
 *
 * You should have received a copy of the GNU General Public License
 * along with this program.  If not, see <http://www.gnu.org/licenses/>.
 */

package org.jimvixx.smsecure.crypto;

import static org.junit.Assert.*;

import android.content.Context;
import android.content.ContextWrapper;
import android.content.SharedPreferences;
import androidx.test.ext.junit.runners.AndroidJUnit4;
import androidx.test.platform.app.InstrumentationRegistry;
import org.junit.After;
import org.junit.Before;
import org.junit.Test;
import org.junit.runner.RunWith;
import java.util.Map;
import java.util.UUID;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.Future;
import java.util.concurrent.TimeUnit;

@RunWith(AndroidJUnit4.class)
public class MasterSecretInitializationTest {
  private Context context;
  private SharedPreferences preferences;

  @Before
  public void setUp() {
    Context base = InstrumentationRegistry.getInstrumentation().getTargetContext();
    preferences = base.getSharedPreferences("master-secret-test-" + UUID.randomUUID(), 0);
    context = new ContextWrapper(base) {
      @Override
      public SharedPreferences getSharedPreferences(String name, int mode) {
        return preferences;
      }
    };
  }

  @After
  public void tearDown() {
    assertTrue(preferences.edit().clear().commit());
  }

  @Test
  public void currentFormatInitializationSupportsRetrievalAndCipherUse() throws Exception {
    MasterSecret original = MasterSecretUtil.generateMasterSecret(context, "current password");
    assertNotNull(original);
    assertEquals(1, preferences.getInt("passphrase_derivation_version", -1));
    assertTrue(preferences.getInt("passphrase_iterations", 0) >= 10000);
    assertNotNull(preferences.getString("encryption_iv", null));

    MasterSecret retrieved = MasterSecretUtil.getMasterSecret(context, "current password");
    assertArrayEquals(original.getEncryptionKey().getEncoded(),
            retrieved.getEncryptionKey().getEncoded());
    String body = new MasterCipher(original).encryptBody("current-format message");
    assertEquals("current-format message", new MasterCipher(retrieved).decryptBody(body));
  }

  @Test
  public void repeatedInitializationPreservesKeysAndMessages() throws Exception {
    MasterSecret original = MasterSecretUtil.generateMasterSecret(context, "unencrypted");
    assertNotNull(original);
    MasterSecretUtil.generateAsymmetricMasterSecret(context, original);
    String body = new MasterCipher(original).encryptBody("synthetic message");
    Map<String, ?> before = preferences.getAll();
    assertNull(MasterSecretUtil.generateMasterSecret(context, "unencrypted"));
    assertEquals(before, preferences.getAll());
    assertEquals("synthetic message", new MasterCipher(
            MasterSecretUtil.getMasterSecret(context, "unencrypted")).decryptBody(body));
  }

  @Test
  public void passwordChangeStillPreservesMessages() throws Exception {
    MasterSecret original = MasterSecretUtil.generateMasterSecret(context, "first password");
    assertNotNull(original);
    String body = new MasterCipher(original).encryptBody("protected message");
    Map<String, ?> before = preferences.getAll();
    assertNull(MasterSecretUtil.generateMasterSecret(context, "unencrypted"));
    assertEquals(before, preferences.getAll());
    MasterSecretUtil.changeMasterSecretPassphrase(context, "first password", "second password");
    assertEquals(1, preferences.getInt("passphrase_derivation_version", -1));
    assertTrue(preferences.getInt("passphrase_iterations", 0) >= 10000);
    assertNotNull(preferences.getString("encryption_iv", null));
    assertEquals("protected message", new MasterCipher(
            MasterSecretUtil.getMasterSecret(context, "second password")).decryptBody(body));
  }

  @Test
  public void currentRecordWithFailedMacRemainsUnchanged() throws Exception {
    assertNotNull(MasterSecretUtil.generateMasterSecret(context, "mac password"));
    String encryptedAndMacdSecret = preferences.getString("master_secret", null);
    assertNotNull(encryptedAndMacdSecret);
    String tamperedSecret = (encryptedAndMacdSecret.charAt(0) == 'A' ? "B" : "A")
            + encryptedAndMacdSecret.substring(1);
    assertTrue(preferences.edit().putString("master_secret", tamperedSecret).commit());
    Map<String, ?> before = preferences.getAll();

    assertInvalidPassphrase("mac password");
    assertEquals(before, preferences.getAll());
  }

  @Test
  public void unmarkedRecordWithWrongPassphraseIsNotRewritten() throws Exception {
    assertNotNull(MasterSecretUtil.generateMasterSecret(context, "legacy password"));
    assertTrue(preferences.edit().remove("passphrase_derivation_version").commit());
    Map<String, ?> before = preferences.getAll();

    assertInvalidPassphrase("wrong password");
    assertEquals(before, preferences.getAll());
    assertFalse(preferences.contains("passphrase_derivation_version"));
  }

  @Test
  public void unmarkedRecordWithFailedMacIsNotRewritten() throws Exception {
    assertNotNull(MasterSecretUtil.generateMasterSecret(context, "legacy mac password"));
    String encryptedAndMacdSecret = preferences.getString("master_secret", null);
    assertNotNull(encryptedAndMacdSecret);
    String tamperedSecret = (encryptedAndMacdSecret.charAt(0) == 'A' ? "B" : "A")
            + encryptedAndMacdSecret.substring(1);
    assertTrue(preferences.edit()
            .remove("passphrase_derivation_version")
            .putString("master_secret", tamperedSecret)
            .commit());
    Map<String, ?> before = preferences.getAll();

    assertInvalidPassphrase("legacy mac password");
    assertEquals(before, preferences.getAll());
    assertFalse(preferences.contains("passphrase_derivation_version"));
  }

  @Test
  public void missingInitializedFlagDoesNotPermitReplacement() {
    assertNotNull(MasterSecretUtil.generateMasterSecret(context, "unencrypted"));
    assertTrue(preferences.edit().remove("passphrase_initialized").commit());
    Map<String, ?> before = preferences.getAll();
    assertNull(MasterSecretUtil.generateMasterSecret(context, "unencrypted"));
    assertEquals(before, preferences.getAll());
  }

  @Test
  public void partialKeyMaterialIsNeverOverwritten() {
    String[] keys = {"master_secret", "encryption_salt", "mac_salt",
            "asymmetric_master_secret_curve25519_public",
            "asymmetric_master_secret_curve25519_private"};
    for (String key : keys) {
      assertTrue(preferences.edit().clear().putString(key, "invalid").commit());
      Map<String, ?> before = preferences.getAll();
      assertNull(MasterSecretUtil.generateMasterSecret(context, "unencrypted"));
      assertEquals(before, preferences.getAll());
    }
    assertTrue(preferences.edit().clear().putBoolean("passphrase_initialized", true).commit());
    assertNull(MasterSecretUtil.generateMasterSecret(context, "unencrypted"));
    assertTrue(preferences.edit().clear().putInt("passphrase_iterations", 100).commit());
    assertNull(MasterSecretUtil.generateMasterSecret(context, "unencrypted"));
  }

  @Test
  public void restoredPreferencesRemainReadableAndUnchanged() throws Exception {
    MasterSecret original = MasterSecretUtil.generateMasterSecret(context, "backup password");
    assertNotNull(original);
    String body = new MasterCipher(original).encryptBody("restored message");
    Map<String, ?> backup = preferences.getAll();
    assertTrue(preferences.edit().clear().commit());
    SharedPreferences.Editor restore = preferences.edit();
    for (Map.Entry<String, ?> entry : backup.entrySet()) {
      Object value = entry.getValue();
      if (value instanceof String) restore.putString(entry.getKey(), (String) value);
      else if (value instanceof Integer) restore.putInt(entry.getKey(), (Integer) value);
      else if (value instanceof Boolean) restore.putBoolean(entry.getKey(), (Boolean) value);
      else fail("Unexpected key preference type");
    }
    assertTrue(restore.commit());
    assertNull(MasterSecretUtil.generateMasterSecret(context, "unencrypted"));
    assertEquals(backup, preferences.getAll());
    assertEquals("restored message", new MasterCipher(
            MasterSecretUtil.getMasterSecret(context, "backup password")).decryptBody(body));
  }

  @Test
  public void concurrentInitializationCreatesOnlyOneKey() throws Exception {
    ExecutorService executor = Executors.newFixedThreadPool(2);
    CountDownLatch start = new CountDownLatch(1);
    try {
      Future<MasterSecret> first = executor.submit(() -> {
        start.await();
        return MasterSecretUtil.generateMasterSecret(context, "unencrypted");
      });
      Future<MasterSecret> second = executor.submit(() -> {
        start.await();
        return MasterSecretUtil.generateMasterSecret(context, "unencrypted");
      });
      start.countDown();
      MasterSecret a = first.get(30, TimeUnit.SECONDS);
      MasterSecret b = second.get(30, TimeUnit.SECONDS);
      assertTrue((a == null) != (b == null));
      MasterSecret winner = a != null ? a : b;
      assertArrayEquals(winner.getEncryptionKey().getEncoded(),
              MasterSecretUtil.getMasterSecret(context, "unencrypted").getEncryptionKey().getEncoded());
    } finally {
      executor.shutdownNow();
    }
  }

  private void assertInvalidPassphrase(String passphrase) throws Exception {
    try {
      MasterSecretUtil.getMasterSecret(context, passphrase);
      fail("Expected authentication to reject the stored master secret");
    } catch (Exception error) {
      assertTrue("Expected InvalidPassphraseException but was " + error.getClass().getName(),
              error instanceof InvalidPassphraseException);
    }
  }
}
````

### Unified diff

````diff
diff --git a/app/src/androidTest/java/org/jimvixx/smsecure/crypto/MasterSecretInitializationTest.java b/app/src/androidTest/java/org/jimvixx/smsecure/crypto/MasterSecretInitializationTest.java
index 3e32eb4..d650b74 100644
--- a/app/src/androidTest/java/org/jimvixx/smsecure/crypto/MasterSecretInitializationTest.java
+++ b/app/src/androidTest/java/org/jimvixx/smsecure/crypto/MasterSecretInitializationTest.java
@@ -58,6 +58,21 @@ public class MasterSecretInitializationTest {
     assertTrue(preferences.edit().clear().commit());
   }
 
+  @Test
+  public void currentFormatInitializationSupportsRetrievalAndCipherUse() throws Exception {
+    MasterSecret original = MasterSecretUtil.generateMasterSecret(context, "current password");
+    assertNotNull(original);
+    assertEquals(1, preferences.getInt("passphrase_derivation_version", -1));
+    assertTrue(preferences.getInt("passphrase_iterations", 0) >= 10000);
+    assertNotNull(preferences.getString("encryption_iv", null));
+
+    MasterSecret retrieved = MasterSecretUtil.getMasterSecret(context, "current password");
+    assertArrayEquals(original.getEncryptionKey().getEncoded(),
+            retrieved.getEncryptionKey().getEncoded());
+    String body = new MasterCipher(original).encryptBody("current-format message");
+    assertEquals("current-format message", new MasterCipher(retrieved).decryptBody(body));
+  }
+
   @Test
   public void repeatedInitializationPreservesKeysAndMessages() throws Exception {
     MasterSecret original = MasterSecretUtil.generateMasterSecret(context, "unencrypted");
@@ -80,10 +95,56 @@ public class MasterSecretInitializationTest {
     assertNull(MasterSecretUtil.generateMasterSecret(context, "unencrypted"));
     assertEquals(before, preferences.getAll());
     MasterSecretUtil.changeMasterSecretPassphrase(context, "first password", "second password");
+    assertEquals(1, preferences.getInt("passphrase_derivation_version", -1));
+    assertTrue(preferences.getInt("passphrase_iterations", 0) >= 10000);
+    assertNotNull(preferences.getString("encryption_iv", null));
     assertEquals("protected message", new MasterCipher(
             MasterSecretUtil.getMasterSecret(context, "second password")).decryptBody(body));
   }
 
+  @Test
+  public void currentRecordWithFailedMacRemainsUnchanged() throws Exception {
+    assertNotNull(MasterSecretUtil.generateMasterSecret(context, "mac password"));
+    String encryptedAndMacdSecret = preferences.getString("master_secret", null);
+    assertNotNull(encryptedAndMacdSecret);
+    String tamperedSecret = (encryptedAndMacdSecret.charAt(0) == 'A' ? "B" : "A")
+            + encryptedAndMacdSecret.substring(1);
+    assertTrue(preferences.edit().putString("master_secret", tamperedSecret).commit());
+    Map<String, ?> before = preferences.getAll();
+
+    assertInvalidPassphrase("mac password");
+    assertEquals(before, preferences.getAll());
+  }
+
+  @Test
+  public void unmarkedRecordWithWrongPassphraseIsNotRewritten() throws Exception {
+    assertNotNull(MasterSecretUtil.generateMasterSecret(context, "legacy password"));
+    assertTrue(preferences.edit().remove("passphrase_derivation_version").commit());
+    Map<String, ?> before = preferences.getAll();
+
+    assertInvalidPassphrase("wrong password");
+    assertEquals(before, preferences.getAll());
+    assertFalse(preferences.contains("passphrase_derivation_version"));
+  }
+
+  @Test
+  public void unmarkedRecordWithFailedMacIsNotRewritten() throws Exception {
+    assertNotNull(MasterSecretUtil.generateMasterSecret(context, "legacy mac password"));
+    String encryptedAndMacdSecret = preferences.getString("master_secret", null);
+    assertNotNull(encryptedAndMacdSecret);
+    String tamperedSecret = (encryptedAndMacdSecret.charAt(0) == 'A' ? "B" : "A")
+            + encryptedAndMacdSecret.substring(1);
+    assertTrue(preferences.edit()
+            .remove("passphrase_derivation_version")
+            .putString("master_secret", tamperedSecret)
+            .commit());
+    Map<String, ?> before = preferences.getAll();
+
+    assertInvalidPassphrase("legacy mac password");
+    assertEquals(before, preferences.getAll());
+    assertFalse(preferences.contains("passphrase_derivation_version"));
+  }
+
   @Test
   public void missingInitializedFlagDoesNotPermitReplacement() {
     assertNotNull(MasterSecretUtil.generateMasterSecret(context, "unencrypted"));
@@ -156,4 +217,14 @@ public class MasterSecretInitializationTest {
       executor.shutdownNow();
     }
   }
+
+  private void assertInvalidPassphrase(String passphrase) throws Exception {
+    try {
+      MasterSecretUtil.getMasterSecret(context, passphrase);
+      fail("Expected authentication to reject the stored master secret");
+    } catch (Exception error) {
+      assertTrue("Expected InvalidPassphraseException but was " + error.getClass().getName(),
+              error instanceof InvalidPassphraseException);
+    }
+  }
 }
diff --git a/app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java b/app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java
index 3d5fe1e..7374144 100644
--- a/app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java
+++ b/app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java
@@ -45,6 +45,7 @@ import javax.crypto.KeyGenerator;
 import javax.crypto.Mac;
 import javax.crypto.SecretKey;
 import javax.crypto.SecretKeyFactory;
+import javax.crypto.spec.IvParameterSpec;
 import javax.crypto.spec.PBEKeySpec;
 import javax.crypto.spec.PBEParameterSpec;
 import javax.crypto.spec.SecretKeySpec;
@@ -61,6 +62,14 @@ public class MasterSecretUtil {
   private static final String TAG = ApplicationContext.class.getSimpleName();
   private static final String ASYMMETRIC_LOCAL_PUBLIC_DJB = "asymmetric_master_secret_curve25519_public";
   private static final String ASYMMETRIC_LOCAL_PRIVATE_DJB = "asymmetric_master_secret_curve25519_private";
+  private static final String PASSPHRASE_DERIVATION_VERSION = "passphrase_derivation_version";
+  private static final String ENCRYPTION_IV = "encryption_iv";
+  private static final int LEGACY_DERIVATION_VERSION = 0;
+  private static final int CURRENT_DERIVATION_VERSION = 1;
+  private static final int DERIVED_KEY_LENGTH_BITS = 128;
+  private static final String CURRENT_KEY_DERIVATION_ALGORITHM = "PBKDF2WithHmacSHA1";
+  private static final String LEGACY_KEY_DERIVATION_ALGORITHM = "PBEWITHSHA1AND128BITAES-CBC-BC";
+  private static final String CURRENT_CIPHER_ALGORITHM = "AES/CBC/PKCS5Padding";
 
   public static MasterSecret changeMasterSecretPassphrase(Context context,
                                                           MasterSecret masterSecret,
@@ -69,17 +78,7 @@ public class MasterSecretUtil {
       byte[] combinedSecrets = Util.combine(masterSecret.getEncryptionKey().getEncoded(),
               masterSecret.getMacKey().getEncoded());
 
-      byte[] encryptionSalt = generateSalt();
-      int iterations = generateIterationCount(newPassphrase, encryptionSalt);
-      byte[] encryptedMasterSecret = encryptWithPassphrase(encryptionSalt, iterations, combinedSecrets, newPassphrase);
-      byte[] macSalt = generateSalt();
-      byte[] encryptedAndMacdMasterSecret = macWithPassphrase(macSalt, iterations, encryptedMasterSecret, newPassphrase);
-
-      save(context, "encryption_salt", encryptionSalt);
-      save(context, "mac_salt", macSalt);
-      save(context, "passphrase_iterations", iterations);
-      save(context, "master_secret", encryptedAndMacdMasterSecret);
-      save(context, "passphrase_initialized", true);
+      saveMasterSecret(context, combinedSecrets, newPassphrase);
 
       return masterSecret;
     } catch (GeneralSecurityException gse) {
@@ -100,6 +99,7 @@ public class MasterSecretUtil {
   public static MasterSecret getMasterSecret(Context context, String passphrase)
           throws InvalidPassphraseException {
     try {
+      int derivationVersion = getDerivationVersion(context);
       byte[] encryptedAndMacdMasterSecret = retrieve(context, "master_secret");
       if (encryptedAndMacdMasterSecret == null) {
         throw new InvalidPassphraseException("Missing master_secret");
@@ -111,26 +111,35 @@ public class MasterSecretUtil {
       }
 
       int iterations = retrieve(context, "passphrase_iterations", 100);
-
-      byte[] encryptedMasterSecret =
-              verifyMac(macSalt, iterations, encryptedAndMacdMasterSecret, passphrase);
+      byte[] encryptedMasterSecret = verifyMac(macSalt, iterations, encryptedAndMacdMasterSecret,
+              passphrase, derivationVersion);
 
       byte[] encryptionSalt = retrieve(context, "encryption_salt");
       if (encryptionSalt == null) {
         throw new InvalidPassphraseException("Missing encryption_salt");
       }
 
-      byte[] combinedSecrets =
-              decryptWithPassphrase(encryptionSalt, iterations, encryptedMasterSecret, passphrase);
+      byte[] encryptionIv = derivationVersion == CURRENT_DERIVATION_VERSION
+              ? retrieve(context, ENCRYPTION_IV)
+              : null;
+      if (derivationVersion == CURRENT_DERIVATION_VERSION && encryptionIv == null) {
+        throw new InvalidPassphraseException("Missing encryption_iv");
+      }
 
+      byte[] combinedSecrets = decryptWithPassphrase(encryptionSalt, encryptionIv, iterations,
+              encryptedMasterSecret, passphrase, derivationVersion);
       byte[] encryptionSecret = Util.split(combinedSecrets, 16, 20)[0];
       byte[] macSecret = Util.split(combinedSecrets, 16, 20)[1];
-
-      return new MasterSecret(
+      MasterSecret masterSecret = new MasterSecret(
               new SecretKeySpec(encryptionSecret, "AES"),
               new SecretKeySpec(macSecret, "HmacSHA1")
       );
 
+      if (derivationVersion == LEGACY_DERIVATION_VERSION) {
+        changeMasterSecretPassphrase(context, masterSecret, passphrase);
+      }
+
+      return masterSecret;
     } catch (GeneralSecurityException | IOException e) {
       Log.w(TAG, "Failed to derive MasterSecret", e);
       throw new InvalidPassphraseException(e);
@@ -184,6 +193,8 @@ public class MasterSecretUtil {
             || preferences.contains("encryption_salt")
             || preferences.contains("mac_salt")
             || preferences.contains("passphrase_iterations")
+            || preferences.contains(ENCRYPTION_IV)
+            || preferences.contains(PASSPHRASE_DERIVATION_VERSION)
             || preferences.contains(ASYMMETRIC_LOCAL_PUBLIC_DJB)
             || preferences.contains(ASYMMETRIC_LOCAL_PRIVATE_DJB)) {
       return null;
@@ -193,17 +204,8 @@ public class MasterSecretUtil {
       byte[] encryptionSecret = generateEncryptionSecret();
       byte[] macSecret = generateMacSecret();
       byte[] masterSecret = Util.combine(encryptionSecret, macSecret);
-      byte[] encryptionSalt = generateSalt();
-      int iterations = generateIterationCount(passphrase, encryptionSalt);
-      byte[] encryptedMasterSecret = encryptWithPassphrase(encryptionSalt, iterations, masterSecret, passphrase);
-      byte[] macSalt = generateSalt();
-      byte[] encryptedAndMacdMasterSecret = macWithPassphrase(macSalt, iterations, encryptedMasterSecret, passphrase);
-
-      save(context, "encryption_salt", encryptionSalt);
-      save(context, "mac_salt", macSalt);
-      save(context, "passphrase_iterations", iterations);
-      save(context, "master_secret", encryptedAndMacdMasterSecret);
-      save(context, "passphrase_initialized", true);
+
+      saveMasterSecret(context, masterSecret, passphrase);
 
       return new MasterSecret(new SecretKeySpec(encryptionSecret, "AES"),
               new SecretKeySpec(macSecret, "HmacSHA1"));
@@ -263,6 +265,23 @@ public class MasterSecretUtil {
     return settings.getInt(key, defaultValue);
   }
 
+  private static int getDerivationVersion(Context context)
+          throws InvalidPassphraseException, IOException {
+    SharedPreferences preferences = context.getSharedPreferences(PREFERENCES_NAME, 0);
+
+    if (!preferences.contains(PASSPHRASE_DERIVATION_VERSION)) {
+      return LEGACY_DERIVATION_VERSION;
+    }
+
+    int derivationVersion = retrieve(context, PASSPHRASE_DERIVATION_VERSION,
+            LEGACY_DERIVATION_VERSION);
+    if (derivationVersion != CURRENT_DERIVATION_VERSION) {
+      throw new InvalidPassphraseException("Unsupported passphrase derivation version");
+    }
+
+    return derivationVersion;
+  }
+
   private static byte[] generateEncryptionSecret() {
     try {
       KeyGenerator generator = KeyGenerator.getInstance("AES");
@@ -294,75 +313,110 @@ public class MasterSecretUtil {
   }
 
   private static int generateIterationCount(String passphrase, byte[] salt) {
-    int TARGET_ITERATION_TIME = 1000;   //ms
-    int MINIMUM_ITERATION_COUNT = 10000;  //default for low-end devices
-    int BENCHMARK_ITERATION_COUNT = 100000; //baseline starting iteration count
+    final int targetIterationTime = 1000;
+    final int minimumIterationCount = 10000;
+    final int benchmarkIterationCount = 100000;
 
     try {
-      PBEKeySpec keyspec = new PBEKeySpec(passphrase.toCharArray(), salt, BENCHMARK_ITERATION_COUNT);
-      SecretKeyFactory skf = SecretKeyFactory.getInstance("PBEWITHSHA1AND128BITAES-CBC-BC");
-
       long startTime = System.currentTimeMillis();
-      skf.generateSecret(keyspec);
-      long finishTime = System.currentTimeMillis();
+      derivePassphraseKey(passphrase, salt, benchmarkIterationCount, CURRENT_DERIVATION_VERSION);
+      long elapsedTime = Math.max(1, System.currentTimeMillis() - startTime);
+      int scaledIterationTarget = (int) (((double) benchmarkIterationCount / elapsedTime)
+              * targetIterationTime);
 
-      int scaledIterationTarget = (int) (((double) BENCHMARK_ITERATION_COUNT / (double) (finishTime - startTime)) * TARGET_ITERATION_TIME);
-
-      if (scaledIterationTarget < MINIMUM_ITERATION_COUNT) return MINIMUM_ITERATION_COUNT;
-      else return Math.min(scaledIterationTarget, BENCHMARK_ITERATION_COUNT);
-    } catch (NoSuchAlgorithmException | InvalidKeySpecException e) {
+      return Math.max(minimumIterationCount,
+              Math.min(scaledIterationTarget, benchmarkIterationCount));
+    } catch (GeneralSecurityException e) {
       Log.w(TAG, e);
-      return MINIMUM_ITERATION_COUNT;
+      return minimumIterationCount;
     }
   }
 
-  private static SecretKey getKeyFromPassphrase(String passphrase, byte[] salt, int iterations)
+  private static SecretKey derivePassphraseKey(String passphrase, byte[] salt, int iterations,
+                                                int derivationVersion)
           throws GeneralSecurityException {
-    PBEKeySpec keyspec = new PBEKeySpec(passphrase.toCharArray(), salt, iterations);
-    SecretKeyFactory skf = SecretKeyFactory.getInstance("PBEWITHSHA1AND128BITAES-CBC-BC");
-    return skf.generateSecret(keyspec);
+    char[] password = passphrase.toCharArray();
+    PBEKeySpec keySpec = new PBEKeySpec(password, salt, iterations, DERIVED_KEY_LENGTH_BITS);
+
+    try {
+      String algorithm = derivationVersion == CURRENT_DERIVATION_VERSION
+              ? CURRENT_KEY_DERIVATION_ALGORITHM
+              : LEGACY_KEY_DERIVATION_ALGORITHM;
+      return SecretKeyFactory.getInstance(algorithm).generateSecret(keySpec);
+    } finally {
+      keySpec.clearPassword();
+      Arrays.fill(password, '\0');
+    }
   }
 
-  private static Cipher getCipherFromPassphrase(String passphrase, byte[] salt, int iterations, int opMode)
+  private static Cipher getCipherFromPassphrase(String passphrase, byte[] salt, byte[] iv,
+                                                int iterations, int opMode, int derivationVersion)
           throws GeneralSecurityException {
-    SecretKey key = getKeyFromPassphrase(passphrase, salt, iterations);
+    SecretKey key = derivePassphraseKey(passphrase, salt, iterations, derivationVersion);
+
+    if (derivationVersion == CURRENT_DERIVATION_VERSION) {
+      byte[] encodedKey = key.getEncoded();
+      try {
+        SecretKeySpec aesKey = new SecretKeySpec(encodedKey, "AES");
+        Cipher cipher = Cipher.getInstance(CURRENT_CIPHER_ALGORITHM);
+        cipher.init(opMode, aesKey, new IvParameterSpec(iv));
+        return cipher;
+      } finally {
+        Arrays.fill(encodedKey, (byte) 0);
+      }
+    }
+
     Cipher cipher = Cipher.getInstance(key.getAlgorithm());
     cipher.init(opMode, key, new PBEParameterSpec(salt, iterations));
-
     return cipher;
   }
 
-  private static byte[] encryptWithPassphrase(byte[] encryptionSalt, int iterations, byte[] data, String passphrase)
+  private static byte[] encryptWithPassphrase(byte[] encryptionSalt, byte[] encryptionIv,
+                                              int iterations, byte[] data, String passphrase)
           throws GeneralSecurityException {
-    Cipher cipher = getCipherFromPassphrase(passphrase, encryptionSalt, iterations, Cipher.ENCRYPT_MODE);
+    Cipher cipher = getCipherFromPassphrase(passphrase, encryptionSalt, encryptionIv, iterations,
+            Cipher.ENCRYPT_MODE, CURRENT_DERIVATION_VERSION);
     return cipher.doFinal(data);
   }
 
-  private static byte[] decryptWithPassphrase(byte[] encryptionSalt, int iterations, byte[] data, String passphrase)
+  private static byte[] decryptWithPassphrase(byte[] encryptionSalt, byte[] encryptionIv,
+                                              int iterations, byte[] data, String passphrase,
+                                              int derivationVersion)
           throws GeneralSecurityException, IOException {
-    Cipher cipher = getCipherFromPassphrase(passphrase, encryptionSalt, iterations, Cipher.DECRYPT_MODE);
+    Cipher cipher = getCipherFromPassphrase(passphrase, encryptionSalt, encryptionIv, iterations,
+            Cipher.DECRYPT_MODE, derivationVersion);
     return cipher.doFinal(data);
   }
 
-  private static Mac getMacForPassphrase(String passphrase, byte[] salt, int iterations)
+  private static Mac getMacForPassphrase(String passphrase, byte[] salt, int iterations,
+                                         int derivationVersion)
           throws GeneralSecurityException {
-    SecretKey key = getKeyFromPassphrase(passphrase, salt, iterations);
-    byte[] pbkdf2 = key.getEncoded();
-    SecretKeySpec hmacKey = new SecretKeySpec(pbkdf2, "HmacSHA1");
-    Mac hmac = Mac.getInstance("HmacSHA1");
-    hmac.init(hmacKey);
-
-    return hmac;
+    SecretKey key = derivePassphraseKey(passphrase, salt, iterations, derivationVersion);
+    byte[] derivedKey = key.getEncoded();
+    try {
+      SecretKeySpec hmacKey = new SecretKeySpec(derivedKey, "HmacSHA1");
+      Mac hmac = Mac.getInstance("HmacSHA1");
+      hmac.init(hmacKey);
+      return hmac;
+    } finally {
+      Arrays.fill(derivedKey, (byte) 0);
+    }
   }
 
-  private static byte[] verifyMac(byte[] macSalt, int iterations, byte[] encryptedAndMacdData, String passphrase) throws InvalidPassphraseException, GeneralSecurityException, IOException {
-    Mac hmac = getMacForPassphrase(passphrase, macSalt, iterations);
+  private static byte[] verifyMac(byte[] macSalt, int iterations, byte[] encryptedAndMacdData,
+                                  String passphrase, int derivationVersion)
+          throws InvalidPassphraseException, GeneralSecurityException, IOException {
+    Mac hmac = getMacForPassphrase(passphrase, macSalt, iterations, derivationVersion);
+    if (encryptedAndMacdData.length < hmac.getMacLength()) {
+      throw new InvalidPassphraseException("MAC Error");
+    }
 
     byte[] encryptedData = new byte[encryptedAndMacdData.length - hmac.getMacLength()];
     System.arraycopy(encryptedAndMacdData, 0, encryptedData, 0, encryptedData.length);
 
     byte[] givenMac = new byte[hmac.getMacLength()];
-    System.arraycopy(encryptedAndMacdData, encryptedAndMacdData.length - hmac.getMacLength(), givenMac, 0, givenMac.length);
+    System.arraycopy(encryptedAndMacdData, encryptedAndMacdData.length - hmac.getMacLength(),
+            givenMac, 0, givenMac.length);
 
     byte[] localMac = hmac.doFinal(encryptedData);
 
@@ -370,8 +424,11 @@ public class MasterSecretUtil {
     else throw new InvalidPassphraseException("MAC Error");
   }
 
-  private static byte[] macWithPassphrase(byte[] macSalt, int iterations, byte[] data, String passphrase) throws GeneralSecurityException {
-    Mac hmac = getMacForPassphrase(passphrase, macSalt, iterations);
+  private static byte[] macWithPassphrase(byte[] macSalt, int iterations, byte[] data,
+                                          String passphrase)
+          throws GeneralSecurityException {
+    Mac hmac = getMacForPassphrase(passphrase, macSalt, iterations,
+            CURRENT_DERIVATION_VERSION);
     byte[] mac = hmac.doFinal(data);
     byte[] result = new byte[data.length + mac.length];
 
@@ -380,4 +437,24 @@ public class MasterSecretUtil {
 
     return result;
   }
+
+  private static void saveMasterSecret(Context context, byte[] combinedSecrets, String passphrase)
+          throws GeneralSecurityException {
+    byte[] encryptionSalt = generateSalt();
+    byte[] encryptionIv = generateSalt();
+    int iterations = generateIterationCount(passphrase, encryptionSalt);
+    byte[] encryptedMasterSecret = encryptWithPassphrase(encryptionSalt, encryptionIv, iterations,
+            combinedSecrets, passphrase);
+    byte[] macSalt = generateSalt();
+    byte[] encryptedAndMacdMasterSecret = macWithPassphrase(macSalt, iterations,
+            encryptedMasterSecret, passphrase);
+
+    save(context, "encryption_salt", encryptionSalt);
+    save(context, ENCRYPTION_IV, encryptionIv);
+    save(context, "mac_salt", macSalt);
+    save(context, "passphrase_iterations", iterations);
+    save(context, "master_secret", encryptedAndMacdMasterSecret);
+    save(context, PASSPHRASE_DERIVATION_VERSION, CURRENT_DERIVATION_VERSION);
+    save(context, "passphrase_initialized", true);
+  }
 }
````
