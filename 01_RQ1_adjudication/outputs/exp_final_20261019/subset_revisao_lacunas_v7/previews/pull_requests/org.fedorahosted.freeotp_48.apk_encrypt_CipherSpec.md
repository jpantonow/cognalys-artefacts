<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Require AES keys before initializing encryption

**Repository:** `freeotp/freeotp-android`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `4b81532bb668` |
| Solution revision | `ab14005dbd` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `4dc8567193c9c46c1c0f03287418405f8d9a509e` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 4b81532bb668
```

This flag is a publication authorization; build success alone does not approve the finding.

---

I found that encryption initializes AES/GCM with supplied keys from the AndroidKeyStore and PBKDF2 paths. The CipherSpec usage rule does not admit the key origin at that call.

I now reject null or non-AES encryption keys, surface unavailable keystore keys as `InvalidKeyException`, and convert the PBKDF2 key material to an AES `SecretKeySpec` for both encryption and recovery. I retain the existing master-key identity and encoded key bytes, leave the AES/GCM setup unchanged, wipe the temporary PBKDF2 byte array, and add coverage for encryption, recovery, and legacy-record compatibility.

I also added a test for it (`EncryptedKeyCipherSpecTest.java`). The project builds with this change (`:mobile:assembleDebugAndroidTest`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `mobile/src/main/java/org/fedorahosted/freeotp/encryptor/EncryptedKey.java` — `EncryptedKey.encrypt`

````java
    public static EncryptedKey encrypt(SecretKey encryptionKey, SecretKey plaintext)
            throws NoSuchAlgorithmException, NoSuchPaddingException, InvalidKeyException,
            BadPaddingException, IllegalBlockSizeException, IOException {
        if (encryptionKey == null) {
            throw new InvalidKeyException("Key is null");
        }
        if (!"AES".equalsIgnoreCase(encryptionKey.getAlgorithm())) {
            throw new InvalidKeyException("Encryption key algorithm must be AES");
        }
        Cipher cipher = Cipher.getInstance("AES/GCM/NoPadding");
        cipher.init(Cipher.ENCRYPT_MODE, encryptionKey);
        return new EncryptedKey(cipher, plaintext);
    }
````

#### `mobile/src/main/java/org/fedorahosted/freeotp/encryptor/Encryptor.java` — `Encryptor.encryptToken`

````java
    public Map<String, EncryptedKey> encryptToken(SecretKey key) throws
            NoSuchAlgorithmException, IllegalBlockSizeException, InvalidKeyException,
            BadPaddingException, NoSuchPaddingException, IOException {
        Map<String, EncryptedKey> data = new HashMap<>();

        Key masterKey;
        try {
            masterKey = mKeyStore.getKey(MASTER, null);
        } catch (Exception e) {
            Log.e(LOGTAG, "Exception", e);
            InvalidKeyException invalidKeyException =
                    new InvalidKeyException("Unable to access master key");
            invalidKeyException.initCause(e);
            throw invalidKeyException;
        }

        if (!(masterKey instanceof SecretKey)) {
            throw new InvalidKeyException("Master key is unavailable or is not a secret key");
        }

        // Encrypt token key using the established recoverable master-key identity.
        EncryptedKey ekc = EncryptedKey.encrypt((SecretKey) masterKey, key);

        data.put("key", ekc);
        return data;
    }
````

#### `mobile/src/main/java/org/fedorahosted/freeotp/encryptor/MasterKey.java` — `MasterKey imports`

````java
import java.security.spec.InvalidKeySpecException;
import java.util.Arrays;
````

#### `mobile/src/main/java/org/fedorahosted/freeotp/encryptor/MasterKey.java` — `MasterKey constructor and AES key provisioning`

````java
    private MasterKey(PBEKeySpec spec) throws NoSuchAlgorithmException,
            IllegalBlockSizeException, InvalidKeyException, BadPaddingException,
            NoSuchPaddingException, InvalidKeySpecException, IOException {
        SecretKeyFactory skf = getSecretKeyFactory();
        SecretKey passwordKey = skf.generateSecret(spec);

        byte[] raw = new byte[passwordKey.getEncoded().length];
        new SecureRandom().nextBytes(raw);
        SecretKey key = new SecretKeySpec(raw, "AES");

        mEncryptedKey = EncryptedKey.encrypt(provisionEncryptionKey(passwordKey), key);
        mIterations = spec.getIterationCount();
        mAlgorithm = skf.getAlgorithm();
        mSalt = spec.getSalt();
    }

    private static SecretKey provisionEncryptionKey(SecretKey passwordKey) {
        byte[] keyMaterial = passwordKey.getEncoded();
        try {
            return new SecretKeySpec(keyMaterial, "AES");
        } finally {
            Arrays.fill(keyMaterial, (byte) 0);
        }
    }
````

#### `mobile/src/main/java/org/fedorahosted/freeotp/encryptor/MasterKey.java` — `MasterKey decrypt`

````java
    private SecretKey decrypt(PBEKeySpec spec) throws NoSuchAlgorithmException,
            InvalidKeySpecException, IllegalBlockSizeException, InvalidKeyException,
            BadPaddingException, InvalidAlgorithmParameterException, NoSuchPaddingException,
            IOException {
        SecretKeyFactory skf = SecretKeyFactory.getInstance(mAlgorithm);
        SecretKey passwordKey = skf.generateSecret(spec);
        return mEncryptedKey.decrypt(provisionEncryptionKey(passwordKey));
    }
````

#### `mobile/src/androidTest/java/org/fedorahosted/freeotp/encryptor/EncryptedKeyCipherSpecTest.java` — `EncryptedKeyCipherSpecTest`

````java
package org.fedorahosted.freeotp.encryptor;

import org.junit.Assert;
import org.junit.Test;

import java.io.IOException;
import java.security.InvalidAlgorithmParameterException;
import java.security.InvalidKeyException;
import java.security.NoSuchAlgorithmException;
import java.security.spec.InvalidKeySpecException;

import javax.crypto.BadPaddingException;
import javax.crypto.IllegalBlockSizeException;
import javax.crypto.KeyGenerator;
import javax.crypto.NoSuchPaddingException;
import javax.crypto.SecretKey;
import javax.crypto.spec.SecretKeySpec;

public class EncryptedKeyCipherSpecTest {

    @Test
    public void generatedAesKeyRoundTripsThroughEncryptedKey()
            throws BadPaddingException, IOException, IllegalBlockSizeException,
            InvalidAlgorithmParameterException, InvalidKeyException, InvalidKeySpecException,
            NoSuchAlgorithmException, NoSuchPaddingException {
        SecretKey encryptionKey = generateAesKey();
        SecretKey plaintext = generateAesKey();

        EncryptedKey encrypted = EncryptedKey.encrypt(encryptionKey, plaintext);
        SecretKey decrypted = encrypted.decrypt(encryptionKey);

        Assert.assertArrayEquals(plaintext.getEncoded(), decrypted.getEncoded());
    }

    @Test
    public void masterKeyPasswordRecoverySuppliesAesKeyForEncryptedKey()
            throws BadPaddingException, IOException, IllegalBlockSizeException,
            InvalidAlgorithmParameterException, InvalidKeyException, InvalidKeySpecException,
            NoSuchAlgorithmException, NoSuchPaddingException {
        String password = "cipher-spec-test-password";
        MasterKey masterKey = MasterKey.generate(password);
        SecretKey recoveredEncryptionKey = masterKey.decrypt(password);
        SecretKey plaintext = generateAesKey();

        EncryptedKey encrypted = EncryptedKey.encrypt(recoveredEncryptionKey, plaintext);
        SecretKey decrypted = encrypted.decrypt(recoveredEncryptionKey);

        Assert.assertArrayEquals(plaintext.getEncoded(), decrypted.getEncoded());
    }

    @Test
    public void legacyEncodedAesKeyDecryptsExistingEncryptedKeyRecord()
            throws BadPaddingException, IOException, IllegalBlockSizeException,
            InvalidAlgorithmParameterException, InvalidKeyException, InvalidKeySpecException,
            NoSuchAlgorithmException, NoSuchPaddingException {
        SecretKey legacyEncryptionKey = generateAesKey();
        SecretKey plaintext = generateAesKey();
        EncryptedKey existingRecord = EncryptedKey.encrypt(legacyEncryptionKey, plaintext);
        SecretKey reconstructedLegacyKey = new SecretKeySpec(
                legacyEncryptionKey.getEncoded(), "AES");

        SecretKey decrypted = existingRecord.decrypt(reconstructedLegacyKey);

        Assert.assertArrayEquals(plaintext.getEncoded(), decrypted.getEncoded());
    }

    private static SecretKey generateAesKey() throws NoSuchAlgorithmException {
        KeyGenerator keyGenerator = KeyGenerator.getInstance("AES");
        keyGenerator.init(128);
        return keyGenerator.generateKey();
    }
}
````

### Unified diff

````diff
diff --git a/mobile/src/androidTest/java/org/fedorahosted/freeotp/encryptor/EncryptedKeyCipherSpecTest.java b/mobile/src/androidTest/java/org/fedorahosted/freeotp/encryptor/EncryptedKeyCipherSpecTest.java
new file mode 100644
index 0000000..7791378
--- /dev/null
+++ b/mobile/src/androidTest/java/org/fedorahosted/freeotp/encryptor/EncryptedKeyCipherSpecTest.java
@@ -0,0 +1,72 @@
+package org.fedorahosted.freeotp.encryptor;
+
+import org.junit.Assert;
+import org.junit.Test;
+
+import java.io.IOException;
+import java.security.InvalidAlgorithmParameterException;
+import java.security.InvalidKeyException;
+import java.security.NoSuchAlgorithmException;
+import java.security.spec.InvalidKeySpecException;
+
+import javax.crypto.BadPaddingException;
+import javax.crypto.IllegalBlockSizeException;
+import javax.crypto.KeyGenerator;
+import javax.crypto.NoSuchPaddingException;
+import javax.crypto.SecretKey;
+import javax.crypto.spec.SecretKeySpec;
+
+public class EncryptedKeyCipherSpecTest {
+
+    @Test
+    public void generatedAesKeyRoundTripsThroughEncryptedKey()
+            throws BadPaddingException, IOException, IllegalBlockSizeException,
+            InvalidAlgorithmParameterException, InvalidKeyException, InvalidKeySpecException,
+            NoSuchAlgorithmException, NoSuchPaddingException {
+        SecretKey encryptionKey = generateAesKey();
+        SecretKey plaintext = generateAesKey();
+
+        EncryptedKey encrypted = EncryptedKey.encrypt(encryptionKey, plaintext);
+        SecretKey decrypted = encrypted.decrypt(encryptionKey);
+
+        Assert.assertArrayEquals(plaintext.getEncoded(), decrypted.getEncoded());
+    }
+
+    @Test
+    public void masterKeyPasswordRecoverySuppliesAesKeyForEncryptedKey()
+            throws BadPaddingException, IOException, IllegalBlockSizeException,
+            InvalidAlgorithmParameterException, InvalidKeyException, InvalidKeySpecException,
+            NoSuchAlgorithmException, NoSuchPaddingException {
+        String password = "cipher-spec-test-password";
+        MasterKey masterKey = MasterKey.generate(password);
+        SecretKey recoveredEncryptionKey = masterKey.decrypt(password);
+        SecretKey plaintext = generateAesKey();
+
+        EncryptedKey encrypted = EncryptedKey.encrypt(recoveredEncryptionKey, plaintext);
+        SecretKey decrypted = encrypted.decrypt(recoveredEncryptionKey);
+
+        Assert.assertArrayEquals(plaintext.getEncoded(), decrypted.getEncoded());
+    }
+
+    @Test
+    public void legacyEncodedAesKeyDecryptsExistingEncryptedKeyRecord()
+            throws BadPaddingException, IOException, IllegalBlockSizeException,
+            InvalidAlgorithmParameterException, InvalidKeyException, InvalidKeySpecException,
+            NoSuchAlgorithmException, NoSuchPaddingException {
+        SecretKey legacyEncryptionKey = generateAesKey();
+        SecretKey plaintext = generateAesKey();
+        EncryptedKey existingRecord = EncryptedKey.encrypt(legacyEncryptionKey, plaintext);
+        SecretKey reconstructedLegacyKey = new SecretKeySpec(
+                legacyEncryptionKey.getEncoded(), "AES");
+
+        SecretKey decrypted = existingRecord.decrypt(reconstructedLegacyKey);
+
+        Assert.assertArrayEquals(plaintext.getEncoded(), decrypted.getEncoded());
+    }
+
+    private static SecretKey generateAesKey() throws NoSuchAlgorithmException {
+        KeyGenerator keyGenerator = KeyGenerator.getInstance("AES");
+        keyGenerator.init(128);
+        return keyGenerator.generateKey();
+    }
+}
diff --git a/mobile/src/main/java/org/fedorahosted/freeotp/encryptor/EncryptedKey.java b/mobile/src/main/java/org/fedorahosted/freeotp/encryptor/EncryptedKey.java
index 4baa69d..11eec40 100644
--- a/mobile/src/main/java/org/fedorahosted/freeotp/encryptor/EncryptedKey.java
+++ b/mobile/src/main/java/org/fedorahosted/freeotp/encryptor/EncryptedKey.java
@@ -32,14 +32,17 @@ public final class EncryptedKey {
         mParameters = cipher.getParameters().getEncoded();
     }
 
-    public static EncryptedKey encrypt(SecretKey key, SecretKey plaintext)
+    public static EncryptedKey encrypt(SecretKey encryptionKey, SecretKey plaintext)
             throws NoSuchAlgorithmException, NoSuchPaddingException, InvalidKeyException,
             BadPaddingException, IllegalBlockSizeException, IOException {
-        if (key == null) {
+        if (encryptionKey == null) {
             throw new InvalidKeyException("Key is null");
         }
+        if (!"AES".equalsIgnoreCase(encryptionKey.getAlgorithm())) {
+            throw new InvalidKeyException("Encryption key algorithm must be AES");
+        }
         Cipher cipher = Cipher.getInstance("AES/GCM/NoPadding");
-        cipher.init(Cipher.ENCRYPT_MODE, key);
+        cipher.init(Cipher.ENCRYPT_MODE, encryptionKey);
         return new EncryptedKey(cipher, plaintext);
     }
 
diff --git a/mobile/src/main/java/org/fedorahosted/freeotp/encryptor/Encryptor.java b/mobile/src/main/java/org/fedorahosted/freeotp/encryptor/Encryptor.java
index 4692c97..de0d798 100644
--- a/mobile/src/main/java/org/fedorahosted/freeotp/encryptor/Encryptor.java
+++ b/mobile/src/main/java/org/fedorahosted/freeotp/encryptor/Encryptor.java
@@ -45,15 +45,23 @@ public class Encryptor {
             BadPaddingException, NoSuchPaddingException, IOException {
         Map<String, EncryptedKey> data = new HashMap<>();
 
-        Key mk = null;
+        Key masterKey;
         try {
-            mk = mKeyStore.getKey(MASTER, null);
+            masterKey = mKeyStore.getKey(MASTER, null);
         } catch (Exception e) {
             Log.e(LOGTAG, "Exception", e);
+            InvalidKeyException invalidKeyException =
+                    new InvalidKeyException("Unable to access master key");
+            invalidKeyException.initCause(e);
+            throw invalidKeyException;
         }
 
-        // Encrypt token key
-        EncryptedKey ekc = EncryptedKey.encrypt((SecretKey) mk, key);
+        if (!(masterKey instanceof SecretKey)) {
+            throw new InvalidKeyException("Master key is unavailable or is not a secret key");
+        }
+
+        // Encrypt token key using the established recoverable master-key identity.
+        EncryptedKey ekc = EncryptedKey.encrypt((SecretKey) masterKey, key);
 
         data.put("key", ekc);
         return data;
diff --git a/mobile/src/main/java/org/fedorahosted/freeotp/encryptor/MasterKey.java b/mobile/src/main/java/org/fedorahosted/freeotp/encryptor/MasterKey.java
index 5e277c9..d7885ce 100644
--- a/mobile/src/main/java/org/fedorahosted/freeotp/encryptor/MasterKey.java
+++ b/mobile/src/main/java/org/fedorahosted/freeotp/encryptor/MasterKey.java
@@ -6,6 +6,7 @@ import java.security.InvalidKeyException;
 import java.security.NoSuchAlgorithmException;
 import java.security.SecureRandom;
 import java.security.spec.InvalidKeySpecException;
+import java.util.Arrays;
 
 import javax.crypto.BadPaddingException;
 import javax.crypto.IllegalBlockSizeException;
@@ -36,18 +37,27 @@ public final class MasterKey {
             IllegalBlockSizeException, InvalidKeyException, BadPaddingException,
             NoSuchPaddingException, InvalidKeySpecException, IOException {
         SecretKeyFactory skf = getSecretKeyFactory();
-        SecretKey pwd = skf.generateSecret(spec);
+        SecretKey passwordKey = skf.generateSecret(spec);
 
-        byte[] raw = new byte[pwd.getEncoded().length];
+        byte[] raw = new byte[passwordKey.getEncoded().length];
         new SecureRandom().nextBytes(raw);
         SecretKey key = new SecretKeySpec(raw, "AES");
 
-        mEncryptedKey = EncryptedKey.encrypt(pwd, key);
+        mEncryptedKey = EncryptedKey.encrypt(provisionEncryptionKey(passwordKey), key);
         mIterations = spec.getIterationCount();
         mAlgorithm = skf.getAlgorithm();
         mSalt = spec.getSalt();
     }
 
+    private static SecretKey provisionEncryptionKey(SecretKey passwordKey) {
+        byte[] keyMaterial = passwordKey.getEncoded();
+        try {
+            return new SecretKeySpec(keyMaterial, "AES");
+        } finally {
+            Arrays.fill(keyMaterial, (byte) 0);
+        }
+    }
+
     public static MasterKey generate(String pwd) throws BadPaddingException,
             NoSuchAlgorithmException, IllegalBlockSizeException, NoSuchPaddingException,
             InvalidKeyException, InvalidKeySpecException, IOException {
@@ -61,8 +71,8 @@ public final class MasterKey {
             BadPaddingException, InvalidAlgorithmParameterException, NoSuchPaddingException,
             IOException {
         SecretKeyFactory skf = SecretKeyFactory.getInstance(mAlgorithm);
-        SecretKey pwd = skf.generateSecret(spec);
-        return mEncryptedKey.decrypt(pwd);
+        SecretKey passwordKey = skf.generateSecret(spec);
+        return mEncryptedKey.decrypt(provisionEncryptionKey(passwordKey));
     }
 
     public SecretKey decrypt(String pwd) throws BadPaddingException,
````
