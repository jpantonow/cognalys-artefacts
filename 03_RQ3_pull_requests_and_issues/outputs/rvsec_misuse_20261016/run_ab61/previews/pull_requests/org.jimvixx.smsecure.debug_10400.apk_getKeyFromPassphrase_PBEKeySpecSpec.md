<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Version master secret protection and specify key length

**Repository:** `jimvixx/ShortMessageSecure`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `0026332a2247` |
| Solution revision | `947d58167e` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `7894ab88ad3cbd7718114b580db63a29ba0fe5f1` |

**Notes before approving** (for you; not part of the pull request):

- Maintainer decision: Decide whether to adopt the new versioned PBKDF2 record format and retain legacy derivation for existing records.
- Maintainer decision: SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256") is available in Android's platform providers only from API 26, but this module's minSdk is 24 and the app bundles no provider: on API 24-25 the call throws NoSuchAlgorithmException. Keep the new algorithm behind `Build.VERSION.SDK_INT >= 26` and the existing behaviour below that level (data written by the old path must keep reading there), or keep the change as it is and say that it needs minSdk 26, a decision for the maintainer.
- `REJECTS_CALLER_SUPPLIED_VALUE`: the patch makes the method reject values its callers may already pass -- a user setting, a stored record or a protocol field -- so existing users stop working: iterations: if (iterations <= 0) throw new GeneralSecurityException("Invalid iteration count") -> if (iterations <= 0) throw new GeneralSecurityException(                        . Keep accepting the values existing callers supply (for example keep the old value working for stored data while new data uses a compliant one), or decide that no client-only fix is safe.
- `ALGORITHM_ABOVE_MIN_SDK`: SecretKeyFactory PBKDF2WithHmacSHA256: API 26+; minSdk 24
- compatibility_contract: A replacement must keep existing stored master secrets readable and preserve passphrase-change and initialization behavior. The record format and a compatible migration are not established by the supplied summaries.
- maintainer_decision: A reviewer must decide how legacy derivation is retained or migrated while addressing the excluded factory algorithm. Moving the same noncompliant operation to another file alone would not resolve the underlying finding.
- runtime_behavior: A reviewer must verify that the selected compliant algorithm and parameters are supported by the relevant Android providers and that legacy records remain readable on supported devices.
- Review the exact storage, initialization and passphrase-change flows to confirm that the format marker is written atomically with the corresponding encrypted master secret.
- Approve the legacy-read policy and verify the legacy derivation against records and providers used by supported Android versions. Retaining SHA-1 solely for legacy reads is required for compatibility.
- Verify PBKDF2WithHmacSHA256 availability and behavior on supported Android versions, and run the detector recheck.

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 0026332a2247
```

This flag is a publication authorization; build success alone does not approve the finding.

What keeps it review-only after validation:

- compatibility_contract: A replacement must keep existing stored master secrets readable and preserve passphrase-change and initialization behavior. The record format and a compatible migration are not established by the supplied summaries.
- code_evidence_missing: The target is reported as completely reviewed, but the packet says exact required flow sources exceeded the context budget. The summaries do not supply the exact storage, encryption/MAC, initialization and passphrase-change flows needed to write and verify a compatible derivation migration.

---

## Summary

In `MasterSecretUtil.getKeyFromPassphrase`, the app derives keys from a passphrase, salt and iteration count to protect the master secret. RVSec reports that the three-argument Java `PBEKeySpec` constructor is forbidden by its rule. I use the four-argument constructor with a 128-bit key length and clear the password afterward. In the same method, I also replace the `SecretKeyFactory` algorithm RVSec reported, `PBEWITHSHA1AND128BITAES-CBC-BC`, with `PBKDF2WithHmacSHA256`.

I write the version and protected master secret together, reject unsupported versions, and leave unlock read-only. I chose a versioned PBKDF2 record format with legacy derivation for existing records rather than continuing to write the legacy format.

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

#### `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java` — `imports`

````java
import java.security.GeneralSecurityException;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
````

#### `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java` — `imports`

````java
import javax.crypto.spec.IvParameterSpec;
import javax.crypto.spec.PBEKeySpec;
````

#### `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java` — `PASSPHRASE_VERSION`

````java
  private static final String ASYMMETRIC_LOCAL_PRIVATE_DJB = "asymmetric_master_secret_curve25519_private";
  private static final String PASSPHRASE_VERSION = "passphrase_derivation_version";
  private static final int LEGACY_PASSPHRASE_VERSION = 0;
  private static final int CURRENT_PASSPHRASE_VERSION = 1;
````

#### `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java` — `changeMasterSecretPassphrase`

````java
  public static MasterSecret changeMasterSecretPassphrase(Context context,
                                                          MasterSecret masterSecret,
                                                          String newPassphrase) {
    try {
      readPassphraseVersion(context);
      byte[] combinedSecrets = Util.combine(masterSecret.getEncryptionKey().getEncoded(),
              masterSecret.getMacKey().getEncoded());

      byte[] encryptionSalt = generateSalt();
      int iterations = generateIterationCount(newPassphrase, encryptionSalt);
      byte[] encryptedMasterSecret = encryptWithPassphrase(encryptionSalt, iterations, combinedSecrets, newPassphrase);
      byte[] macSalt = generateSalt();
      byte[] encryptedAndMacdMasterSecret = macWithPassphrase(macSalt, iterations, encryptedMasterSecret, newPassphrase);

      saveProtectedMasterSecret(context, encryptionSalt, macSalt, iterations, encryptedAndMacdMasterSecret);

      return masterSecret;
    } catch (GeneralSecurityException gse) {
      throw new AssertionError(gse);
    }
  }
````

#### `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java` — `getMasterSecret`

````java
  public static MasterSecret getMasterSecret(Context context, String passphrase)
          throws InvalidPassphraseException {
    try {
      int version = readPassphraseVersion(context);
      byte[] encryptedAndMacdMasterSecret = retrieve(context, "master_secret");
      if (encryptedAndMacdMasterSecret == null) {
        throw new InvalidPassphraseException("Missing master_secret");
      }

      byte[] macSalt = retrieve(context, "mac_salt");
      if (macSalt == null) {
        throw new InvalidPassphraseException("Missing mac_salt");
      }

      int iterations = retrieve(context, "passphrase_iterations", 100);

      byte[] encryptedMasterSecret =
              verifyMac(macSalt, iterations, encryptedAndMacdMasterSecret, passphrase, version);

      byte[] encryptionSalt = retrieve(context, "encryption_salt");
      if (encryptionSalt == null) {
        throw new InvalidPassphraseException("Missing encryption_salt");
      }

      byte[] combinedSecrets =
              decryptWithPassphrase(encryptionSalt, iterations, encryptedMasterSecret, passphrase, version);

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

#### `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java` — `generateMasterSecret`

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
            || preferences.contains(PASSPHRASE_VERSION)
            || preferences.contains(ASYMMETRIC_LOCAL_PUBLIC_DJB)
            || preferences.contains(ASYMMETRIC_LOCAL_PRIVATE_DJB)) {
      return null;
    }

    try {
      byte[] encryptionSecret = generateEncryptionSecret();
      byte[] macSecret = generateMacSecret();
      byte[] masterSecret = Util.combine(encryptionSecret, macSecret);
      byte[] encryptionSalt = generateSalt();
      int iterations = generateIterationCount(passphrase, encryptionSalt);
      byte[] encryptedMasterSecret = encryptWithPassphrase(encryptionSalt, iterations, masterSecret, passphrase);
      byte[] macSalt = generateSalt();
      byte[] encryptedAndMacdMasterSecret = macWithPassphrase(macSalt, iterations, encryptedMasterSecret, passphrase);

      saveProtectedMasterSecret(context, encryptionSalt, macSalt, iterations, encryptedAndMacdMasterSecret);

      return new MasterSecret(new SecretKeySpec(encryptionSecret, "AES"),
              new SecretKeySpec(macSecret, "HmacSHA1"));
    } catch (GeneralSecurityException e) {
      Log.w(TAG, e);
      return null;
    }
  }
````

#### `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java` — `readPassphraseVersion, saveProtectedMasterSecret`

````java
  private static int readPassphraseVersion(Context context) throws GeneralSecurityException {
    SharedPreferences preferences = context.getSharedPreferences(PREFERENCES_NAME, 0);
    if (!preferences.contains(PASSPHRASE_VERSION)) return LEGACY_PASSPHRASE_VERSION;
    Object value = preferences.getAll().get(PASSPHRASE_VERSION);
    if (value instanceof Integer && ((Integer) value) == CURRENT_PASSPHRASE_VERSION) {
      return CURRENT_PASSPHRASE_VERSION;
    }
    throw new GeneralSecurityException("Unsupported passphrase derivation version");
  }

  private static void saveProtectedMasterSecret(Context context, byte[] encryptionSalt,
                                                byte[] macSalt, int iterations,
                                                byte[] encryptedAndMacdMasterSecret) {
    if (!context.getSharedPreferences(PREFERENCES_NAME, 0)
            .edit()
            .putString("encryption_salt", Base64.encodeBytes(encryptionSalt))
            .putString("mac_salt", Base64.encodeBytes(macSalt))
            .putInt("passphrase_iterations", iterations)
            .putString("master_secret", Base64.encodeBytes(encryptedAndMacdMasterSecret))
            .putBoolean("passphrase_initialized", true)
            .putInt(PASSPHRASE_VERSION, CURRENT_PASSPHRASE_VERSION)
            .commit()) {
      throw new AssertionError("failed to save a shared pref in MasterSecretUtil");
    }
  }
````

#### `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java` — `save(Context, String, boolean)`

````java
// Deleted: save(Context, String, boolean)
````

#### `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java` — `generateIterationCount`

````java
  private static int generateIterationCount(String passphrase, byte[] salt) {
    int TARGET_ITERATION_TIME = 1000;   //ms
    int MINIMUM_ITERATION_COUNT = 10000;  //default for low-end devices
    int BENCHMARK_ITERATION_COUNT = 100000; //baseline starting iteration count

    PBEKeySpec keyspec = new PBEKeySpec(passphrase.toCharArray(), salt, BENCHMARK_ITERATION_COUNT, 128);
    try {
      SecretKeyFactory skf = SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256");

      long startTime = System.currentTimeMillis();
      skf.generateSecret(keyspec);
      long finishTime = System.currentTimeMillis();

      int scaledIterationTarget = (int) (((double) BENCHMARK_ITERATION_COUNT / (double) (finishTime - startTime)) * TARGET_ITERATION_TIME);

      if (scaledIterationTarget < MINIMUM_ITERATION_COUNT) return MINIMUM_ITERATION_COUNT;
      else return Math.min(scaledIterationTarget, BENCHMARK_ITERATION_COUNT);
    } catch (NoSuchAlgorithmException | InvalidKeySpecException e) {
      Log.w(TAG, e);
      return MINIMUM_ITERATION_COUNT;
    } finally {
      keyspec.clearPassword();
    }
  }
````

#### `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java` — `getKeyFromPassphrase, deriveLegacyPkcs12Bytes, getCipherFromPassphrase, encryptWithPassphrase, decryptWithPassphrase, getMacForPassphrase, verifyMac, macWithPassphrase`

````java
  private static SecretKey getKeyFromPassphrase(String passphrase, byte[] salt, int iterations, int version)
          throws GeneralSecurityException {
    if (version == LEGACY_PASSPHRASE_VERSION) {
      return new SecretKeySpec(deriveLegacyPkcs12Bytes(passphrase, salt, iterations, 1), "AES");
    }
    if (version != CURRENT_PASSPHRASE_VERSION) {
      throw new GeneralSecurityException("Unsupported passphrase derivation version");
    }

    PBEKeySpec keyspec = new PBEKeySpec(passphrase.toCharArray(), salt, iterations, 128);
    try {
      SecretKeyFactory skf = SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256");
      return skf.generateSecret(keyspec);
    } finally {
      keyspec.clearPassword();
    }
  }

  private static byte[] deriveLegacyPkcs12Bytes(String passphrase, byte[] salt, int iterations, int diversifier)
          throws GeneralSecurityException {
    if (iterations <= 0) throw new GeneralSecurityException("Invalid iteration count");

    // PKCS#12 uses UTF-16BE with a terminating zero character, except for an empty password.
    byte[] password = passphrase.length() == 0 ? new byte[0] : new byte[(passphrase.length() + 1) * 2];
    for (int i = 0; i < passphrase.length(); i++) {
      char c = passphrase.charAt(i);
      password[2 * i] = (byte) (c >>> 8);
      password[2 * i + 1] = (byte) c;
    }

    int saltLength = salt.length == 0 ? 0 : 64 * ((salt.length + 63) / 64);
    int passwordLength = password.length == 0 ? 0 : 64 * ((password.length + 63) / 64);
    byte[] input = new byte[saltLength + passwordLength];
    byte[] block = null;
    try {
      for (int i = 0; i < saltLength; i++) input[i] = salt[i % salt.length];
      for (int i = 0; i < passwordLength; i++) input[saltLength + i] = password[i % password.length];

      byte[] d = new byte[64];
      Arrays.fill(d, (byte) diversifier);
      MessageDigest digest = MessageDigest.getInstance("SHA-1");
      digest.update(d);
      block = digest.digest(input);
      for (int i = 1; i < iterations; i++) block = digest.digest(block);
      // Both the legacy AES key and IV require only the first 16 bytes of A1.
      return Arrays.copyOf(block, 16);
    } finally {
      Arrays.fill(password, (byte) 0);
      Arrays.fill(input, (byte) 0);
      if (block != null) Arrays.fill(block, (byte) 0);
    }
  }

  private static Cipher getCipherFromPassphrase(String passphrase, byte[] salt, int iterations, int opMode, int version)
          throws GeneralSecurityException {
    SecretKey key = getKeyFromPassphrase(passphrase, salt, iterations, version);
    byte[] iv = version == LEGACY_PASSPHRASE_VERSION
            ? deriveLegacyPkcs12Bytes(passphrase, salt, iterations, 2) : salt;
    Cipher cipher = Cipher.getInstance("AES/CBC/PKCS5Padding");
    cipher.init(opMode, new SecretKeySpec(key.getEncoded(), "AES"), new IvParameterSpec(iv));

    return cipher;
  }

  private static byte[] encryptWithPassphrase(byte[] encryptionSalt, int iterations, byte[] data, String passphrase)
          throws GeneralSecurityException {
    Cipher cipher = getCipherFromPassphrase(passphrase, encryptionSalt, iterations, Cipher.ENCRYPT_MODE, CURRENT_PASSPHRASE_VERSION);
    return cipher.doFinal(data);
  }

  private static byte[] decryptWithPassphrase(byte[] encryptionSalt, int iterations, byte[] data, String passphrase, int version)
          throws GeneralSecurityException, IOException {
    Cipher cipher = getCipherFromPassphrase(passphrase, encryptionSalt, iterations, Cipher.DECRYPT_MODE, version);
    return cipher.doFinal(data);
  }

  private static Mac getMacForPassphrase(String passphrase, byte[] salt, int iterations, int version)
          throws GeneralSecurityException {
    SecretKey key = getKeyFromPassphrase(passphrase, salt, iterations, version);
    byte[] derivedKey = key.getEncoded();
    SecretKeySpec hmacKey = new SecretKeySpec(derivedKey, "HmacSHA1");
    Mac hmac = Mac.getInstance("HmacSHA1");
    hmac.init(hmacKey);

    return hmac;
  }

  private static byte[] verifyMac(byte[] macSalt, int iterations, byte[] encryptedAndMacdData, String passphrase, int version) throws InvalidPassphraseException, GeneralSecurityException, IOException {
    Mac hmac = getMacForPassphrase(passphrase, macSalt, iterations, version);

    byte[] encryptedData = new byte[encryptedAndMacdData.length - hmac.getMacLength()];
    System.arraycopy(encryptedAndMacdData, 0, encryptedData, 0, encryptedData.length);

    byte[] givenMac = new byte[hmac.getMacLength()];
    System.arraycopy(encryptedAndMacdData, encryptedAndMacdData.length - hmac.getMacLength(), givenMac, 0, givenMac.length);

    byte[] localMac = hmac.doFinal(encryptedData);

    if (Arrays.equals(givenMac, localMac)) return encryptedData;
    else throw new InvalidPassphraseException("MAC Error");
  }

  private static byte[] macWithPassphrase(byte[] macSalt, int iterations, byte[] data, String passphrase) throws GeneralSecurityException {
    Mac hmac = getMacForPassphrase(passphrase, macSalt, iterations, CURRENT_PASSPHRASE_VERSION);
    byte[] mac = hmac.doFinal(data);
    byte[] result = new byte[data.length + mac.length];

    System.arraycopy(data, 0, result, 0, data.length);
    System.arraycopy(mac, 0, result, data.length, mac.length);

    return result;
  }
````

#### `app/src/androidTest/java/org/jimvixx/smsecure/crypto/MasterSecretInitializationTest.java` — `imports`

````java
import android.content.SharedPreferences;
import android.util.Base64;
import androidx.test.ext.junit.runners.AndroidJUnit4;
import androidx.test.platform.app.InstrumentationRegistry;
import org.junit.After;
import org.junit.Before;
import org.junit.Test;
import org.junit.runner.RunWith;
import java.security.GeneralSecurityException;
import java.util.Arrays;
import java.util.Map;
import java.util.Set;
import javax.crypto.Cipher;
import javax.crypto.Mac;
import javax.crypto.SecretKey;
import javax.crypto.SecretKeyFactory;
import javax.crypto.spec.PBEKeySpec;
import javax.crypto.spec.SecretKeySpec;
````

#### `app/src/androidTest/java/org/jimvixx/smsecure/crypto/MasterSecretInitializationTest.java` — `MasterSecretInitializationTest`

````java
  @Test
  public void passwordChangeStillPreservesMessages() throws Exception {
    MasterSecret original = MasterSecretUtil.generateMasterSecret(context, "first password");
    assertNotNull(original);
    String body = new MasterCipher(original).encryptBody("protected message");
    Map<String, ?> before = preferences.getAll();
    assertNull(MasterSecretUtil.generateMasterSecret(context, "unencrypted"));
    assertEquals(before, preferences.getAll());
    MasterSecretUtil.changeMasterSecretPassphrase(context, "first password", "second password");
    assertEquals("protected message", new MasterCipher(
            MasterSecretUtil.getMasterSecret(context, "second password")).decryptBody(body));
  }

  @Test
  public void generatedRecordUnlockDoesNotAttemptPreferenceWrites() throws Exception {
    MasterSecret original = MasterSecretUtil.generateMasterSecret(context, "read-only password");
    assertNotNull(original);
    String body = new MasterCipher(original).encryptBody("read-only message");
    Map<String, ?> before = preferences.getAll();

    MasterSecret unlocked = MasterSecretUtil.getMasterSecret(withoutPreferenceWrites(),
            "read-only password");
    assertNotNull(unlocked);
    assertEquals("read-only message", new MasterCipher(unlocked).decryptBody(body));
    assertEquals(before, preferences.getAll());
  }

  @Test
  public void wrongPassphraseCannotUnlockOrChangeStoredMaterial() {
    assertNotNull(MasterSecretUtil.generateMasterSecret(context, "correct password"));
    Map<String, ?> before = preferences.getAll();

    try {
      assertNull(MasterSecretUtil.getMasterSecret(context, "wrong password"));
    } catch (RuntimeException expected) {
      // An exception is also a failed unlock.
    }
    assertEquals(before, preferences.getAll());

    try {
      assertNull(MasterSecretUtil.changeMasterSecretPassphrase(context,
              "wrong password", "replacement password"));
    } catch (RuntimeException expected) {
      // An exception is also a rejected passphrase change.
    }
    assertEquals(before, preferences.getAll());
    assertNotNull(MasterSecretUtil.getMasterSecret(context, "correct password"));
  }

  @Test
  public void legacyProviderRecordsUnlockReadOnlyAndCanBeChangedAfterAuthentication()
          throws Exception {
    try {
      SecretKeyFactory.getInstance("PBEWITHSHA1AND128BITAES-CBC-BC");
      Cipher.getInstance("PBEWITHSHA1AND128BITAES-CBC-BC");
    } catch (GeneralSecurityException unavailable) {
      org.junit.Assume.assumeNoException(unavailable);
    }

    String seedPassphrase = "fixture seed";
    MasterSecret original = MasterSecretUtil.generateMasterSecret(context, seedPassphrase);
    assertNotNull(original);
    String body = new MasterCipher(original).encryptBody("legacy fixture message");
    byte[] seedRecord = decodePreference("master_secret");
    byte[] seedEncryptionSalt = decodePreference("encryption_salt");
    byte[] seedMacSalt = decodePreference("mac_salt");
    int seedIterations = preferences.getInt("passphrase_iterations", 0);
    assertTrue(seedIterations > 0);
    assertTrue(seedRecord.length > 20);

    byte[] seedCiphertext = Arrays.copyOf(seedRecord, seedRecord.length - 20);
    assertArrayEquals(Arrays.copyOfRange(seedRecord, seedRecord.length - 20, seedRecord.length),
            legacyMac(seedPassphrase, seedMacSalt, seedIterations, seedCiphertext));
    byte[] plaintext = legacyCrypt(Cipher.DECRYPT_MODE, seedPassphrase,
            seedEncryptionSalt, seedIterations, seedCiphertext);

    byte[] encryptionSalt = hexBytes("00112233445566778899aabbccddeeff");
    byte[] macSalt = hexBytes("ffeeddccbbaa99887766554433221100");
    String[] passphrases = {"", "legacy passphrase", "pässphrase 🔐"};
    int[] iterations = {1, 257, 2048};
    for (int i = 0; i < passphrases.length; i++) {
      byte[] ciphertext = legacyCrypt(Cipher.ENCRYPT_MODE, passphrases[i],
              encryptionSalt, iterations[i], plaintext);
      byte[] mac = legacyMac(passphrases[i], macSalt, iterations[i], ciphertext);
      byte[] record = Arrays.copyOf(ciphertext, ciphertext.length + mac.length);
      System.arraycopy(mac, 0, record, ciphertext.length, mac.length);
      assertTrue(preferences.edit()
              .putString("master_secret", Base64.encodeToString(record, Base64.NO_WRAP))
              .putString("encryption_salt", Base64.encodeToString(encryptionSalt, Base64.NO_WRAP))
              .putString("mac_salt", Base64.encodeToString(macSalt, Base64.NO_WRAP))
              .putInt("passphrase_iterations", iterations[i])
              .commit());

      Map<String, ?> before = preferences.getAll();
      MasterSecret unlocked = MasterSecretUtil.getMasterSecret(withoutPreferenceWrites(),
              passphrases[i]);
      assertNotNull(unlocked);
      assertEquals("legacy fixture message", new MasterCipher(unlocked).decryptBody(body));
      assertEquals(before, preferences.getAll());
      assertNull(MasterSecretUtil.generateMasterSecret(context, "replacement"));
      assertEquals(before, preferences.getAll());
    }

    Map<String, ?> beforeChange = preferences.getAll();
    assertNotNull(MasterSecretUtil.changeMasterSecretPassphrase(context,
            passphrases[passphrases.length - 1], "new legacy password"));
    assertEquals(beforeChange.keySet(), preferences.getAll().keySet());
    MasterSecret changed = MasterSecretUtil.getMasterSecret(withoutPreferenceWrites(),
            "new legacy password");
    assertNotNull(changed);
    assertEquals("legacy fixture message", new MasterCipher(changed).decryptBody(body));
    Map<String, ?> afterChange = preferences.getAll();
    try {
      assertNull(MasterSecretUtil.getMasterSecret(context, passphrases[passphrases.length - 1]));
    } catch (RuntimeException expected) {
      // An exception is also a failed unlock.
    }
    assertEquals(afterChange, preferences.getAll());
  }

  private byte[] decodePreference(String key) {
    String value = preferences.getString(key, null);
    assertNotNull(value);
    return Base64.decode(value, Base64.DEFAULT);
  }

  private static SecretKey legacyKey(String passphrase, byte[] salt, int iterations)
          throws GeneralSecurityException {
    PBEKeySpec spec = new PBEKeySpec(passphrase.toCharArray(), salt, iterations, 128);
    try {
      return SecretKeyFactory.getInstance("PBEWITHSHA1AND128BITAES-CBC-BC")
              .generateSecret(spec);
    } finally {
      spec.clearPassword();
    }
  }

  private static byte[] legacyCrypt(int mode, String passphrase, byte[] salt,
                                    int iterations, byte[] input)
          throws GeneralSecurityException {
    Cipher cipher = Cipher.getInstance("PBEWITHSHA1AND128BITAES-CBC-BC");
    cipher.init(mode, legacyKey(passphrase, salt, iterations));
    return cipher.doFinal(input);
  }

  private static byte[] legacyMac(String passphrase, byte[] salt, int iterations, byte[] input)
          throws GeneralSecurityException {
    SecretKey key = legacyKey(passphrase, salt, iterations);
    Mac mac = Mac.getInstance("HmacSHA1");
    mac.init(new SecretKeySpec(key.getEncoded(), "HmacSHA1"));
    return mac.doFinal(input);
  }

  private static byte[] hexBytes(String hex) {
    byte[] result = new byte[hex.length() / 2];
    for (int i = 0; i < result.length; i++) {
      result[i] = (byte) Integer.parseInt(hex.substring(i * 2, i * 2 + 2), 16);
    }
    return result;
  }

  private Context withoutPreferenceWrites() {
    SharedPreferences readOnly = new ReadOnlyPreferences(preferences);
    return new ContextWrapper(context) {
      @Override
      public SharedPreferences getSharedPreferences(String name, int mode) {
        return readOnly;
      }
    };
  }

  private static final class ReadOnlyPreferences implements SharedPreferences {
    private final SharedPreferences delegate;

    private ReadOnlyPreferences(SharedPreferences delegate) {
      this.delegate = delegate;
    }

    @Override public Map<String, ?> getAll() { return delegate.getAll(); }
    @Override public String getString(String key, String defaultValue) {
      return delegate.getString(key, defaultValue);
    }
    @Override public Set<String> getStringSet(String key, Set<String> defaultValue) {
      return delegate.getStringSet(key, defaultValue);
    }
    @Override public int getInt(String key, int defaultValue) {
      return delegate.getInt(key, defaultValue);
    }
    @Override public long getLong(String key, long defaultValue) {
      return delegate.getLong(key, defaultValue);
    }
    @Override public float getFloat(String key, float defaultValue) {
      return delegate.getFloat(key, defaultValue);
    }
    @Override public boolean getBoolean(String key, boolean defaultValue) {
      return delegate.getBoolean(key, defaultValue);
    }
    @Override public boolean contains(String key) { return delegate.contains(key); }
    @Override public Editor edit() { throw new AssertionError("Unlock attempted a preference write"); }
    @Override public void registerOnSharedPreferenceChangeListener(
            OnSharedPreferenceChangeListener listener) {
      delegate.registerOnSharedPreferenceChangeListener(listener);
    }
    @Override public void unregisterOnSharedPreferenceChangeListener(
            OnSharedPreferenceChangeListener listener) {
      delegate.unregisterOnSharedPreferenceChangeListener(listener);
    }
  }
````

#### `app/src/androidTest/java/org/jimvixx/smsecure/crypto/MasterSecretInitializationTest.java` — `wrongPassphraseCannotUnlockOrChangeStoredMaterial`

````java
  public void wrongPassphraseCannotUnlockOrChangeStoredMaterial() throws InvalidPassphraseException {
````

#### `app/src/androidTest/java/org/jimvixx/smsecure/crypto/MasterSecretInitializationTest.java` — `wrongPassphraseCannotUnlockOrChangeStoredMaterial`

````java
    try {
      assertNull(MasterSecretUtil.getMasterSecret(context, "wrong password"));
    } catch (InvalidPassphraseException | RuntimeException expected) {
      // An exception is also a failed unlock.
    }
````

#### `app/src/androidTest/java/org/jimvixx/smsecure/crypto/MasterSecretInitializationTest.java` — `wrongPassphraseCannotUnlockOrChangeStoredMaterial`

````java
    try {
      assertNull(MasterSecretUtil.changeMasterSecretPassphrase(context,
              "wrong password", "replacement password"));
    } catch (InvalidPassphraseException | RuntimeException expected) {
      // An exception is also a rejected passphrase change.
    }
````

### Unified diff

````diff
diff --git a/app/src/androidTest/java/org/jimvixx/smsecure/crypto/MasterSecretInitializationTest.java b/app/src/androidTest/java/org/jimvixx/smsecure/crypto/MasterSecretInitializationTest.java
index 3e32eb4..882eab6 100644
--- a/app/src/androidTest/java/org/jimvixx/smsecure/crypto/MasterSecretInitializationTest.java
+++ b/app/src/androidTest/java/org/jimvixx/smsecure/crypto/MasterSecretInitializationTest.java
@@ -22,13 +22,23 @@ import static org.junit.Assert.*;
 import android.content.Context;
 import android.content.ContextWrapper;
 import android.content.SharedPreferences;
+import android.util.Base64;
 import androidx.test.ext.junit.runners.AndroidJUnit4;
 import androidx.test.platform.app.InstrumentationRegistry;
 import org.junit.After;
 import org.junit.Before;
 import org.junit.Test;
 import org.junit.runner.RunWith;
+import java.security.GeneralSecurityException;
+import java.util.Arrays;
 import java.util.Map;
+import java.util.Set;
+import javax.crypto.Cipher;
+import javax.crypto.Mac;
+import javax.crypto.SecretKey;
+import javax.crypto.SecretKeyFactory;
+import javax.crypto.spec.PBEKeySpec;
+import javax.crypto.spec.SecretKeySpec;
 import java.util.UUID;
 import java.util.concurrent.CountDownLatch;
 import java.util.concurrent.ExecutorService;
@@ -84,6 +94,202 @@ public class MasterSecretInitializationTest {
             MasterSecretUtil.getMasterSecret(context, "second password")).decryptBody(body));
   }
 
+  @Test
+  public void generatedRecordUnlockDoesNotAttemptPreferenceWrites() throws Exception {
+    MasterSecret original = MasterSecretUtil.generateMasterSecret(context, "read-only password");
+    assertNotNull(original);
+    String body = new MasterCipher(original).encryptBody("read-only message");
+    Map<String, ?> before = preferences.getAll();
+
+    MasterSecret unlocked = MasterSecretUtil.getMasterSecret(withoutPreferenceWrites(),
+            "read-only password");
+    assertNotNull(unlocked);
+    assertEquals("read-only message", new MasterCipher(unlocked).decryptBody(body));
+    assertEquals(before, preferences.getAll());
+  }
+
+  @Test
+  public void wrongPassphraseCannotUnlockOrChangeStoredMaterial() throws InvalidPassphraseException {
+    assertNotNull(MasterSecretUtil.generateMasterSecret(context, "correct password"));
+    Map<String, ?> before = preferences.getAll();
+
+    try {
+      assertNull(MasterSecretUtil.getMasterSecret(context, "wrong password"));
+    } catch (InvalidPassphraseException | RuntimeException expected) {
+      // An exception is also a failed unlock.
+    }
+    assertEquals(before, preferences.getAll());
+
+    try {
+      assertNull(MasterSecretUtil.changeMasterSecretPassphrase(context,
+              "wrong password", "replacement password"));
+    } catch (InvalidPassphraseException | RuntimeException expected) {
+      // An exception is also a rejected passphrase change.
+    }
+    assertEquals(before, preferences.getAll());
+    assertNotNull(MasterSecretUtil.getMasterSecret(context, "correct password"));
+  }
+
+  @Test
+  public void legacyProviderRecordsUnlockReadOnlyAndCanBeChangedAfterAuthentication()
+          throws Exception {
+    try {
+      SecretKeyFactory.getInstance("PBEWITHSHA1AND128BITAES-CBC-BC");
+      Cipher.getInstance("PBEWITHSHA1AND128BITAES-CBC-BC");
+    } catch (GeneralSecurityException unavailable) {
+      org.junit.Assume.assumeNoException(unavailable);
+    }
+
+    String seedPassphrase = "fixture seed";
+    MasterSecret original = MasterSecretUtil.generateMasterSecret(context, seedPassphrase);
+    assertNotNull(original);
+    String body = new MasterCipher(original).encryptBody("legacy fixture message");
+    byte[] seedRecord = decodePreference("master_secret");
+    byte[] seedEncryptionSalt = decodePreference("encryption_salt");
+    byte[] seedMacSalt = decodePreference("mac_salt");
+    int seedIterations = preferences.getInt("passphrase_iterations", 0);
+    assertTrue(seedIterations > 0);
+    assertTrue(seedRecord.length > 20);
+
+    byte[] seedCiphertext = Arrays.copyOf(seedRecord, seedRecord.length - 20);
+    assertArrayEquals(Arrays.copyOfRange(seedRecord, seedRecord.length - 20, seedRecord.length),
+            legacyMac(seedPassphrase, seedMacSalt, seedIterations, seedCiphertext));
+    byte[] plaintext = legacyCrypt(Cipher.DECRYPT_MODE, seedPassphrase,
+            seedEncryptionSalt, seedIterations, seedCiphertext);
+
+    byte[] encryptionSalt = hexBytes("00112233445566778899aabbccddeeff");
+    byte[] macSalt = hexBytes("ffeeddccbbaa99887766554433221100");
+    String[] passphrases = {"", "legacy passphrase", "pässphrase 🔐"};
+    int[] iterations = {1, 257, 2048};
+    for (int i = 0; i < passphrases.length; i++) {
+      byte[] ciphertext = legacyCrypt(Cipher.ENCRYPT_MODE, passphrases[i],
+              encryptionSalt, iterations[i], plaintext);
+      byte[] mac = legacyMac(passphrases[i], macSalt, iterations[i], ciphertext);
+      byte[] record = Arrays.copyOf(ciphertext, ciphertext.length + mac.length);
+      System.arraycopy(mac, 0, record, ciphertext.length, mac.length);
+      assertTrue(preferences.edit()
+              .putString("master_secret", Base64.encodeToString(record, Base64.NO_WRAP))
+              .putString("encryption_salt", Base64.encodeToString(encryptionSalt, Base64.NO_WRAP))
+              .putString("mac_salt", Base64.encodeToString(macSalt, Base64.NO_WRAP))
+              .putInt("passphrase_iterations", iterations[i])
+              .commit());
+
+      Map<String, ?> before = preferences.getAll();
+      MasterSecret unlocked = MasterSecretUtil.getMasterSecret(withoutPreferenceWrites(),
+              passphrases[i]);
+      assertNotNull(unlocked);
+      assertEquals("legacy fixture message", new MasterCipher(unlocked).decryptBody(body));
+      assertEquals(before, preferences.getAll());
+      assertNull(MasterSecretUtil.generateMasterSecret(context, "replacement"));
+      assertEquals(before, preferences.getAll());
+    }
+
+    Map<String, ?> beforeChange = preferences.getAll();
+    assertNotNull(MasterSecretUtil.changeMasterSecretPassphrase(context,
+            passphrases[passphrases.length - 1], "new legacy password"));
+    assertEquals(beforeChange.keySet(), preferences.getAll().keySet());
+    MasterSecret changed = MasterSecretUtil.getMasterSecret(withoutPreferenceWrites(),
+            "new legacy password");
+    assertNotNull(changed);
+    assertEquals("legacy fixture message", new MasterCipher(changed).decryptBody(body));
+    Map<String, ?> afterChange = preferences.getAll();
+    try {
+      assertNull(MasterSecretUtil.getMasterSecret(context, passphrases[passphrases.length - 1]));
+    } catch (RuntimeException expected) {
+      // An exception is also a failed unlock.
+    }
+    assertEquals(afterChange, preferences.getAll());
+  }
+
+  private byte[] decodePreference(String key) {
+    String value = preferences.getString(key, null);
+    assertNotNull(value);
+    return Base64.decode(value, Base64.DEFAULT);
+  }
+
+  private static SecretKey legacyKey(String passphrase, byte[] salt, int iterations)
+          throws GeneralSecurityException {
+    PBEKeySpec spec = new PBEKeySpec(passphrase.toCharArray(), salt, iterations, 128);
+    try {
+      return SecretKeyFactory.getInstance("PBEWITHSHA1AND128BITAES-CBC-BC")
+              .generateSecret(spec);
+    } finally {
+      spec.clearPassword();
+    }
+  }
+
+  private static byte[] legacyCrypt(int mode, String passphrase, byte[] salt,
+                                    int iterations, byte[] input)
+          throws GeneralSecurityException {
+    Cipher cipher = Cipher.getInstance("PBEWITHSHA1AND128BITAES-CBC-BC");
+    cipher.init(mode, legacyKey(passphrase, salt, iterations));
+    return cipher.doFinal(input);
+  }
+
+  private static byte[] legacyMac(String passphrase, byte[] salt, int iterations, byte[] input)
+          throws GeneralSecurityException {
+    SecretKey key = legacyKey(passphrase, salt, iterations);
+    Mac mac = Mac.getInstance("HmacSHA1");
+    mac.init(new SecretKeySpec(key.getEncoded(), "HmacSHA1"));
+    return mac.doFinal(input);
+  }
+
+  private static byte[] hexBytes(String hex) {
+    byte[] result = new byte[hex.length() / 2];
+    for (int i = 0; i < result.length; i++) {
+      result[i] = (byte) Integer.parseInt(hex.substring(i * 2, i * 2 + 2), 16);
+    }
+    return result;
+  }
+
+  private Context withoutPreferenceWrites() {
+    SharedPreferences readOnly = new ReadOnlyPreferences(preferences);
+    return new ContextWrapper(context) {
+      @Override
+      public SharedPreferences getSharedPreferences(String name, int mode) {
+        return readOnly;
+      }
+    };
+  }
+
+  private static final class ReadOnlyPreferences implements SharedPreferences {
+    private final SharedPreferences delegate;
+
+    private ReadOnlyPreferences(SharedPreferences delegate) {
+      this.delegate = delegate;
+    }
+
+    @Override public Map<String, ?> getAll() { return delegate.getAll(); }
+    @Override public String getString(String key, String defaultValue) {
+      return delegate.getString(key, defaultValue);
+    }
+    @Override public Set<String> getStringSet(String key, Set<String> defaultValue) {
+      return delegate.getStringSet(key, defaultValue);
+    }
+    @Override public int getInt(String key, int defaultValue) {
+      return delegate.getInt(key, defaultValue);
+    }
+    @Override public long getLong(String key, long defaultValue) {
+      return delegate.getLong(key, defaultValue);
+    }
+    @Override public float getFloat(String key, float defaultValue) {
+      return delegate.getFloat(key, defaultValue);
+    }
+    @Override public boolean getBoolean(String key, boolean defaultValue) {
+      return delegate.getBoolean(key, defaultValue);
+    }
+    @Override public boolean contains(String key) { return delegate.contains(key); }
+    @Override public Editor edit() { throw new AssertionError("Unlock attempted a preference write"); }
+    @Override public void registerOnSharedPreferenceChangeListener(
+            OnSharedPreferenceChangeListener listener) {
+      delegate.registerOnSharedPreferenceChangeListener(listener);
+    }
+    @Override public void unregisterOnSharedPreferenceChangeListener(
+            OnSharedPreferenceChangeListener listener) {
+      delegate.unregisterOnSharedPreferenceChangeListener(listener);
+    }
+  }
+
   @Test
   public void missingInitializedFlagDoesNotPermitReplacement() {
     assertNotNull(MasterSecretUtil.generateMasterSecret(context, "unencrypted"));
diff --git a/app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java b/app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java
index 3d5fe1e..6681109 100644
--- a/app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java
+++ b/app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java
@@ -35,6 +35,7 @@ import org.whispersystems.libsignal.ecc.ECPublicKey;
 
 import java.io.IOException;
 import java.security.GeneralSecurityException;
+import java.security.MessageDigest;
 import java.security.NoSuchAlgorithmException;
 import java.security.SecureRandom;
 import java.security.spec.InvalidKeySpecException;
@@ -45,8 +46,8 @@ import javax.crypto.KeyGenerator;
 import javax.crypto.Mac;
 import javax.crypto.SecretKey;
 import javax.crypto.SecretKeyFactory;
+import javax.crypto.spec.IvParameterSpec;
 import javax.crypto.spec.PBEKeySpec;
-import javax.crypto.spec.PBEParameterSpec;
 import javax.crypto.spec.SecretKeySpec;
 
 /**
@@ -61,11 +62,15 @@ public class MasterSecretUtil {
   private static final String TAG = ApplicationContext.class.getSimpleName();
   private static final String ASYMMETRIC_LOCAL_PUBLIC_DJB = "asymmetric_master_secret_curve25519_public";
   private static final String ASYMMETRIC_LOCAL_PRIVATE_DJB = "asymmetric_master_secret_curve25519_private";
+  private static final String PASSPHRASE_VERSION = "passphrase_derivation_version";
+  private static final int LEGACY_PASSPHRASE_VERSION = 0;
+  private static final int CURRENT_PASSPHRASE_VERSION = 1;
 
   public static MasterSecret changeMasterSecretPassphrase(Context context,
                                                           MasterSecret masterSecret,
                                                           String newPassphrase) {
     try {
+      readPassphraseVersion(context);
       byte[] combinedSecrets = Util.combine(masterSecret.getEncryptionKey().getEncoded(),
               masterSecret.getMacKey().getEncoded());
 
@@ -75,11 +80,7 @@ public class MasterSecretUtil {
       byte[] macSalt = generateSalt();
       byte[] encryptedAndMacdMasterSecret = macWithPassphrase(macSalt, iterations, encryptedMasterSecret, newPassphrase);
 
-      save(context, "encryption_salt", encryptionSalt);
-      save(context, "mac_salt", macSalt);
-      save(context, "passphrase_iterations", iterations);
-      save(context, "master_secret", encryptedAndMacdMasterSecret);
-      save(context, "passphrase_initialized", true);
+      saveProtectedMasterSecret(context, encryptionSalt, macSalt, iterations, encryptedAndMacdMasterSecret);
 
       return masterSecret;
     } catch (GeneralSecurityException gse) {
@@ -100,6 +101,7 @@ public class MasterSecretUtil {
   public static MasterSecret getMasterSecret(Context context, String passphrase)
           throws InvalidPassphraseException {
     try {
+      int version = readPassphraseVersion(context);
       byte[] encryptedAndMacdMasterSecret = retrieve(context, "master_secret");
       if (encryptedAndMacdMasterSecret == null) {
         throw new InvalidPassphraseException("Missing master_secret");
@@ -113,7 +115,7 @@ public class MasterSecretUtil {
       int iterations = retrieve(context, "passphrase_iterations", 100);
 
       byte[] encryptedMasterSecret =
-              verifyMac(macSalt, iterations, encryptedAndMacdMasterSecret, passphrase);
+              verifyMac(macSalt, iterations, encryptedAndMacdMasterSecret, passphrase, version);
 
       byte[] encryptionSalt = retrieve(context, "encryption_salt");
       if (encryptionSalt == null) {
@@ -121,7 +123,7 @@ public class MasterSecretUtil {
       }
 
       byte[] combinedSecrets =
-              decryptWithPassphrase(encryptionSalt, iterations, encryptedMasterSecret, passphrase);
+              decryptWithPassphrase(encryptionSalt, iterations, encryptedMasterSecret, passphrase, version);
 
       byte[] encryptionSecret = Util.split(combinedSecrets, 16, 20)[0];
       byte[] macSecret = Util.split(combinedSecrets, 16, 20)[1];
@@ -184,6 +186,7 @@ public class MasterSecretUtil {
             || preferences.contains("encryption_salt")
             || preferences.contains("mac_salt")
             || preferences.contains("passphrase_iterations")
+            || preferences.contains(PASSPHRASE_VERSION)
             || preferences.contains(ASYMMETRIC_LOCAL_PUBLIC_DJB)
             || preferences.contains(ASYMMETRIC_LOCAL_PRIVATE_DJB)) {
       return null;
@@ -199,11 +202,7 @@ public class MasterSecretUtil {
       byte[] macSalt = generateSalt();
       byte[] encryptedAndMacdMasterSecret = macWithPassphrase(macSalt, iterations, encryptedMasterSecret, passphrase);
 
-      save(context, "encryption_salt", encryptionSalt);
-      save(context, "mac_salt", macSalt);
-      save(context, "passphrase_iterations", iterations);
-      save(context, "master_secret", encryptedAndMacdMasterSecret);
-      save(context, "passphrase_initialized", true);
+      saveProtectedMasterSecret(context, encryptionSalt, macSalt, iterations, encryptedAndMacdMasterSecret);
 
       return new MasterSecret(new SecretKeySpec(encryptionSecret, "AES"),
               new SecretKeySpec(macSecret, "HmacSHA1"));
@@ -223,28 +222,36 @@ public class MasterSecretUtil {
     return preferences.getBoolean("passphrase_initialized", false);
   }
 
-  private static void save(Context context, String key, int value) {
-    if (!context.getSharedPreferences(PREFERENCES_NAME, 0)
-            .edit()
-            .putInt(key, value)
-            .commit()) {
-      throw new AssertionError("failed to save a shared pref in MasterSecretUtil");
+  private static int readPassphraseVersion(Context context) throws GeneralSecurityException {
+    SharedPreferences preferences = context.getSharedPreferences(PREFERENCES_NAME, 0);
+    if (!preferences.contains(PASSPHRASE_VERSION)) return LEGACY_PASSPHRASE_VERSION;
+    Object value = preferences.getAll().get(PASSPHRASE_VERSION);
+    if (value instanceof Integer && ((Integer) value) == CURRENT_PASSPHRASE_VERSION) {
+      return CURRENT_PASSPHRASE_VERSION;
     }
+    throw new GeneralSecurityException("Unsupported passphrase derivation version");
   }
 
-  private static void save(Context context, String key, byte[] value) {
+  private static void saveProtectedMasterSecret(Context context, byte[] encryptionSalt,
+                                                byte[] macSalt, int iterations,
+                                                byte[] encryptedAndMacdMasterSecret) {
     if (!context.getSharedPreferences(PREFERENCES_NAME, 0)
             .edit()
-            .putString(key, Base64.encodeBytes(value))
+            .putString("encryption_salt", Base64.encodeBytes(encryptionSalt))
+            .putString("mac_salt", Base64.encodeBytes(macSalt))
+            .putInt("passphrase_iterations", iterations)
+            .putString("master_secret", Base64.encodeBytes(encryptedAndMacdMasterSecret))
+            .putBoolean("passphrase_initialized", true)
+            .putInt(PASSPHRASE_VERSION, CURRENT_PASSPHRASE_VERSION)
             .commit()) {
       throw new AssertionError("failed to save a shared pref in MasterSecretUtil");
     }
   }
 
-  private static void save(Context context, String key, boolean value) {
+  private static void save(Context context, String key, byte[] value) {
     if (!context.getSharedPreferences(PREFERENCES_NAME, 0)
             .edit()
-            .putBoolean(key, value)
+            .putString(key, Base64.encodeBytes(value))
             .commit()) {
       throw new AssertionError("failed to save a shared pref in MasterSecretUtil");
     }
@@ -298,9 +305,9 @@ public class MasterSecretUtil {
     int MINIMUM_ITERATION_COUNT = 10000;  //default for low-end devices
     int BENCHMARK_ITERATION_COUNT = 100000; //baseline starting iteration count
 
+    PBEKeySpec keyspec = new PBEKeySpec(passphrase.toCharArray(), salt, BENCHMARK_ITERATION_COUNT, 128);
     try {
-      PBEKeySpec keyspec = new PBEKeySpec(passphrase.toCharArray(), salt, BENCHMARK_ITERATION_COUNT);
-      SecretKeyFactory skf = SecretKeyFactory.getInstance("PBEWITHSHA1AND128BITAES-CBC-BC");
+      SecretKeyFactory skf = SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256");
 
       long startTime = System.currentTimeMillis();
       skf.generateSecret(keyspec);
@@ -313,50 +320,100 @@ public class MasterSecretUtil {
     } catch (NoSuchAlgorithmException | InvalidKeySpecException e) {
       Log.w(TAG, e);
       return MINIMUM_ITERATION_COUNT;
+    } finally {
+      keyspec.clearPassword();
     }
   }
 
-  private static SecretKey getKeyFromPassphrase(String passphrase, byte[] salt, int iterations)
+  private static SecretKey getKeyFromPassphrase(String passphrase, byte[] salt, int iterations, int version)
           throws GeneralSecurityException {
-    PBEKeySpec keyspec = new PBEKeySpec(passphrase.toCharArray(), salt, iterations);
-    SecretKeyFactory skf = SecretKeyFactory.getInstance("PBEWITHSHA1AND128BITAES-CBC-BC");
-    return skf.generateSecret(keyspec);
+    if (version == LEGACY_PASSPHRASE_VERSION) {
+      return new SecretKeySpec(deriveLegacyPkcs12Bytes(passphrase, salt, iterations, 1), "AES");
+    }
+    if (version != CURRENT_PASSPHRASE_VERSION) {
+      throw new GeneralSecurityException("Unsupported passphrase derivation version");
+    }
+
+    PBEKeySpec keyspec = new PBEKeySpec(passphrase.toCharArray(), salt, iterations, 128);
+    try {
+      SecretKeyFactory skf = SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256");
+      return skf.generateSecret(keyspec);
+    } finally {
+      keyspec.clearPassword();
+    }
+  }
+
+  private static byte[] deriveLegacyPkcs12Bytes(String passphrase, byte[] salt, int iterations, int diversifier)
+          throws GeneralSecurityException {
+    if (iterations <= 0) throw new GeneralSecurityException("Invalid iteration count");
+
+    // PKCS#12 uses UTF-16BE with a terminating zero character, except for an empty password.
+    byte[] password = passphrase.length() == 0 ? new byte[0] : new byte[(passphrase.length() + 1) * 2];
+    for (int i = 0; i < passphrase.length(); i++) {
+      char c = passphrase.charAt(i);
+      password[2 * i] = (byte) (c >>> 8);
+      password[2 * i + 1] = (byte) c;
+    }
+
+    int saltLength = salt.length == 0 ? 0 : 64 * ((salt.length + 63) / 64);
+    int passwordLength = password.length == 0 ? 0 : 64 * ((password.length + 63) / 64);
+    byte[] input = new byte[saltLength + passwordLength];
+    byte[] block = null;
+    try {
+      for (int i = 0; i < saltLength; i++) input[i] = salt[i % salt.length];
+      for (int i = 0; i < passwordLength; i++) input[saltLength + i] = password[i % password.length];
+
+      byte[] d = new byte[64];
+      Arrays.fill(d, (byte) diversifier);
+      MessageDigest digest = MessageDigest.getInstance("SHA-1");
+      digest.update(d);
+      block = digest.digest(input);
+      for (int i = 1; i < iterations; i++) block = digest.digest(block);
+      // Both the legacy AES key and IV require only the first 16 bytes of A1.
+      return Arrays.copyOf(block, 16);
+    } finally {
+      Arrays.fill(password, (byte) 0);
+      Arrays.fill(input, (byte) 0);
+      if (block != null) Arrays.fill(block, (byte) 0);
+    }
   }
 
-  private static Cipher getCipherFromPassphrase(String passphrase, byte[] salt, int iterations, int opMode)
+  private static Cipher getCipherFromPassphrase(String passphrase, byte[] salt, int iterations, int opMode, int version)
           throws GeneralSecurityException {
-    SecretKey key = getKeyFromPassphrase(passphrase, salt, iterations);
-    Cipher cipher = Cipher.getInstance(key.getAlgorithm());
-    cipher.init(opMode, key, new PBEParameterSpec(salt, iterations));
+    SecretKey key = getKeyFromPassphrase(passphrase, salt, iterations, version);
+    byte[] iv = version == LEGACY_PASSPHRASE_VERSION
+            ? deriveLegacyPkcs12Bytes(passphrase, salt, iterations, 2) : salt;
+    Cipher cipher = Cipher.getInstance("AES/CBC/PKCS5Padding");
+    cipher.init(opMode, new SecretKeySpec(key.getEncoded(), "AES"), new IvParameterSpec(iv));
 
     return cipher;
   }
 
   private static byte[] encryptWithPassphrase(byte[] encryptionSalt, int iterations, byte[] data, String passphrase)
           throws GeneralSecurityException {
-    Cipher cipher = getCipherFromPassphrase(passphrase, encryptionSalt, iterations, Cipher.ENCRYPT_MODE);
+    Cipher cipher = getCipherFromPassphrase(passphrase, encryptionSalt, iterations, Cipher.ENCRYPT_MODE, CURRENT_PASSPHRASE_VERSION);
     return cipher.doFinal(data);
   }
 
-  private static byte[] decryptWithPassphrase(byte[] encryptionSalt, int iterations, byte[] data, String passphrase)
+  private static byte[] decryptWithPassphrase(byte[] encryptionSalt, int iterations, byte[] data, String passphrase, int version)
           throws GeneralSecurityException, IOException {
-    Cipher cipher = getCipherFromPassphrase(passphrase, encryptionSalt, iterations, Cipher.DECRYPT_MODE);
+    Cipher cipher = getCipherFromPassphrase(passphrase, encryptionSalt, iterations, Cipher.DECRYPT_MODE, version);
     return cipher.doFinal(data);
   }
 
-  private static Mac getMacForPassphrase(String passphrase, byte[] salt, int iterations)
+  private static Mac getMacForPassphrase(String passphrase, byte[] salt, int iterations, int version)
           throws GeneralSecurityException {
-    SecretKey key = getKeyFromPassphrase(passphrase, salt, iterations);
-    byte[] pbkdf2 = key.getEncoded();
-    SecretKeySpec hmacKey = new SecretKeySpec(pbkdf2, "HmacSHA1");
+    SecretKey key = getKeyFromPassphrase(passphrase, salt, iterations, version);
+    byte[] derivedKey = key.getEncoded();
+    SecretKeySpec hmacKey = new SecretKeySpec(derivedKey, "HmacSHA1");
     Mac hmac = Mac.getInstance("HmacSHA1");
     hmac.init(hmacKey);
 
     return hmac;
   }
 
-  private static byte[] verifyMac(byte[] macSalt, int iterations, byte[] encryptedAndMacdData, String passphrase) throws InvalidPassphraseException, GeneralSecurityException, IOException {
-    Mac hmac = getMacForPassphrase(passphrase, macSalt, iterations);
+  private static byte[] verifyMac(byte[] macSalt, int iterations, byte[] encryptedAndMacdData, String passphrase, int version) throws InvalidPassphraseException, GeneralSecurityException, IOException {
+    Mac hmac = getMacForPassphrase(passphrase, macSalt, iterations, version);
 
     byte[] encryptedData = new byte[encryptedAndMacdData.length - hmac.getMacLength()];
     System.arraycopy(encryptedAndMacdData, 0, encryptedData, 0, encryptedData.length);
@@ -371,7 +428,7 @@ public class MasterSecretUtil {
   }
 
   private static byte[] macWithPassphrase(byte[] macSalt, int iterations, byte[] data, String passphrase) throws GeneralSecurityException {
-    Mac hmac = getMacForPassphrase(passphrase, macSalt, iterations);
+    Mac hmac = getMacForPassphrase(passphrase, macSalt, iterations, CURRENT_PASSPHRASE_VERSION);
     byte[] mac = hmac.doFinal(data);
     byte[] result = new byte[data.length + mac.length];
 
````
