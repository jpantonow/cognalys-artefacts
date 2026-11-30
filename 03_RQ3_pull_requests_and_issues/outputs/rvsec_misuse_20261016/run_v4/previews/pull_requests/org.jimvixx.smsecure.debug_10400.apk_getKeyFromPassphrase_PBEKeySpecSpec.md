<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use compliant PBKDF2 for master-secret derivation

**Repository:** `jimvixx/ShortMessageSecure`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `0026332a2247` |
| Solution revision | `f301156e25` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `0060dbef9892603930e517f06ab0f9ef7ca45ecf` |

**Notes before approving** (for you; not part of the pull request):

- Maintainer decision: the new code no longer uses macSalt (read by verifyMac in app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java; defined at a parameter of verifyMac); iterations (read by verifyMac in app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java; defined at a parameter of verifyMac); passphrase (read by verifyMac in app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java; defined at a parameter of verifyMac), which the original result depended on.
- `REJECTS_CALLER_SUPPLIED_VALUE`: the patch makes the method reject values its callers may already pass -- a user setting, a stored record or a protocol field -- so existing users stop working: iterations: if (iterations <= 0) -> throw new GeneralSecurityException(                                      );. Keep accepting the values existing callers supply (for example keep the old value working for stored data while new data uses a compliant one), or decide that no client-only fix is safe.
- `RENAME_REFERENCES_NOT_UPDATED`: app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java: 2 reference(s) to macWithPassphrase must move to macCurrent; the edits move 2 and write 1 reference(s) to macCurrent
- `RENAME_REFERENCES_NOT_UPDATED`: app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java: 2 reference(s) to getKeyFromPassphrase must move to getLegacyMacForPassphrase; the edits move 2 and write 1 reference(s) to getLegacyMacForPassphrase
- compatibility_contract: The patch must preserve verification and decryption of master-secret records written by prior versions, including their stored salts and iteration counts, or provide a reviewed migration/recovery path. The source establishes local persistence and later recovery, but not every existing-record, backup, or external-consumer contract.
- runtime_behavior: A reviewer must validate on supported Android deployments that the selected allowlisted KDF is available and that the derived key length remains accepted by the Cipher and HMAC consumers. Gradle compilation, unit tests, androidTest compilation, and source rechecking cannot establish provider selection or device runtime behavior.
- Validate legacy persisted-record recovery before publication: records without the new derivation marker, including historical salt and iteration values and the historical missing-iteration default of 100, must still verify and decrypt; successful authentication must rewrite them into the current versioned format. [CLM-004]
- Validate on the supported Android device/provider matrix that PBKDF2WithHmacSHA256 is available and that the explicit 128-bit derived AES key remains accepted by the downstream Cipher and HMAC consumers. Provider selection and runtime compatibility are not established by the packet. [CLM-005]

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 0026332a2247
```

This flag is a publication authorization; build success alone does not approve the finding.

What keeps it review-only after validation:

- compatibility_contract: The patch must preserve verification and decryption of master-secret records written by prior versions, including their stored salts and iteration counts, or provide a reviewed migration/recovery path. The source establishes local persistence and later recovery, but not every existing-record, backup, or external-consumer contract.

---

## Summary

I found that `getKeyFromPassphrase` used the three-argument `PBEKeySpec` constructor and an excluded `SecretKeyFactory` algorithm. This violates the `PBEKeySpecSpec` usage rule, which requires the four-argument constructor.

I replaced current derivation with 128-bit `PBKDF2WithHmacSHA256`, explicit key length, and a minimum iteration count. I added versioned KDF and IV storage, shared current-format persistence, and recovery of unmarked historical records through a byte-compatible path before migration after successful authentication and decryption. This also removes the related `SecretKeyFactory` violation on the `getKeyFromPassphrase` path.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.

## Checklist

- [ ] I read the contribution guidelines.
- [ ] I manually tested my changes on a device or emulator, where applicable.
- [ ] I updated `CHANGELOG.md` if the change affects users.
- [ ] I self-reviewed this pull request for correctness, formatting, and unintended changes.

## Testing

Describe how this was tested.

## Notes

Add any extra context, screenshots, migration notes, or follow-up work here.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java` — `security imports`

````java
import java.security.GeneralSecurityException;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
````

#### `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java` — `PBEParameterSpec import`

````java
// Deleted: PBEParameterSpec import
````

#### `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java` — `master-secret derivation format constants`

````java
  private static final String ASYMMETRIC_LOCAL_PUBLIC_DJB = "asymmetric_master_secret_curve25519_public";
  private static final String ASYMMETRIC_LOCAL_PRIVATE_DJB = "asymmetric_master_secret_curve25519_private";
  private static final String MASTER_SECRET_FORMAT = "master_secret_format";
  private static final String PASSPHRASE_KDF_ALGORITHM = "passphrase_kdf_algorithm";
  private static final String PASSPHRASE_KDF_KEY_LENGTH = "passphrase_kdf_key_length";
  private static final String ENCRYPTION_IV = "encryption_iv";
  private static final int CURRENT_MASTER_SECRET_FORMAT = 1;
  private static final String CURRENT_KDF_ALGORITHM = "PBKDF2WithHmacSHA256";
  private static final int DERIVED_KEY_LENGTH_BITS = 128;
  private static final int MINIMUM_ITERATION_COUNT = 10000;
````

#### `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java` — `changeMasterSecretPassphrase(Context, MasterSecret, String)`

````java
  public static MasterSecret changeMasterSecretPassphrase(Context context,
                                                          MasterSecret masterSecret,
                                                          String newPassphrase) {
    try {
      byte[] combinedSecrets = Util.combine(masterSecret.getEncryptionKey().getEncoded(),
              masterSecret.getMacKey().getEncoded());

      persistCurrentMasterSecret(context, combinedSecrets, newPassphrase);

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
      byte[] combinedSecrets = recoverMasterSecret(context, passphrase);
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
            || preferences.contains(ASYMMETRIC_LOCAL_PUBLIC_DJB)
            || preferences.contains(ASYMMETRIC_LOCAL_PRIVATE_DJB)) {
      return null;
    }

    try {
      byte[] encryptionSecret = generateEncryptionSecret();
      byte[] macSecret = generateMacSecret();
      byte[] masterSecret = Util.combine(encryptionSecret, macSecret);
      persistCurrentMasterSecret(context, masterSecret, passphrase);

      return new MasterSecret(new SecretKeySpec(encryptionSecret, "AES"),
              new SecretKeySpec(macSecret, "HmacSHA1"));
    } catch (GeneralSecurityException e) {
      Log.w(TAG, e);
      return null;
    }
  }
````

#### `app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java` — `iteration generation, key derivation, verifier/recovery, encryption, MAC, and compatibility helpers`

````java
  private static int generateIterationCount(String passphrase, byte[] salt) {
    int TARGET_ITERATION_TIME = 1000;   //ms
    int BENCHMARK_ITERATION_COUNT = 100000; //baseline starting iteration count

    try {
      PBEKeySpec keyspec = new PBEKeySpec(passphrase.toCharArray(), salt, BENCHMARK_ITERATION_COUNT,
              DERIVED_KEY_LENGTH_BITS);
      SecretKeyFactory skf = SecretKeyFactory.getInstance(CURRENT_KDF_ALGORITHM);

      long startTime = System.currentTimeMillis();
      skf.generateSecret(keyspec);
      long finishTime = System.currentTimeMillis();
      long elapsedTime = Math.max(1, finishTime - startTime);

      int scaledIterationTarget = (int) (((double) BENCHMARK_ITERATION_COUNT / (double) elapsedTime)
              * TARGET_ITERATION_TIME);

      if (scaledIterationTarget < MINIMUM_ITERATION_COUNT) return MINIMUM_ITERATION_COUNT;
      else return Math.min(scaledIterationTarget, BENCHMARK_ITERATION_COUNT);
    } catch (NoSuchAlgorithmException | InvalidKeySpecException e) {
      Log.w(TAG, e);
      return MINIMUM_ITERATION_COUNT;
    }
  }

  private static byte[] recoverMasterSecret(Context context, String passphrase)
          throws GeneralSecurityException, IOException, InvalidPassphraseException {
    SharedPreferences preferences = context.getSharedPreferences(PREFERENCES_NAME, 0);
    byte[] encryptedAndMacdMasterSecret = retrieve(context, "master_secret");
    byte[] macSalt = retrieve(context, "mac_salt");
    byte[] encryptionSalt = retrieve(context, "encryption_salt");

    if (encryptedAndMacdMasterSecret == null) {
      throw new InvalidPassphraseException("Missing master_secret");
    }
    if (macSalt == null) {
      throw new InvalidPassphraseException("Missing mac_salt");
    }
    if (encryptionSalt == null) {
      throw new InvalidPassphraseException("Missing encryption_salt");
    }

    int iterations = retrieve(context, "passphrase_iterations", 100);
    boolean isCurrentFormat = preferences.getInt(MASTER_SECRET_FORMAT, 0) == CURRENT_MASTER_SECRET_FORMAT;
    byte[] encryptedMasterSecret;
    byte[] combinedSecrets;

    if (isCurrentFormat) {
      byte[] encryptionIv = retrieve(context, ENCRYPTION_IV);
      if (encryptionIv == null) {
        throw new InvalidPassphraseException("Missing encryption_iv");
      }
      if (iterations < MINIMUM_ITERATION_COUNT) {
        throw new InvalidPassphraseException("Invalid current passphrase_iterations");
      }

      encryptedMasterSecret = verifyCurrentMac(macSalt, iterations, encryptedAndMacdMasterSecret, passphrase);
      combinedSecrets = decryptCurrent(encryptionSalt, encryptionIv, iterations, encryptedMasterSecret, passphrase);
    } else {
      encryptedMasterSecret = verifyLegacyMac(macSalt, iterations, encryptedAndMacdMasterSecret, passphrase);
      combinedSecrets = decryptLegacy(encryptionSalt, iterations, encryptedMasterSecret, passphrase);

      // Rewrite only after both legacy authentication and decryption have succeeded.
      persistCurrentMasterSecret(context, combinedSecrets, passphrase);
    }

    return combinedSecrets;
  }

  private static void persistCurrentMasterSecret(Context context, byte[] masterSecret, String passphrase)
          throws GeneralSecurityException {
    byte[] encryptionSalt = generateSalt();
    byte[] macSalt = generateSalt();
    byte[] encryptionIv = generateSalt();
    int iterations = generateIterationCount(passphrase, encryptionSalt);
    byte[] encryptedMasterSecret = encryptCurrent(encryptionSalt, encryptionIv, iterations, masterSecret, passphrase);
    byte[] encryptedAndMacdMasterSecret = macCurrent(macSalt, iterations, encryptedMasterSecret, passphrase);

    SharedPreferences.Editor editor = context.getSharedPreferences(PREFERENCES_NAME, 0)
            .edit()
            .putInt(MASTER_SECRET_FORMAT, CURRENT_MASTER_SECRET_FORMAT)
            .putString(PASSPHRASE_KDF_ALGORITHM, CURRENT_KDF_ALGORITHM)
            .putInt(PASSPHRASE_KDF_KEY_LENGTH, DERIVED_KEY_LENGTH_BITS)
            .putString("encryption_salt", Base64.encodeBytes(encryptionSalt))
            .putString("mac_salt", Base64.encodeBytes(macSalt))
            .putString(ENCRYPTION_IV, Base64.encodeBytes(encryptionIv))
            .putInt("passphrase_iterations", iterations)
            .putString("master_secret", Base64.encodeBytes(encryptedAndMacdMasterSecret))
            .putBoolean("passphrase_initialized", true);

    if (!editor.commit()) {
      throw new AssertionError("failed to save a shared pref in MasterSecretUtil");
    }
  }

  private static SecretKey deriveCurrentKey(String passphrase, byte[] salt, int iterations)
          throws GeneralSecurityException {
    PBEKeySpec keyspec = new PBEKeySpec(passphrase.toCharArray(), salt, iterations, DERIVED_KEY_LENGTH_BITS);
    SecretKeyFactory skf = SecretKeyFactory.getInstance(CURRENT_KDF_ALGORITHM);
    return new SecretKeySpec(skf.generateSecret(keyspec).getEncoded(), "AES");
  }

  private static byte[] encryptCurrent(byte[] encryptionSalt, byte[] encryptionIv, int iterations,
                                       byte[] data, String passphrase) throws GeneralSecurityException {
    Cipher cipher = Cipher.getInstance("AES/CBC/PKCS5Padding");
    cipher.init(Cipher.ENCRYPT_MODE, deriveCurrentKey(passphrase, encryptionSalt, iterations),
            new javax.crypto.spec.IvParameterSpec(encryptionIv));
    return cipher.doFinal(data);
  }

  private static byte[] decryptCurrent(byte[] encryptionSalt, byte[] encryptionIv, int iterations,
                                       byte[] data, String passphrase) throws GeneralSecurityException {
    Cipher cipher = Cipher.getInstance("AES/CBC/PKCS5Padding");
    cipher.init(Cipher.DECRYPT_MODE, deriveCurrentKey(passphrase, encryptionSalt, iterations),
            new javax.crypto.spec.IvParameterSpec(encryptionIv));
    return cipher.doFinal(data);
  }

  private static Mac getCurrentMacForPassphrase(String passphrase, byte[] salt, int iterations)
          throws GeneralSecurityException {
    SecretKey key = deriveCurrentKey(passphrase, salt, iterations);
    Mac hmac = Mac.getInstance("HmacSHA256");
    hmac.init(new SecretKeySpec(key.getEncoded(), "HmacSHA256"));
    return hmac;
  }

  private static byte[] verifyCurrentMac(byte[] macSalt, int iterations, byte[] encryptedAndMacdData,
                                         String passphrase)
          throws InvalidPassphraseException, GeneralSecurityException {
    return verifyMac(getCurrentMacForPassphrase(passphrase, macSalt, iterations), encryptedAndMacdData);
  }

  private static byte[] macCurrent(byte[] macSalt, int iterations, byte[] data, String passphrase)
          throws GeneralSecurityException {
    return appendMac(getCurrentMacForPassphrase(passphrase, macSalt, iterations), data);
  }

  private static byte[] decryptLegacy(byte[] encryptionSalt, int iterations, byte[] data, String passphrase)
          throws GeneralSecurityException {
    byte[] keyBytes = deriveLegacyMaterial(passphrase, encryptionSalt, iterations, 1, 16);
    byte[] ivBytes = deriveLegacyMaterial(passphrase, encryptionSalt, iterations, 2, 16);
    Cipher cipher = Cipher.getInstance("AES/CBC/PKCS5Padding");
    cipher.init(Cipher.DECRYPT_MODE, new SecretKeySpec(keyBytes, "AES"),
            new javax.crypto.spec.IvParameterSpec(ivBytes));
    return cipher.doFinal(data);
  }

  private static Mac getLegacyMacForPassphrase(String passphrase, byte[] salt, int iterations)
          throws GeneralSecurityException {
    byte[] keyBytes = deriveLegacyMaterial(passphrase, salt, iterations, 1, 16);
    Mac hmac = Mac.getInstance("HmacSHA1");
    hmac.init(new SecretKeySpec(keyBytes, "HmacSHA1"));
    return hmac;
  }

  private static byte[] verifyLegacyMac(byte[] macSalt, int iterations, byte[] encryptedAndMacdData,
                                        String passphrase)
          throws InvalidPassphraseException, GeneralSecurityException {
    return verifyMac(getLegacyMacForPassphrase(passphrase, macSalt, iterations), encryptedAndMacdData);
  }

  private static byte[] verifyMac(Mac hmac, byte[] encryptedAndMacdData)
          throws InvalidPassphraseException {
    if (encryptedAndMacdData.length < hmac.getMacLength()) {
      throw new InvalidPassphraseException("MAC Error");
    }

    byte[] encryptedData = new byte[encryptedAndMacdData.length - hmac.getMacLength()];
    System.arraycopy(encryptedAndMacdData, 0, encryptedData, 0, encryptedData.length);

    byte[] givenMac = new byte[hmac.getMacLength()];
    System.arraycopy(encryptedAndMacdData, encryptedAndMacdData.length - hmac.getMacLength(), givenMac, 0,
            givenMac.length);

    if (Arrays.equals(givenMac, hmac.doFinal(encryptedData))) return encryptedData;
    else throw new InvalidPassphraseException("MAC Error");
  }

  private static byte[] appendMac(Mac hmac, byte[] data) {
    byte[] mac = hmac.doFinal(data);
    byte[] result = new byte[data.length + mac.length];

    System.arraycopy(data, 0, result, 0, data.length);
    System.arraycopy(mac, 0, result, data.length, mac.length);

    return result;
  }

  private static byte[] deriveLegacyMaterial(String passphrase, byte[] salt, int iterations, int purpose,
                                             int length) throws GeneralSecurityException {
    if (iterations <= 0) {
      throw new GeneralSecurityException("Invalid legacy passphrase_iterations");
    }

    final int digestLength = 20;
    final int blockLength = 64;
    byte[] password = getPkcs12PasswordBytes(passphrase.toCharArray());
    byte[] diversifier = new byte[blockLength];
    Arrays.fill(diversifier, (byte) purpose);
    byte[] expandedSalt = expandToBlocks(salt, blockLength);
    byte[] expandedPassword = expandToBlocks(password, blockLength);
    byte[] input = new byte[expandedSalt.length + expandedPassword.length];
    System.arraycopy(expandedSalt, 0, input, 0, expandedSalt.length);
    System.arraycopy(expandedPassword, 0, input, expandedSalt.length, expandedPassword.length);

    byte[] material = new byte[length];
    MessageDigest digest = MessageDigest.getInstance("SHA-1");
    int offset = 0;
    while (offset < length) {
      digest.update(diversifier);
      digest.update(input);
      byte[] a = digest.digest();
      for (int i = 1; i < iterations; i++) {
        a = digest.digest(a);
      }

      byte[] b = new byte[blockLength];
      for (int i = 0; i < b.length; i++) {
        b[i] = a[i % digestLength];
      }
      for (int i = 0; i < input.length; i += blockLength) {
        addOne(input, i, b);
      }

      int copyLength = Math.min(a.length, length - offset);
      System.arraycopy(a, 0, material, offset, copyLength);
      offset += copyLength;
    }

    return material;
  }

  private static byte[] getPkcs12PasswordBytes(char[] password) {
    if (password.length == 0) return new byte[0];

    byte[] bytes = new byte[(password.length + 1) * 2];
    for (int i = 0; i < password.length; i++) {
      bytes[i * 2] = (byte) (password[i] >>> 8);
      bytes[(i * 2) + 1] = (byte) password[i];
    }
    return bytes;
  }

  private static byte[] expandToBlocks(byte[] source, int blockLength) {
    if (source.length == 0) return new byte[0];

    int length = blockLength * ((source.length + blockLength - 1) / blockLength);
    byte[] expanded = new byte[length];
    for (int i = 0; i < expanded.length; i++) {
      expanded[i] = source[i % source.length];
    }
    return expanded;
  }

  private static void addOne(byte[] target, int offset, byte[] addend) {
    int carry = 1;
    for (int i = addend.length - 1; i >= 0; i--) {
      int sum = (target[offset + i] & 0xff) + (addend[i] & 0xff) + carry;
      target[offset + i] = (byte) sum;
      carry = sum >>> 8;
    }
  }
}
````

### Unified diff

````diff
diff --git a/app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java b/app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java
index 3d5fe1e..3e08377 100644
--- a/app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java
+++ b/app/src/main/java/org/jimvixx/smsecure/crypto/MasterSecretUtil.java
@@ -35,6 +35,7 @@ import org.whispersystems.libsignal.ecc.ECPublicKey;
 
 import java.io.IOException;
 import java.security.GeneralSecurityException;
+import java.security.MessageDigest;
 import java.security.NoSuchAlgorithmException;
 import java.security.SecureRandom;
 import java.security.spec.InvalidKeySpecException;
@@ -46,7 +47,6 @@ import javax.crypto.Mac;
 import javax.crypto.SecretKey;
 import javax.crypto.SecretKeyFactory;
 import javax.crypto.spec.PBEKeySpec;
-import javax.crypto.spec.PBEParameterSpec;
 import javax.crypto.spec.SecretKeySpec;
 
 /**
@@ -61,6 +61,14 @@ public class MasterSecretUtil {
   private static final String TAG = ApplicationContext.class.getSimpleName();
   private static final String ASYMMETRIC_LOCAL_PUBLIC_DJB = "asymmetric_master_secret_curve25519_public";
   private static final String ASYMMETRIC_LOCAL_PRIVATE_DJB = "asymmetric_master_secret_curve25519_private";
+  private static final String MASTER_SECRET_FORMAT = "master_secret_format";
+  private static final String PASSPHRASE_KDF_ALGORITHM = "passphrase_kdf_algorithm";
+  private static final String PASSPHRASE_KDF_KEY_LENGTH = "passphrase_kdf_key_length";
+  private static final String ENCRYPTION_IV = "encryption_iv";
+  private static final int CURRENT_MASTER_SECRET_FORMAT = 1;
+  private static final String CURRENT_KDF_ALGORITHM = "PBKDF2WithHmacSHA256";
+  private static final int DERIVED_KEY_LENGTH_BITS = 128;
+  private static final int MINIMUM_ITERATION_COUNT = 10000;
 
   public static MasterSecret changeMasterSecretPassphrase(Context context,
                                                           MasterSecret masterSecret,
@@ -69,17 +77,7 @@ public class MasterSecretUtil {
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
+      persistCurrentMasterSecret(context, combinedSecrets, newPassphrase);
 
       return masterSecret;
     } catch (GeneralSecurityException gse) {
@@ -100,29 +98,7 @@ public class MasterSecretUtil {
   public static MasterSecret getMasterSecret(Context context, String passphrase)
           throws InvalidPassphraseException {
     try {
-      byte[] encryptedAndMacdMasterSecret = retrieve(context, "master_secret");
-      if (encryptedAndMacdMasterSecret == null) {
-        throw new InvalidPassphraseException("Missing master_secret");
-      }
-
-      byte[] macSalt = retrieve(context, "mac_salt");
-      if (macSalt == null) {
-        throw new InvalidPassphraseException("Missing mac_salt");
-      }
-
-      int iterations = retrieve(context, "passphrase_iterations", 100);
-
-      byte[] encryptedMasterSecret =
-              verifyMac(macSalt, iterations, encryptedAndMacdMasterSecret, passphrase);
-
-      byte[] encryptionSalt = retrieve(context, "encryption_salt");
-      if (encryptionSalt == null) {
-        throw new InvalidPassphraseException("Missing encryption_salt");
-      }
-
-      byte[] combinedSecrets =
-              decryptWithPassphrase(encryptionSalt, iterations, encryptedMasterSecret, passphrase);
-
+      byte[] combinedSecrets = recoverMasterSecret(context, passphrase);
       byte[] encryptionSecret = Util.split(combinedSecrets, 16, 20)[0];
       byte[] macSecret = Util.split(combinedSecrets, 16, 20)[1];
 
@@ -193,17 +169,7 @@ public class MasterSecretUtil {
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
+      persistCurrentMasterSecret(context, masterSecret, passphrase);
 
       return new MasterSecret(new SecretKeySpec(encryptionSecret, "AES"),
               new SecretKeySpec(macSecret, "HmacSHA1"));
@@ -295,18 +261,20 @@ public class MasterSecretUtil {
 
   private static int generateIterationCount(String passphrase, byte[] salt) {
     int TARGET_ITERATION_TIME = 1000;   //ms
-    int MINIMUM_ITERATION_COUNT = 10000;  //default for low-end devices
     int BENCHMARK_ITERATION_COUNT = 100000; //baseline starting iteration count
 
     try {
-      PBEKeySpec keyspec = new PBEKeySpec(passphrase.toCharArray(), salt, BENCHMARK_ITERATION_COUNT);
-      SecretKeyFactory skf = SecretKeyFactory.getInstance("PBEWITHSHA1AND128BITAES-CBC-BC");
+      PBEKeySpec keyspec = new PBEKeySpec(passphrase.toCharArray(), salt, BENCHMARK_ITERATION_COUNT,
+              DERIVED_KEY_LENGTH_BITS);
+      SecretKeyFactory skf = SecretKeyFactory.getInstance(CURRENT_KDF_ALGORITHM);
 
       long startTime = System.currentTimeMillis();
       skf.generateSecret(keyspec);
       long finishTime = System.currentTimeMillis();
+      long elapsedTime = Math.max(1, finishTime - startTime);
 
-      int scaledIterationTarget = (int) (((double) BENCHMARK_ITERATION_COUNT / (double) (finishTime - startTime)) * TARGET_ITERATION_TIME);
+      int scaledIterationTarget = (int) (((double) BENCHMARK_ITERATION_COUNT / (double) elapsedTime)
+              * TARGET_ITERATION_TIME);
 
       if (scaledIterationTarget < MINIMUM_ITERATION_COUNT) return MINIMUM_ITERATION_COUNT;
       else return Math.min(scaledIterationTarget, BENCHMARK_ITERATION_COUNT);
@@ -316,62 +284,160 @@ public class MasterSecretUtil {
     }
   }
 
-  private static SecretKey getKeyFromPassphrase(String passphrase, byte[] salt, int iterations)
+  private static byte[] recoverMasterSecret(Context context, String passphrase)
+          throws GeneralSecurityException, IOException, InvalidPassphraseException {
+    SharedPreferences preferences = context.getSharedPreferences(PREFERENCES_NAME, 0);
+    byte[] encryptedAndMacdMasterSecret = retrieve(context, "master_secret");
+    byte[] macSalt = retrieve(context, "mac_salt");
+    byte[] encryptionSalt = retrieve(context, "encryption_salt");
+
+    if (encryptedAndMacdMasterSecret == null) {
+      throw new InvalidPassphraseException("Missing master_secret");
+    }
+    if (macSalt == null) {
+      throw new InvalidPassphraseException("Missing mac_salt");
+    }
+    if (encryptionSalt == null) {
+      throw new InvalidPassphraseException("Missing encryption_salt");
+    }
+
+    int iterations = retrieve(context, "passphrase_iterations", 100);
+    boolean isCurrentFormat = preferences.getInt(MASTER_SECRET_FORMAT, 0) == CURRENT_MASTER_SECRET_FORMAT;
+    byte[] encryptedMasterSecret;
+    byte[] combinedSecrets;
+
+    if (isCurrentFormat) {
+      byte[] encryptionIv = retrieve(context, ENCRYPTION_IV);
+      if (encryptionIv == null) {
+        throw new InvalidPassphraseException("Missing encryption_iv");
+      }
+      if (iterations < MINIMUM_ITERATION_COUNT) {
+        throw new InvalidPassphraseException("Invalid current passphrase_iterations");
+      }
+
+      encryptedMasterSecret = verifyCurrentMac(macSalt, iterations, encryptedAndMacdMasterSecret, passphrase);
+      combinedSecrets = decryptCurrent(encryptionSalt, encryptionIv, iterations, encryptedMasterSecret, passphrase);
+    } else {
+      encryptedMasterSecret = verifyLegacyMac(macSalt, iterations, encryptedAndMacdMasterSecret, passphrase);
+      combinedSecrets = decryptLegacy(encryptionSalt, iterations, encryptedMasterSecret, passphrase);
+
+      // Rewrite only after both legacy authentication and decryption have succeeded.
+      persistCurrentMasterSecret(context, combinedSecrets, passphrase);
+    }
+
+    return combinedSecrets;
+  }
+
+  private static void persistCurrentMasterSecret(Context context, byte[] masterSecret, String passphrase)
           throws GeneralSecurityException {
-    PBEKeySpec keyspec = new PBEKeySpec(passphrase.toCharArray(), salt, iterations);
-    SecretKeyFactory skf = SecretKeyFactory.getInstance("PBEWITHSHA1AND128BITAES-CBC-BC");
-    return skf.generateSecret(keyspec);
+    byte[] encryptionSalt = generateSalt();
+    byte[] macSalt = generateSalt();
+    byte[] encryptionIv = generateSalt();
+    int iterations = generateIterationCount(passphrase, encryptionSalt);
+    byte[] encryptedMasterSecret = encryptCurrent(encryptionSalt, encryptionIv, iterations, masterSecret, passphrase);
+    byte[] encryptedAndMacdMasterSecret = macCurrent(macSalt, iterations, encryptedMasterSecret, passphrase);
+
+    SharedPreferences.Editor editor = context.getSharedPreferences(PREFERENCES_NAME, 0)
+            .edit()
+            .putInt(MASTER_SECRET_FORMAT, CURRENT_MASTER_SECRET_FORMAT)
+            .putString(PASSPHRASE_KDF_ALGORITHM, CURRENT_KDF_ALGORITHM)
+            .putInt(PASSPHRASE_KDF_KEY_LENGTH, DERIVED_KEY_LENGTH_BITS)
+            .putString("encryption_salt", Base64.encodeBytes(encryptionSalt))
+            .putString("mac_salt", Base64.encodeBytes(macSalt))
+            .putString(ENCRYPTION_IV, Base64.encodeBytes(encryptionIv))
+            .putInt("passphrase_iterations", iterations)
+            .putString("master_secret", Base64.encodeBytes(encryptedAndMacdMasterSecret))
+            .putBoolean("passphrase_initialized", true);
+
+    if (!editor.commit()) {
+      throw new AssertionError("failed to save a shared pref in MasterSecretUtil");
+    }
   }
 
-  private static Cipher getCipherFromPassphrase(String passphrase, byte[] salt, int iterations, int opMode)
+  private static SecretKey deriveCurrentKey(String passphrase, byte[] salt, int iterations)
           throws GeneralSecurityException {
-    SecretKey key = getKeyFromPassphrase(passphrase, salt, iterations);
-    Cipher cipher = Cipher.getInstance(key.getAlgorithm());
-    cipher.init(opMode, key, new PBEParameterSpec(salt, iterations));
+    PBEKeySpec keyspec = new PBEKeySpec(passphrase.toCharArray(), salt, iterations, DERIVED_KEY_LENGTH_BITS);
+    SecretKeyFactory skf = SecretKeyFactory.getInstance(CURRENT_KDF_ALGORITHM);
+    return new SecretKeySpec(skf.generateSecret(keyspec).getEncoded(), "AES");
+  }
 
-    return cipher;
+  private static byte[] encryptCurrent(byte[] encryptionSalt, byte[] encryptionIv, int iterations,
+                                       byte[] data, String passphrase) throws GeneralSecurityException {
+    Cipher cipher = Cipher.getInstance("AES/CBC/PKCS5Padding");
+    cipher.init(Cipher.ENCRYPT_MODE, deriveCurrentKey(passphrase, encryptionSalt, iterations),
+            new javax.crypto.spec.IvParameterSpec(encryptionIv));
+    return cipher.doFinal(data);
   }
 
-  private static byte[] encryptWithPassphrase(byte[] encryptionSalt, int iterations, byte[] data, String passphrase)
-          throws GeneralSecurityException {
-    Cipher cipher = getCipherFromPassphrase(passphrase, encryptionSalt, iterations, Cipher.ENCRYPT_MODE);
+  private static byte[] decryptCurrent(byte[] encryptionSalt, byte[] encryptionIv, int iterations,
+                                       byte[] data, String passphrase) throws GeneralSecurityException {
+    Cipher cipher = Cipher.getInstance("AES/CBC/PKCS5Padding");
+    cipher.init(Cipher.DECRYPT_MODE, deriveCurrentKey(passphrase, encryptionSalt, iterations),
+            new javax.crypto.spec.IvParameterSpec(encryptionIv));
     return cipher.doFinal(data);
   }
 
-  private static byte[] decryptWithPassphrase(byte[] encryptionSalt, int iterations, byte[] data, String passphrase)
-          throws GeneralSecurityException, IOException {
-    Cipher cipher = getCipherFromPassphrase(passphrase, encryptionSalt, iterations, Cipher.DECRYPT_MODE);
+  private static Mac getCurrentMacForPassphrase(String passphrase, byte[] salt, int iterations)
+          throws GeneralSecurityException {
+    SecretKey key = deriveCurrentKey(passphrase, salt, iterations);
+    Mac hmac = Mac.getInstance("HmacSHA256");
+    hmac.init(new SecretKeySpec(key.getEncoded(), "HmacSHA256"));
+    return hmac;
+  }
+
+  private static byte[] verifyCurrentMac(byte[] macSalt, int iterations, byte[] encryptedAndMacdData,
+                                         String passphrase)
+          throws InvalidPassphraseException, GeneralSecurityException {
+    return verifyMac(getCurrentMacForPassphrase(passphrase, macSalt, iterations), encryptedAndMacdData);
+  }
+
+  private static byte[] macCurrent(byte[] macSalt, int iterations, byte[] data, String passphrase)
+          throws GeneralSecurityException {
+    return appendMac(getCurrentMacForPassphrase(passphrase, macSalt, iterations), data);
+  }
+
+  private static byte[] decryptLegacy(byte[] encryptionSalt, int iterations, byte[] data, String passphrase)
+          throws GeneralSecurityException {
+    byte[] keyBytes = deriveLegacyMaterial(passphrase, encryptionSalt, iterations, 1, 16);
+    byte[] ivBytes = deriveLegacyMaterial(passphrase, encryptionSalt, iterations, 2, 16);
+    Cipher cipher = Cipher.getInstance("AES/CBC/PKCS5Padding");
+    cipher.init(Cipher.DECRYPT_MODE, new SecretKeySpec(keyBytes, "AES"),
+            new javax.crypto.spec.IvParameterSpec(ivBytes));
     return cipher.doFinal(data);
   }
 
-  private static Mac getMacForPassphrase(String passphrase, byte[] salt, int iterations)
+  private static Mac getLegacyMacForPassphrase(String passphrase, byte[] salt, int iterations)
           throws GeneralSecurityException {
-    SecretKey key = getKeyFromPassphrase(passphrase, salt, iterations);
-    byte[] pbkdf2 = key.getEncoded();
-    SecretKeySpec hmacKey = new SecretKeySpec(pbkdf2, "HmacSHA1");
+    byte[] keyBytes = deriveLegacyMaterial(passphrase, salt, iterations, 1, 16);
     Mac hmac = Mac.getInstance("HmacSHA1");
-    hmac.init(hmacKey);
-
+    hmac.init(new SecretKeySpec(keyBytes, "HmacSHA1"));
     return hmac;
   }
 
-  private static byte[] verifyMac(byte[] macSalt, int iterations, byte[] encryptedAndMacdData, String passphrase) throws InvalidPassphraseException, GeneralSecurityException, IOException {
-    Mac hmac = getMacForPassphrase(passphrase, macSalt, iterations);
+  private static byte[] verifyLegacyMac(byte[] macSalt, int iterations, byte[] encryptedAndMacdData,
+                                        String passphrase)
+          throws InvalidPassphraseException, GeneralSecurityException {
+    return verifyMac(getLegacyMacForPassphrase(passphrase, macSalt, iterations), encryptedAndMacdData);
+  }
+
+  private static byte[] verifyMac(Mac hmac, byte[] encryptedAndMacdData)
+          throws InvalidPassphraseException {
+    if (encryptedAndMacdData.length < hmac.getMacLength()) {
+      throw new InvalidPassphraseException("MAC Error");
+    }
 
     byte[] encryptedData = new byte[encryptedAndMacdData.length - hmac.getMacLength()];
     System.arraycopy(encryptedAndMacdData, 0, encryptedData, 0, encryptedData.length);
 
     byte[] givenMac = new byte[hmac.getMacLength()];
-    System.arraycopy(encryptedAndMacdData, encryptedAndMacdData.length - hmac.getMacLength(), givenMac, 0, givenMac.length);
+    System.arraycopy(encryptedAndMacdData, encryptedAndMacdData.length - hmac.getMacLength(), givenMac, 0,
+            givenMac.length);
 
-    byte[] localMac = hmac.doFinal(encryptedData);
-
-    if (Arrays.equals(givenMac, localMac)) return encryptedData;
+    if (Arrays.equals(givenMac, hmac.doFinal(encryptedData))) return encryptedData;
     else throw new InvalidPassphraseException("MAC Error");
   }
 
-  private static byte[] macWithPassphrase(byte[] macSalt, int iterations, byte[] data, String passphrase) throws GeneralSecurityException {
-    Mac hmac = getMacForPassphrase(passphrase, macSalt, iterations);
+  private static byte[] appendMac(Mac hmac, byte[] data) {
     byte[] mac = hmac.doFinal(data);
     byte[] result = new byte[data.length + mac.length];
 
@@ -380,4 +446,79 @@ public class MasterSecretUtil {
 
     return result;
   }
+
+  private static byte[] deriveLegacyMaterial(String passphrase, byte[] salt, int iterations, int purpose,
+                                             int length) throws GeneralSecurityException {
+    if (iterations <= 0) {
+      throw new GeneralSecurityException("Invalid legacy passphrase_iterations");
+    }
+
+    final int digestLength = 20;
+    final int blockLength = 64;
+    byte[] password = getPkcs12PasswordBytes(passphrase.toCharArray());
+    byte[] diversifier = new byte[blockLength];
+    Arrays.fill(diversifier, (byte) purpose);
+    byte[] expandedSalt = expandToBlocks(salt, blockLength);
+    byte[] expandedPassword = expandToBlocks(password, blockLength);
+    byte[] input = new byte[expandedSalt.length + expandedPassword.length];
+    System.arraycopy(expandedSalt, 0, input, 0, expandedSalt.length);
+    System.arraycopy(expandedPassword, 0, input, expandedSalt.length, expandedPassword.length);
+
+    byte[] material = new byte[length];
+    MessageDigest digest = MessageDigest.getInstance("SHA-1");
+    int offset = 0;
+    while (offset < length) {
+      digest.update(diversifier);
+      digest.update(input);
+      byte[] a = digest.digest();
+      for (int i = 1; i < iterations; i++) {
+        a = digest.digest(a);
+      }
+
+      byte[] b = new byte[blockLength];
+      for (int i = 0; i < b.length; i++) {
+        b[i] = a[i % digestLength];
+      }
+      for (int i = 0; i < input.length; i += blockLength) {
+        addOne(input, i, b);
+      }
+
+      int copyLength = Math.min(a.length, length - offset);
+      System.arraycopy(a, 0, material, offset, copyLength);
+      offset += copyLength;
+    }
+
+    return material;
+  }
+
+  private static byte[] getPkcs12PasswordBytes(char[] password) {
+    if (password.length == 0) return new byte[0];
+
+    byte[] bytes = new byte[(password.length + 1) * 2];
+    for (int i = 0; i < password.length; i++) {
+      bytes[i * 2] = (byte) (password[i] >>> 8);
+      bytes[(i * 2) + 1] = (byte) password[i];
+    }
+    return bytes;
+  }
+
+  private static byte[] expandToBlocks(byte[] source, int blockLength) {
+    if (source.length == 0) return new byte[0];
+
+    int length = blockLength * ((source.length + blockLength - 1) / blockLength);
+    byte[] expanded = new byte[length];
+    for (int i = 0; i < expanded.length; i++) {
+      expanded[i] = source[i % source.length];
+    }
+    return expanded;
+  }
+
+  private static void addOne(byte[] target, int offset, byte[] addend) {
+    int carry = 1;
+    for (int i = addend.length - 1; i >= 0; i--) {
+      int sum = (target[offset + i] & 0xff) + (addend[i] & 0xff) + carry;
+      target[offset + i] = (byte) sum;
+      carry = sum >>> 8;
+    }
+  }
 }
````
