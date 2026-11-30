<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use explicit-length PBKDF2 for passphrase keys

**Repository:** `jimvixx/ShortMessageSecure`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `0026332a2247` |
| Solution revision | `18c8ab9daa` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `e633ed1a8650616d0e94fb3c8f8f21157bcaee18` |

**Notes before approving** (for you; not part of the pull request):

- Maintainer decision: SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256") is available in Android's platform providers only from API 26, but this module's minSdk is 24 and the app bundles no provider: on API 24-25 the call throws NoSuchAlgorithmException. Keep the new algorithm behind `Build.VERSION.SDK_INT >= 26` and the existing behaviour below that level (data written by the old path must keep reading there), or keep the change as it is and say that it needs minSdk 26, a decision for the maintainer.
- `REJECTS_CALLER_SUPPLIED_VALUE`: the patch makes the method reject values its callers may already pass -- a user setting, a stored record or a protocol field -- so existing users stop working: context: if (!legacyRecord && retrieve(context, PASSPHRASE_DERIVATION_VERSION, 0) != CURRENT_PASSPHRASE_DERIVATION_VERSION) -> throw new InvalidPassphraseException(                                           . Keep accepting the values existing callers supply (for example keep the old value working for stored data while new data uses a compliant one), or decide that no client-only fix is safe.
- `ALGORITHM_ABOVE_MIN_SDK`: SecretKeyFactory PBKDF2WithHmacSHA256: API 26+; minSdk 24
- compatibility_contract: A reviewer must verify that records already stored under encryption_salt, mac_salt, passphrase_iterations, and master_secret remain decryptable and MAC-verifiable after upgrade. The patch must retain a legacy reader or introduce self-identifying/versioned records; Gradle build, unit tests, and source recheck cannot establish compatibility with historical installed data absent from the test corpus.
- runtime_behavior: The selected allowlisted KDF, explicit key length, resulting key representation, Cipher initialization, and MAC initialization must work on supported Android/provider combinations. The pipeline does not run device or provider-matrix tests.
- analyzer_reconfirmation: The source-level recheck can confirm removal of the reported three-argument constructor, but the pipeline does not rerun the CrySL analyzer to confirm that the new PBEKeySpec provenance and the joint SecretKeyFactory protocol are accepted.
- Verify on representative installed-data fixtures that records containing encryption_salt, mac_salt, passphrase_iterations, and master_secret remain decryptable and MAC-verifiable after upgrade, including the emergency/passphrase-bypass value path (CLM-007, CLM-008).
- Run Android/provider integration coverage on supported deployments for PBKDF2WithHmacSHA256 with the explicit key length, conversion of the derived bytes to the existing Cipher and MAC key representations, Cipher initialization, and HMAC initialization (CLM-001, CLM-006, CLM-007).
- Rerun the CrySL/runtime analysis after the patch to confirm that neither the three-argument PBEKeySpec construction nor PBEWITHSHA1AND128BITAES-CBC-BC remains reachable at the reported derivation call, including the legacy-record compatibility branch (CLM-001, CLM-002, CLM-006).

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 0026332a2247
```

This flag is a publication authorization; build success alone does not approve the finding.

What keeps it review-only after validation:

- compatibility_contract: A reviewer must verify that records already stored under encryption_salt, mac_salt, passphrase_iterations, and master_secret remain decryptable and MAC-verifiable after upgrade. The patch must retain a legacy reader or introduce self-identifying/versioned records; Gradle build, unit tests, and source recheck cannot establish compatibility with historical installed data absent from the test corpus.

---

## Summary

Today, `MasterSecretUtil.getKeyFromPassphrase` derives passphrase keys for encrypting and authenticating the master secret. I found RVSec reporting the three-argument `PBEKeySpec(char[], byte[], int)` call on `PBEKeySpec` as forbidden, along with the `SecretKeyFactory` request for `PBEWITHSHA1AND128BITAES-CBC-BC`.

I replaced current derivation with explicit-length `PBKDF2WithHmacSHA256`, clear each `PBEKeySpec` password after use, and version newly written records. Existing records are authenticated and decrypted with the legacy reader before migration; rejected legacy credentials leave preferences unchanged. This also resolves the reported `SecretKeyFactory` call in `getKeyFromPassphrase`.

Android's built-in `SecretKeyFactory` offers `PBKDF2WithHmacSHA256` only from Android 8.0 (API 26), and the app's minSdk is 24: without a newer minSdk or the old algorithm kept below API 26, the call throws `NoSuchAlgorithmException` on Android 7.0 to 7.1. Which of those fits the app is your call.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

I also added a test for it (`MasterSecretInitializationTest.java`). The project builds with this change (`:app:assembleDebugAndroidTest`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.

## Checklist

- [ ] I read the contribution guidelines.
- [ ] I manually tested my changes on a device or emulator, where applicable.
- [ ] I updated `CHANGELOG.md` if the change affects users.
- [ ] I self-reviewed this pull request for correctness, formatting, and unintended changes.

## Testing

Built with `./gradlew assembleDebug`, `./gradlew :app:assembleDebugAndroidTest`. Added `MasterSecretInitializationTest.java`. Not run on a device or emulator.

## Notes

n/a
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java` — `crypto specification imports`

````java
import javax.crypto.spec.IvParameterSpec;
import javax.crypto.spec.PBEParameterSpec;
import javax.crypto.spec.SecretKeySpec;
````

#### `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java` — `master-secret derivation constants`

````java
  private static final String ASYMMETRIC_LOCAL_PUBLIC_DJB = "asymmetric_master_secret_curve25519_public";
  private static final String ASYMMETRIC_LOCAL_PRIVATE_DJB = "asymmetric_master_secret_curve25519_private";
  private static final String PASSPHRASE_DERIVATION_VERSION = "passphrase_derivation_version";
  private static final int CURRENT_PASSPHRASE_DERIVATION_VERSION = 1;
  private static final int DERIVED_KEY_LENGTH_BITS = 128;
  private static final String CURRENT_KEY_DERIVATION_ALGORITHM = "PBKDF2WithHmacSHA256";
  private static final String LEGACY_CIPHER_ALGORITHM = "PBEWITHSHA1AND128BITAES-CBC-BC";
````

#### `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java` — `changeMasterSecretPassphrase(Context, MasterSecret, String)`

````java
  public static MasterSecret changeMasterSecretPassphrase(Context context,
                                                          MasterSecret masterSecret,
                                                          String newPassphrase) {
    try {
      byte[] combinedSecrets = Util.combine(masterSecret.getEncryptionKey().getEncoded(),
              masterSecret.getMacKey().getEncoded());

      writeCurrentMasterSecret(context, combinedSecrets, newPassphrase);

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
      SharedPreferences preferences = context.getSharedPreferences(PREFERENCES_NAME, 0);
      boolean legacyRecord = !preferences.contains(PASSPHRASE_DERIVATION_VERSION);

      if (!legacyRecord && retrieve(context, PASSPHRASE_DERIVATION_VERSION, 0) != CURRENT_PASSPHRASE_DERIVATION_VERSION) {
        throw new InvalidPassphraseException("Unsupported passphrase derivation version");
      }

      byte[] encryptedAndMacdMasterSecret = retrieve(context, "master_secret");
      if (encryptedAndMacdMasterSecret == null) {
        throw new InvalidPassphraseException("Missing master_secret");
      }

      byte[] macSalt = retrieve(context, "mac_salt");
      if (macSalt == null) {
        throw new InvalidPassphraseException("Missing mac_salt");
      }

      int iterations = retrieve(context, "passphrase_iterations", 100);
      byte[] encryptedMasterSecret = legacyRecord
              ? verifyLegacyMac(macSalt, iterations, encryptedAndMacdMasterSecret, passphrase)
              : verifyMac(macSalt, iterations, encryptedAndMacdMasterSecret, passphrase);

      byte[] encryptionSalt = retrieve(context, "encryption_salt");
      if (encryptionSalt == null) {
        throw new InvalidPassphraseException("Missing encryption_salt");
      }

      byte[] combinedSecrets = legacyRecord
              ? decryptLegacyWithPassphrase(encryptionSalt, iterations, encryptedMasterSecret, passphrase)
              : decryptWithPassphrase(encryptionSalt, iterations, encryptedMasterSecret, passphrase);

      if (legacyRecord) {
        writeCurrentMasterSecret(context, combinedSecrets, passphrase);
      }

      byte[] encryptionSecret = Util.split(combinedSecrets, 16, 20)[0];
      byte[] macSecret = Util.split(combinedSecrets, 16, 20)[1];

      return new MasterSecret(
              new SecretKeySpec(encryptionSecret, "AES"),
              new SecretKeySpec(macSecret, "HmacSHA1")
      );

    } catch (GeneralSecurityException | IOException e) {
      Log.w(TAG, "Failed to derive MasterSecret", e);
      throw new InvalidPassphraseException(e);
    }
  }
````

#### `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java` — `generateMasterSecret(Context, String)`

````java
  /** Returns a new key only for uninitialized storage; never replaces existing key material. */
  public static synchronized MasterSecret generateMasterSecret(Context context, String passphrase) {
    SharedPreferences preferences = context.getSharedPreferences(PREFERENCES_NAME, 0);
    // Never replace existing or partially written key material during initialization.
    if (preferences.getBoolean("passphrase_initialized", false)
            || preferences.contains("master_secret")
            || preferences.contains("encryption_salt")
            || preferences.contains("mac_salt")
            || preferences.contains("passphrase_iterations")
            || preferences.contains(PASSPHRASE_DERIVATION_VERSION)
            || preferences.contains(ASYMMETRIC_LOCAL_PUBLIC_DJB)
            || preferences.contains(ASYMMETRIC_LOCAL_PRIVATE_DJB)) {
      return null;
    }

    try {
      byte[] encryptionSecret = generateEncryptionSecret();
      byte[] macSecret = generateMacSecret();
      byte[] masterSecret = Util.combine(encryptionSecret, macSecret);

      writeCurrentMasterSecret(context, masterSecret, passphrase);

      return new MasterSecret(new SecretKeySpec(encryptionSecret, "AES"),
              new SecretKeySpec(macSecret, "HmacSHA1"));
    } catch (GeneralSecurityException e) {
      Log.w(TAG, e);
      return null;
    }
  }
````

#### `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java` — `writeCurrentMasterSecret(Context, byte[], String)`

````java
  private static void save(Context context, String key, boolean value) {
    if (!context.getSharedPreferences(PREFERENCES_NAME, 0)
            .edit()
            .putBoolean(key, value)
            .commit()) {
      throw new AssertionError("failed to save a shared pref in MasterSecretUtil");
    }
  }

  private static void writeCurrentMasterSecret(Context context, byte[] masterSecret, String passphrase)
          throws GeneralSecurityException {
    byte[] encryptionSalt = generateSalt();
    int iterations = generateIterationCount(passphrase, encryptionSalt);
    byte[] encryptedMasterSecret = encryptWithPassphrase(encryptionSalt, iterations, masterSecret, passphrase);
    byte[] macSalt = generateSalt();
    byte[] encryptedAndMacdMasterSecret = macWithPassphrase(macSalt, iterations, encryptedMasterSecret, passphrase);

    SharedPreferences.Editor editor = context.getSharedPreferences(PREFERENCES_NAME, 0)
            .edit()
            .putString("encryption_salt", Base64.encodeBytes(encryptionSalt))
            .putString("mac_salt", Base64.encodeBytes(macSalt))
            .putInt("passphrase_iterations", iterations)
            .putString("master_secret", Base64.encodeBytes(encryptedAndMacdMasterSecret))
            .putBoolean("passphrase_initialized", true)
            .putInt(PASSPHRASE_DERIVATION_VERSION, CURRENT_PASSPHRASE_DERIVATION_VERSION);

    if (!editor.commit()) {
      throw new AssertionError("failed to save a shared pref in MasterSecretUtil");
    }
  }

  private static byte[] retrieve(Context context, String key) throws IOException {
````

#### `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java` — `generateIterationCount, getKeyFromPassphrase, getCipherFromPassphrase, getMacForPassphrase, and legacy derivation helpers`

````java
  private static int generateIterationCount(String passphrase, byte[] salt) {
    int TARGET_ITERATION_TIME = 1000;   //ms
    int MINIMUM_ITERATION_COUNT = 10000;  //default for low-end devices
    int BENCHMARK_ITERATION_COUNT = 100000; //baseline starting iteration count

    try {
      long startTime = System.currentTimeMillis();
      getKeyFromPassphrase(passphrase, salt, BENCHMARK_ITERATION_COUNT);
      long finishTime = System.currentTimeMillis();

      int scaledIterationTarget = (int) (((double) BENCHMARK_ITERATION_COUNT / (double) (finishTime - startTime)) * TARGET_ITERATION_TIME);

      if (scaledIterationTarget < MINIMUM_ITERATION_COUNT) return MINIMUM_ITERATION_COUNT;
      else return Math.min(scaledIterationTarget, BENCHMARK_ITERATION_COUNT);
    } catch (GeneralSecurityException e) {
      Log.w(TAG, e);
      return MINIMUM_ITERATION_COUNT;
    }
  }

  private static SecretKey getKeyFromPassphrase(String passphrase, byte[] salt, int iterations)
          throws GeneralSecurityException {
    PBEKeySpec keyspec = new PBEKeySpec(passphrase.toCharArray(), salt, iterations, DERIVED_KEY_LENGTH_BITS);

    try {
      SecretKeyFactory skf = SecretKeyFactory.getInstance(CURRENT_KEY_DERIVATION_ALGORITHM);
      byte[] pbkdf2 = skf.generateSecret(keyspec).getEncoded();
      return new SecretKeySpec(pbkdf2, "AES");
    } finally {
      keyspec.clearPassword();
    }
  }

  private static Cipher getCipherFromPassphrase(String passphrase, byte[] salt, int iterations, int opMode)
          throws GeneralSecurityException {
    SecretKey key = getKeyFromPassphrase(passphrase, salt, iterations);
    Cipher cipher = Cipher.getInstance("AES/CBC/PKCS5Padding");
    cipher.init(opMode, key, new IvParameterSpec(salt));

    return cipher;
  }

  private static Cipher getLegacyCipherFromPassphrase(String passphrase, byte[] salt, int iterations, int opMode)
          throws GeneralSecurityException {
    SecretKey key = new SecretKeySpec(getLegacyPasswordBytes(passphrase), LEGACY_CIPHER_ALGORITHM);
    Cipher cipher = Cipher.getInstance(LEGACY_CIPHER_ALGORITHM);
    cipher.init(opMode, key, new PBEParameterSpec(salt, iterations));

    return cipher;
  }

  private static byte[] encryptWithPassphrase(byte[] encryptionSalt, int iterations, byte[] data, String passphrase)
          throws GeneralSecurityException {
    Cipher cipher = getCipherFromPassphrase(passphrase, encryptionSalt, iterations, Cipher.ENCRYPT_MODE);
    return cipher.doFinal(data);
  }

  private static byte[] decryptWithPassphrase(byte[] encryptionSalt, int iterations, byte[] data, String passphrase)
          throws GeneralSecurityException, IOException {
    Cipher cipher = getCipherFromPassphrase(passphrase, encryptionSalt, iterations, Cipher.DECRYPT_MODE);
    return cipher.doFinal(data);
  }

  private static byte[] decryptLegacyWithPassphrase(byte[] encryptionSalt, int iterations, byte[] data, String passphrase)
          throws GeneralSecurityException, IOException {
    Cipher cipher = getLegacyCipherFromPassphrase(passphrase, encryptionSalt, iterations, Cipher.DECRYPT_MODE);
    return cipher.doFinal(data);
  }

  private static Mac getMacForPassphrase(String passphrase, byte[] salt, int iterations)
          throws GeneralSecurityException {
    SecretKey key = getKeyFromPassphrase(passphrase, salt, iterations);
    SecretKeySpec hmacKey = new SecretKeySpec(key.getEncoded(), "HmacSHA1");
    Mac hmac = Mac.getInstance("HmacSHA1");
    hmac.init(hmacKey);

    return hmac;
  }

  private static Mac getLegacyMacForPassphrase(String passphrase, byte[] salt, int iterations)
          throws GeneralSecurityException {
    SecretKeySpec hmacKey = new SecretKeySpec(getLegacyPasswordBytes(passphrase), "HmacSHA1");
    Mac hmac = Mac.getInstance("HmacSHA1");
    hmac.init(hmacKey);

    return hmac;
  }

  private static byte[] getLegacyPasswordBytes(String passphrase) {
    char[] password = passphrase.toCharArray();

    try {
      if (password.length == 0) return new byte[0];

      byte[] bytes = new byte[(password.length + 1) * 2];
      for (int i = 0; i < password.length; i++) {
        bytes[i * 2] = (byte) (password[i] >>> 8);
        bytes[(i * 2) + 1] = (byte) password[i];
      }

      return bytes;
    } finally {
      Arrays.fill(password, '\0');
    }
  }
````

#### `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java` — `verifyMac and verifyLegacyMac`

````java
  private static byte[] verifyMac(byte[] macSalt, int iterations, byte[] encryptedAndMacdData, String passphrase) throws InvalidPassphraseException, GeneralSecurityException, IOException {
    return verifyMac(getMacForPassphrase(passphrase, macSalt, iterations), encryptedAndMacdData);
  }

  private static byte[] verifyLegacyMac(byte[] macSalt, int iterations, byte[] encryptedAndMacdData, String passphrase) throws InvalidPassphraseException, GeneralSecurityException, IOException {
    return verifyMac(getLegacyMacForPassphrase(passphrase, macSalt, iterations), encryptedAndMacdData);
  }

  private static byte[] verifyMac(Mac hmac, byte[] encryptedAndMacdData) throws InvalidPassphraseException {
    byte[] encryptedData = new byte[encryptedAndMacdData.length - hmac.getMacLength()];
    System.arraycopy(encryptedAndMacdData, 0, encryptedData, 0, encryptedData.length);

    byte[] givenMac = new byte[hmac.getMacLength()];
    System.arraycopy(encryptedAndMacdData, encryptedAndMacdData.length - hmac.getMacLength(), givenMac, 0, givenMac.length);

    byte[] localMac = hmac.doFinal(encryptedData);

    if (Arrays.equals(givenMac, localMac)) return encryptedData;
    else throw new InvalidPassphraseException("MAC Error");
  }
````

#### `app/src/androidTest/java/org/jimvixx/smsecure/crypto/MasterSecretInitializationTest.java` — `MasterSecretInitializationTest legacy fixture declarations and helpers`

````java
  private static final String DERIVATION_VERSION = "passphrase_derivation_version";
  private static final String LEGACY_PASSPHRASE = "legacy fixture passphrase";
  private static final String LEGACY_MASTER_SECRET =
          "AQIDBAUGBwgJCgsMDQ4PEBESExQVFhcYGRobHB0eHyAhIiMkJSYnKCkqKywtLi8wMTIzNDU2Nzg5Ojs8PT4/QEFCQ0RFRkdISUpLTE1OT1A=";
  private static final String LEGACY_MASTER_SECRET_MAC = "AQIDBAUGBwgJCgsMDQ4PEBESExQ=";
  private static final String LEGACY_ENCRYPTION_SALT = "AAECAwQFBgcICQoLDA0ODxAREhM=";
  private static final String LEGACY_MAC_SALT = "FBUWFxgZGhscHR4fICEiIyQlJico=";
  private static final int LEGACY_ITERATIONS = 1000;

  private Context base;
  private Context context;
  private SharedPreferences preferences;

  private Context newContext() {
    return new ContextWrapper(base) {
      @Override
      public SharedPreferences getSharedPreferences(String name, int mode) {
        return preferences;
      }
    };
  }

  private void installLegacyFixture() {
    assertTrue(preferences.edit().clear()
            .putString("master_secret", LEGACY_MASTER_SECRET)
            .putString("master_secret_mac", LEGACY_MASTER_SECRET_MAC)
            .putString("encryption_salt", LEGACY_ENCRYPTION_SALT)
            .putString("mac_salt", LEGACY_MAC_SALT)
            .putInt("passphrase_iterations", LEGACY_ITERATIONS)
            .putBoolean("passphrase_initialized", true)
            .commit());
    assertFalse(preferences.contains(DERIVATION_VERSION));
  }
````

#### `app/src/androidTest/java/org/jimvixx/smsecure/crypto/MasterSecretInitializationTest.java` — `MasterSecretInitializationTest.setUp`

````java
  @Before
  public void setUp() {
    base = InstrumentationRegistry.getInstrumentation().getTargetContext();
    preferences = base.getSharedPreferences("master-secret-test-" + UUID.randomUUID(), 0);
    context = newContext();
  }
````

#### `app/src/androidTest/java/org/jimvixx/smsecure/crypto/MasterSecretInitializationTest.java` — `MasterSecretInitializationTest legacy migration, current-format reload, emergency passphrase, and concurrent initialization tests`

````java
  @Test
  public void legacyFixtureMigratesOnlyAfterSuccessfulAuthentication() throws Exception {
    installLegacyFixture();

    MasterSecret legacySecret = MasterSecretUtil.getMasterSecret(context, LEGACY_PASSPHRASE);

    assertNotNull(legacySecret);
    assertEquals(1, preferences.getInt(DERIVATION_VERSION, -1));
    String body = new MasterCipher(legacySecret).encryptBody("legacy migration message");
    assertEquals("legacy migration message", new MasterCipher(
            MasterSecretUtil.getMasterSecret(newContext(), LEGACY_PASSPHRASE)).decryptBody(body));

    MasterSecretUtil.changeMasterSecretPassphrase(context, LEGACY_PASSPHRASE, "migrated password");
    assertEquals(1, preferences.getInt(DERIVATION_VERSION, -1));
    assertEquals("legacy migration message", new MasterCipher(
            MasterSecretUtil.getMasterSecret(newContext(), "migrated password")).decryptBody(body));
  }

  @Test
  public void rejectedLegacyFixtureAuthenticationLeavesPreferencesUnchanged() {
    installLegacyFixture();
    Map<String, ?> before = preferences.getAll();

    assertNull(MasterSecretUtil.getMasterSecret(context, "wrong legacy fixture passphrase"));

    assertFalse(preferences.contains(DERIVATION_VERSION));
    assertEquals(before, preferences.getAll());
  }

  @Test
  public void currentFormatInitializationAndEmergencyPassphraseReloadSuccessfully() throws Exception {
    MasterSecret emergencySecret = MasterSecretUtil.generateMasterSecret(context, "unencrypted");

    assertNotNull(emergencySecret);
    assertEquals(1, preferences.getInt(DERIVATION_VERSION, -1));
    String body = new MasterCipher(emergencySecret).encryptBody("emergency passphrase message");
    assertEquals("emergency passphrase message", new MasterCipher(
            MasterSecretUtil.getMasterSecret(newContext(), "unencrypted")).decryptBody(body));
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
````

#### `app/src/androidTest/java/org/jimvixx/smsecure/crypto/MasterSecretInitializationTest.java` — `rejectedLegacyFixtureAuthenticationLeavesPreferencesUnchanged`

````java
    try {
      MasterSecretUtil.getMasterSecret(context, "wrong legacy fixture passphrase");
      fail("Expected InvalidPassphraseException");
    } catch (InvalidPassphraseException expected) {
    }
````

### Unified diff

````diff
diff --git a/app/src/androidTest/java/org/jimvixx/smsecure/crypto/MasterSecretInitializationTest.java b/app/src/androidTest/java/org/jimvixx/smsecure/crypto/MasterSecretInitializationTest.java
index 3e32eb4..5cb2fea 100644
--- a/app/src/androidTest/java/org/jimvixx/smsecure/crypto/MasterSecretInitializationTest.java
+++ b/app/src/androidTest/java/org/jimvixx/smsecure/crypto/MasterSecretInitializationTest.java
@@ -38,14 +38,21 @@ import java.util.concurrent.TimeUnit;
 
 @RunWith(AndroidJUnit4.class)
 public class MasterSecretInitializationTest {
+  private static final String DERIVATION_VERSION = "passphrase_derivation_version";
+  private static final String LEGACY_PASSPHRASE = "legacy fixture passphrase";
+  private static final String LEGACY_MASTER_SECRET =
+          "AQIDBAUGBwgJCgsMDQ4PEBESExQVFhcYGRobHB0eHyAhIiMkJSYnKCkqKywtLi8wMTIzNDU2Nzg5Ojs8PT4/QEFCQ0RFRkdISUpLTE1OT1A=";
+  private static final String LEGACY_MASTER_SECRET_MAC = "AQIDBAUGBwgJCgsMDQ4PEBESExQ=";
+  private static final String LEGACY_ENCRYPTION_SALT = "AAECAwQFBgcICQoLDA0ODxAREhM=";
+  private static final String LEGACY_MAC_SALT = "FBUWFxgZGhscHR4fICEiIyQlJico=";
+  private static final int LEGACY_ITERATIONS = 1000;
+
+  private Context base;
   private Context context;
   private SharedPreferences preferences;
 
-  @Before
-  public void setUp() {
-    Context base = InstrumentationRegistry.getInstrumentation().getTargetContext();
-    preferences = base.getSharedPreferences("master-secret-test-" + UUID.randomUUID(), 0);
-    context = new ContextWrapper(base) {
+  private Context newContext() {
+    return new ContextWrapper(base) {
       @Override
       public SharedPreferences getSharedPreferences(String name, int mode) {
         return preferences;
@@ -53,6 +60,25 @@ public class MasterSecretInitializationTest {
     };
   }
 
+  private void installLegacyFixture() {
+    assertTrue(preferences.edit().clear()
+            .putString("master_secret", LEGACY_MASTER_SECRET)
+            .putString("master_secret_mac", LEGACY_MASTER_SECRET_MAC)
+            .putString("encryption_salt", LEGACY_ENCRYPTION_SALT)
+            .putString("mac_salt", LEGACY_MAC_SALT)
+            .putInt("passphrase_iterations", LEGACY_ITERATIONS)
+            .putBoolean("passphrase_initialized", true)
+            .commit());
+    assertFalse(preferences.contains(DERIVATION_VERSION));
+  }
+
+  @Before
+  public void setUp() {
+    base = InstrumentationRegistry.getInstrumentation().getTargetContext();
+    preferences = base.getSharedPreferences("master-secret-test-" + UUID.randomUUID(), 0);
+    context = newContext();
+  }
+
   @After
   public void tearDown() {
     assertTrue(preferences.edit().clear().commit());
@@ -132,6 +158,50 @@ public class MasterSecretInitializationTest {
             MasterSecretUtil.getMasterSecret(context, "backup password")).decryptBody(body));
   }
 
+  @Test
+  public void legacyFixtureMigratesOnlyAfterSuccessfulAuthentication() throws Exception {
+    installLegacyFixture();
+
+    MasterSecret legacySecret = MasterSecretUtil.getMasterSecret(context, LEGACY_PASSPHRASE);
+
+    assertNotNull(legacySecret);
+    assertEquals(1, preferences.getInt(DERIVATION_VERSION, -1));
+    String body = new MasterCipher(legacySecret).encryptBody("legacy migration message");
+    assertEquals("legacy migration message", new MasterCipher(
+            MasterSecretUtil.getMasterSecret(newContext(), LEGACY_PASSPHRASE)).decryptBody(body));
+
+    MasterSecretUtil.changeMasterSecretPassphrase(context, LEGACY_PASSPHRASE, "migrated password");
+    assertEquals(1, preferences.getInt(DERIVATION_VERSION, -1));
+    assertEquals("legacy migration message", new MasterCipher(
+            MasterSecretUtil.getMasterSecret(newContext(), "migrated password")).decryptBody(body));
+  }
+
+  @Test
+  public void rejectedLegacyFixtureAuthenticationLeavesPreferencesUnchanged() {
+    installLegacyFixture();
+    Map<String, ?> before = preferences.getAll();
+
+    try {
+      MasterSecretUtil.getMasterSecret(context, "wrong legacy fixture passphrase");
+      fail("Expected InvalidPassphraseException");
+    } catch (InvalidPassphraseException expected) {
+    }
+
+    assertFalse(preferences.contains(DERIVATION_VERSION));
+    assertEquals(before, preferences.getAll());
+  }
+
+  @Test
+  public void currentFormatInitializationAndEmergencyPassphraseReloadSuccessfully() throws Exception {
+    MasterSecret emergencySecret = MasterSecretUtil.generateMasterSecret(context, "unencrypted");
+
+    assertNotNull(emergencySecret);
+    assertEquals(1, preferences.getInt(DERIVATION_VERSION, -1));
+    String body = new MasterCipher(emergencySecret).encryptBody("emergency passphrase message");
+    assertEquals("emergency passphrase message", new MasterCipher(
+            MasterSecretUtil.getMasterSecret(newContext(), "unencrypted")).decryptBody(body));
+  }
+
   @Test
   public void concurrentInitializationCreatesOnlyOneKey() throws Exception {
     ExecutorService executor = Executors.newFixedThreadPool(2);
diff --git a/app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java b/app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java
index 3d5fe1e..165f6a8 100644
--- a/app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java
+++ b/app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java
@@ -46,6 +46,7 @@ import javax.crypto.Mac;
 import javax.crypto.SecretKey;
 import javax.crypto.SecretKeyFactory;
 import javax.crypto.spec.PBEKeySpec;
+import javax.crypto.spec.IvParameterSpec;
 import javax.crypto.spec.PBEParameterSpec;
 import javax.crypto.spec.SecretKeySpec;
 
@@ -61,6 +62,11 @@ public class MasterSecretUtil {
   private static final String TAG = ApplicationContext.class.getSimpleName();
   private static final String ASYMMETRIC_LOCAL_PUBLIC_DJB = "asymmetric_master_secret_curve25519_public";
   private static final String ASYMMETRIC_LOCAL_PRIVATE_DJB = "asymmetric_master_secret_curve25519_private";
+  private static final String PASSPHRASE_DERIVATION_VERSION = "passphrase_derivation_version";
+  private static final int CURRENT_PASSPHRASE_DERIVATION_VERSION = 1;
+  private static final int DERIVED_KEY_LENGTH_BITS = 128;
+  private static final String CURRENT_KEY_DERIVATION_ALGORITHM = "PBKDF2WithHmacSHA256";
+  private static final String LEGACY_CIPHER_ALGORITHM = "PBEWITHSHA1AND128BITAES-CBC-BC";
 
   public static MasterSecret changeMasterSecretPassphrase(Context context,
                                                           MasterSecret masterSecret,
@@ -69,17 +75,7 @@ public class MasterSecretUtil {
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
+      writeCurrentMasterSecret(context, combinedSecrets, newPassphrase);
 
       return masterSecret;
     } catch (GeneralSecurityException gse) {
@@ -100,6 +96,13 @@ public class MasterSecretUtil {
   public static MasterSecret getMasterSecret(Context context, String passphrase)
           throws InvalidPassphraseException {
     try {
+      SharedPreferences preferences = context.getSharedPreferences(PREFERENCES_NAME, 0);
+      boolean legacyRecord = !preferences.contains(PASSPHRASE_DERIVATION_VERSION);
+
+      if (!legacyRecord && retrieve(context, PASSPHRASE_DERIVATION_VERSION, 0) != CURRENT_PASSPHRASE_DERIVATION_VERSION) {
+        throw new InvalidPassphraseException("Unsupported passphrase derivation version");
+      }
+
       byte[] encryptedAndMacdMasterSecret = retrieve(context, "master_secret");
       if (encryptedAndMacdMasterSecret == null) {
         throw new InvalidPassphraseException("Missing master_secret");
@@ -111,17 +114,22 @@ public class MasterSecretUtil {
       }
 
       int iterations = retrieve(context, "passphrase_iterations", 100);
-
-      byte[] encryptedMasterSecret =
-              verifyMac(macSalt, iterations, encryptedAndMacdMasterSecret, passphrase);
+      byte[] encryptedMasterSecret = legacyRecord
+              ? verifyLegacyMac(macSalt, iterations, encryptedAndMacdMasterSecret, passphrase)
+              : verifyMac(macSalt, iterations, encryptedAndMacdMasterSecret, passphrase);
 
       byte[] encryptionSalt = retrieve(context, "encryption_salt");
       if (encryptionSalt == null) {
         throw new InvalidPassphraseException("Missing encryption_salt");
       }
 
-      byte[] combinedSecrets =
-              decryptWithPassphrase(encryptionSalt, iterations, encryptedMasterSecret, passphrase);
+      byte[] combinedSecrets = legacyRecord
+              ? decryptLegacyWithPassphrase(encryptionSalt, iterations, encryptedMasterSecret, passphrase)
+              : decryptWithPassphrase(encryptionSalt, iterations, encryptedMasterSecret, passphrase);
+
+      if (legacyRecord) {
+        writeCurrentMasterSecret(context, combinedSecrets, passphrase);
+      }
 
       byte[] encryptionSecret = Util.split(combinedSecrets, 16, 20)[0];
       byte[] macSecret = Util.split(combinedSecrets, 16, 20)[1];
@@ -184,6 +192,7 @@ public class MasterSecretUtil {
             || preferences.contains("encryption_salt")
             || preferences.contains("mac_salt")
             || preferences.contains("passphrase_iterations")
+            || preferences.contains(PASSPHRASE_DERIVATION_VERSION)
             || preferences.contains(ASYMMETRIC_LOCAL_PUBLIC_DJB)
             || preferences.contains(ASYMMETRIC_LOCAL_PRIVATE_DJB)) {
       return null;
@@ -193,17 +202,8 @@ public class MasterSecretUtil {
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
+      writeCurrentMasterSecret(context, masterSecret, passphrase);
 
       return new MasterSecret(new SecretKeySpec(encryptionSecret, "AES"),
               new SecretKeySpec(macSecret, "HmacSHA1"));
@@ -250,6 +250,28 @@ public class MasterSecretUtil {
     }
   }
 
+  private static void writeCurrentMasterSecret(Context context, byte[] masterSecret, String passphrase)
+          throws GeneralSecurityException {
+    byte[] encryptionSalt = generateSalt();
+    int iterations = generateIterationCount(passphrase, encryptionSalt);
+    byte[] encryptedMasterSecret = encryptWithPassphrase(encryptionSalt, iterations, masterSecret, passphrase);
+    byte[] macSalt = generateSalt();
+    byte[] encryptedAndMacdMasterSecret = macWithPassphrase(macSalt, iterations, encryptedMasterSecret, passphrase);
+
+    SharedPreferences.Editor editor = context.getSharedPreferences(PREFERENCES_NAME, 0)
+            .edit()
+            .putString("encryption_salt", Base64.encodeBytes(encryptionSalt))
+            .putString("mac_salt", Base64.encodeBytes(macSalt))
+            .putInt("passphrase_iterations", iterations)
+            .putString("master_secret", Base64.encodeBytes(encryptedAndMacdMasterSecret))
+            .putBoolean("passphrase_initialized", true)
+            .putInt(PASSPHRASE_DERIVATION_VERSION, CURRENT_PASSPHRASE_DERIVATION_VERSION);
+
+    if (!editor.commit()) {
+      throw new AssertionError("failed to save a shared pref in MasterSecretUtil");
+    }
+  }
+
   private static byte[] retrieve(Context context, String key) throws IOException {
     SharedPreferences settings = context.getSharedPreferences(PREFERENCES_NAME, 0);
     String encodedValue = settings.getString(key, "");
@@ -299,18 +321,15 @@ public class MasterSecretUtil {
     int BENCHMARK_ITERATION_COUNT = 100000; //baseline starting iteration count
 
     try {
-      PBEKeySpec keyspec = new PBEKeySpec(passphrase.toCharArray(), salt, BENCHMARK_ITERATION_COUNT);
-      SecretKeyFactory skf = SecretKeyFactory.getInstance("PBEWITHSHA1AND128BITAES-CBC-BC");
-
       long startTime = System.currentTimeMillis();
-      skf.generateSecret(keyspec);
+      getKeyFromPassphrase(passphrase, salt, BENCHMARK_ITERATION_COUNT);
       long finishTime = System.currentTimeMillis();
 
       int scaledIterationTarget = (int) (((double) BENCHMARK_ITERATION_COUNT / (double) (finishTime - startTime)) * TARGET_ITERATION_TIME);
 
       if (scaledIterationTarget < MINIMUM_ITERATION_COUNT) return MINIMUM_ITERATION_COUNT;
       else return Math.min(scaledIterationTarget, BENCHMARK_ITERATION_COUNT);
-    } catch (NoSuchAlgorithmException | InvalidKeySpecException e) {
+    } catch (GeneralSecurityException e) {
       Log.w(TAG, e);
       return MINIMUM_ITERATION_COUNT;
     }
@@ -318,15 +337,30 @@ public class MasterSecretUtil {
 
   private static SecretKey getKeyFromPassphrase(String passphrase, byte[] salt, int iterations)
           throws GeneralSecurityException {
-    PBEKeySpec keyspec = new PBEKeySpec(passphrase.toCharArray(), salt, iterations);
-    SecretKeyFactory skf = SecretKeyFactory.getInstance("PBEWITHSHA1AND128BITAES-CBC-BC");
-    return skf.generateSecret(keyspec);
+    PBEKeySpec keyspec = new PBEKeySpec(passphrase.toCharArray(), salt, iterations, DERIVED_KEY_LENGTH_BITS);
+
+    try {
+      SecretKeyFactory skf = SecretKeyFactory.getInstance(CURRENT_KEY_DERIVATION_ALGORITHM);
+      byte[] pbkdf2 = skf.generateSecret(keyspec).getEncoded();
+      return new SecretKeySpec(pbkdf2, "AES");
+    } finally {
+      keyspec.clearPassword();
+    }
   }
 
   private static Cipher getCipherFromPassphrase(String passphrase, byte[] salt, int iterations, int opMode)
           throws GeneralSecurityException {
     SecretKey key = getKeyFromPassphrase(passphrase, salt, iterations);
-    Cipher cipher = Cipher.getInstance(key.getAlgorithm());
+    Cipher cipher = Cipher.getInstance("AES/CBC/PKCS5Padding");
+    cipher.init(opMode, key, new IvParameterSpec(salt));
+
+    return cipher;
+  }
+
+  private static Cipher getLegacyCipherFromPassphrase(String passphrase, byte[] salt, int iterations, int opMode)
+          throws GeneralSecurityException {
+    SecretKey key = new SecretKeySpec(getLegacyPasswordBytes(passphrase), LEGACY_CIPHER_ALGORITHM);
+    Cipher cipher = Cipher.getInstance(LEGACY_CIPHER_ALGORITHM);
     cipher.init(opMode, key, new PBEParameterSpec(salt, iterations));
 
     return cipher;
@@ -344,20 +378,58 @@ public class MasterSecretUtil {
     return cipher.doFinal(data);
   }
 
+  private static byte[] decryptLegacyWithPassphrase(byte[] encryptionSalt, int iterations, byte[] data, String passphrase)
+          throws GeneralSecurityException, IOException {
+    Cipher cipher = getLegacyCipherFromPassphrase(passphrase, encryptionSalt, iterations, Cipher.DECRYPT_MODE);
+    return cipher.doFinal(data);
+  }
+
   private static Mac getMacForPassphrase(String passphrase, byte[] salt, int iterations)
           throws GeneralSecurityException {
     SecretKey key = getKeyFromPassphrase(passphrase, salt, iterations);
-    byte[] pbkdf2 = key.getEncoded();
-    SecretKeySpec hmacKey = new SecretKeySpec(pbkdf2, "HmacSHA1");
+    SecretKeySpec hmacKey = new SecretKeySpec(key.getEncoded(), "HmacSHA1");
+    Mac hmac = Mac.getInstance("HmacSHA1");
+    hmac.init(hmacKey);
+
+    return hmac;
+  }
+
+  private static Mac getLegacyMacForPassphrase(String passphrase, byte[] salt, int iterations)
+          throws GeneralSecurityException {
+    SecretKeySpec hmacKey = new SecretKeySpec(getLegacyPasswordBytes(passphrase), "HmacSHA1");
     Mac hmac = Mac.getInstance("HmacSHA1");
     hmac.init(hmacKey);
 
     return hmac;
   }
 
+  private static byte[] getLegacyPasswordBytes(String passphrase) {
+    char[] password = passphrase.toCharArray();
+
+    try {
+      if (password.length == 0) return new byte[0];
+
+      byte[] bytes = new byte[(password.length + 1) * 2];
+      for (int i = 0; i < password.length; i++) {
+        bytes[i * 2] = (byte) (password[i] >>> 8);
+        bytes[(i * 2) + 1] = (byte) password[i];
+      }
+
+      return bytes;
+    } finally {
+      Arrays.fill(password, '\0');
+    }
+  }
+
   private static byte[] verifyMac(byte[] macSalt, int iterations, byte[] encryptedAndMacdData, String passphrase) throws InvalidPassphraseException, GeneralSecurityException, IOException {
-    Mac hmac = getMacForPassphrase(passphrase, macSalt, iterations);
+    return verifyMac(getMacForPassphrase(passphrase, macSalt, iterations), encryptedAndMacdData);
+  }
+
+  private static byte[] verifyLegacyMac(byte[] macSalt, int iterations, byte[] encryptedAndMacdData, String passphrase) throws InvalidPassphraseException, GeneralSecurityException, IOException {
+    return verifyMac(getLegacyMacForPassphrase(passphrase, macSalt, iterations), encryptedAndMacdData);
+  }
 
+  private static byte[] verifyMac(Mac hmac, byte[] encryptedAndMacdData) throws InvalidPassphraseException {
     byte[] encryptedData = new byte[encryptedAndMacdData.length - hmac.getMacLength()];
     System.arraycopy(encryptedAndMacdData, 0, encryptedData, 0, encryptedData.length);
 
````
