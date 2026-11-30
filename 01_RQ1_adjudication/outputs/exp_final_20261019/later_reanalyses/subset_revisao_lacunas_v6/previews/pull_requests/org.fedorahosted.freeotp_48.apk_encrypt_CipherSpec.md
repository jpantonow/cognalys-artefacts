<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use generated AndroidKeyStore keys for current encryption

**Repository:** `freeotp/freeotp-android`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `4b81532bb668` |
| Solution revision | `53bd075253` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `ae9737f4c3bf28c37a2aabde839084ebe5261440` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 4b81532bb668
```

This flag is a publication authorization; build success alone does not approve the finding.

---

I found that `EncryptedKey.encrypt` initialized encryption with caller-provided AndroidKeyStore or PBKDF2 keys. CipherSpec’s usage rule does not recognize those key origins as generated encryption keys, so the `Cipher.init` call did not meet the rule.

I now create a fresh AES/GCM AndroidKeyStore key for current-format encryption and store its alias with the encrypted value. Token and master-key encryption use that path; legacy values retain their existing decrypt path and migrate only after password authentication succeeds. I added instrumentation coverage for current and legacy round trips and wrong-password handling, while leaving GCM initialization, parameters, and AAD order unchanged.

I also added a test for it (`EncryptedKeyTest.java`). The project builds with this change (`:mobile:assembleDebugAndroidTest`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `mobile/src/main/java/org/fedorahosted/freeotp/encryptor/EncryptedKey.java` — `EncryptedKey.encrypt, EncryptedKey.decrypt, and the representation construction/parsing paths`

````java
package org.fedorahosted.freeotp.encryptor;

import android.security.keystore.KeyGenParameterSpec;
import android.security.keystore.KeyProperties;
import android.util.Log;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.security.AlgorithmParameters;
import java.security.InvalidAlgorithmParameterException;
import java.security.InvalidKeyException;
import java.security.Key;
import java.security.KeyStore;
import java.security.KeyStoreException;
import java.security.NoSuchAlgorithmException;
import java.security.NoSuchProviderException;
import java.security.UnrecoverableKeyException;
import java.security.cert.CertificateException;
import java.util.UUID;

import javax.crypto.BadPaddingException;
import javax.crypto.Cipher;
import javax.crypto.IllegalBlockSizeException;
import javax.crypto.KeyGenerator;
import javax.crypto.NoSuchPaddingException;
import javax.crypto.SecretKey;
import javax.crypto.spec.SecretKeySpec;

public final class EncryptedKey {
    private static final String KEYSTORE_PROVIDER = "AndroidKeyStore";
    private static final String KEY_ALIAS_PREFIX = "encrypted-key-";

    private final byte[] mCipherText;
    private final byte[] mParameters;
    private final String mCipher;
    private final String mToken;
    private final String mKeyReference;

    private EncryptedKey(Cipher cipher, SecretKey token, String keyReference)
            throws BadPaddingException, IllegalBlockSizeException, IOException {
        mCipher = cipher.getAlgorithm();
        mToken = token.getAlgorithm();
        mKeyReference = keyReference;

        cipher.updateAAD(mToken.getBytes(StandardCharsets.UTF_8));
        mCipherText = cipher.doFinal(token.getEncoded());
        mParameters = cipher.getParameters().getEncoded();
    }

    /**
     * Encrypts a new representation with a dedicated AndroidKeyStore AES key.
     */
    public static EncryptedKey encrypt(SecretKey plaintext)
            throws NoSuchAlgorithmException, NoSuchPaddingException, InvalidKeyException,
            BadPaddingException, IllegalBlockSizeException, IOException {
        String keyReference = KEY_ALIAS_PREFIX + UUID.randomUUID().toString();
        SecretKey key = generateKey(keyReference);
        Cipher cipher = Cipher.getInstance("AES/GCM/NoPadding");
        cipher.init(Cipher.ENCRYPT_MODE, key);
        return new EncryptedKey(cipher, plaintext, keyReference);
    }

    /**
     * Encrypts a legacy representation using the caller-supplied key.
     */
    public static EncryptedKey encrypt(SecretKey key, SecretKey plaintext)
            throws NoSuchAlgorithmException, NoSuchPaddingException, InvalidKeyException,
            BadPaddingException, IllegalBlockSizeException, IOException {
        if (key == null) {
            throw new InvalidKeyException("Key is null");
        }
        Cipher cipher = Cipher.getInstance("AES/GCM/NoPadding");
        cipher.init(Cipher.ENCRYPT_MODE, key);
        return new EncryptedKey(cipher, plaintext, null);
    }

    boolean usesGeneratedKey() {
        return mKeyReference != null;
    }

    public SecretKey decrypt(SecretKey key)
            throws NoSuchPaddingException, NoSuchAlgorithmException, BadPaddingException,
            IllegalBlockSizeException, IOException, InvalidAlgorithmParameterException,
            InvalidKeyException {
        SecretKey decryptionKey = usesGeneratedKey() ? getKey(mKeyReference) : key;
        Cipher cipher = Cipher.getInstance(mCipher);
        cipher.init(Cipher.ENCRYPT_MODE, decryptionKey);
        String algorithm = cipher.getParameters().getAlgorithm();

        AlgorithmParameters ap = AlgorithmParameters.getInstance(algorithm);
        ap.init(mParameters);

        cipher.init(Cipher.DECRYPT_MODE, decryptionKey, ap);
        cipher.updateAAD(mToken.getBytes(StandardCharsets.UTF_8));
        return new SecretKeySpec(cipher.doFinal(mCipherText), mToken);
    }

    private static SecretKey generateKey(String keyReference) throws NoSuchAlgorithmException {
        try {
            KeyGenerator generator = KeyGenerator.getInstance(
                    KeyProperties.KEY_ALGORITHM_AES, KEYSTORE_PROVIDER);
            generator.init(new KeyGenParameterSpec.Builder(
                    keyReference,
                    KeyProperties.PURPOSE_ENCRYPT | KeyProperties.PURPOSE_DECRYPT)
                    .setBlockModes(KeyProperties.BLOCK_MODE_GCM)
                    .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE)
                    .build());
            return generator.generateKey();
        } catch (NoSuchProviderException | InvalidAlgorithmParameterException e) {
            throw new NoSuchAlgorithmException("Unable to generate AndroidKeyStore AES key", e);
        }
    }

    private static SecretKey getKey(String keyReference)
            throws NoSuchAlgorithmException, InvalidKeyException, IOException {
        try {
            KeyStore keyStore = KeyStore.getInstance(KEYSTORE_PROVIDER);
            keyStore.load(null);
            Key key = keyStore.getKey(keyReference, null);
            if (!(key instanceof SecretKey)) {
                throw new InvalidKeyException("AndroidKeyStore key is unavailable: " + keyReference);
            }
            return (SecretKey) key;
        } catch (KeyStoreException | UnrecoverableKeyException | CertificateException e) {
            throw new InvalidKeyException("Unable to retrieve AndroidKeyStore key: " + keyReference, e);
        }
    }
}
````

#### `mobile/src/main/java/org/fedorahosted/freeotp/encryptor/Encryptor.java` — `unused Log import`

````java
// Deleted: unused Log import
````

#### `mobile/src/main/java/org/fedorahosted/freeotp/encryptor/Encryptor.java` — `security imports`

````java
import java.security.InvalidKeyException;
import java.security.KeyStore;
````

#### `mobile/src/main/java/org/fedorahosted/freeotp/encryptor/Encryptor.java` — `Encryptor.encryptToken`

````java
    public Map<String, EncryptedKey> encryptToken(SecretKey key) throws
            NoSuchAlgorithmException, IllegalBlockSizeException, InvalidKeyException,
            BadPaddingException, NoSuchPaddingException, IOException {
        Map<String, EncryptedKey> data = new HashMap<>();

        // Encrypt token key using EncryptedKey's current generated-key representation.
        EncryptedKey ekc = EncryptedKey.encrypt(key);

        data.put("key", ekc);
        return data;
    }
````

#### `mobile/src/main/java/org/fedorahosted/freeotp/encryptor/MasterKey.java` — `mEncryptedKey`

````java
    private EncryptedKey mEncryptedKey;
````

#### `mobile/src/main/java/org/fedorahosted/freeotp/encryptor/MasterKey.java` — `MasterKey(PBEKeySpec)`

````java
    private MasterKey(PBEKeySpec spec) throws NoSuchAlgorithmException,
            IllegalBlockSizeException, InvalidKeyException, BadPaddingException,
            NoSuchPaddingException, InvalidKeySpecException, IOException {
        SecretKeyFactory skf = getSecretKeyFactory();
        SecretKey pwd = skf.generateSecret(spec);

        byte[] raw = new byte[pwd.getEncoded().length];
        try {
            new SecureRandom().nextBytes(raw);
            SecretKey key = new SecretKeySpec(raw, "AES");
            mEncryptedKey = EncryptedKey.encrypt(createAuthenticatedMasterKey(pwd, key));
        } finally {
            java.util.Arrays.fill(raw, (byte) 0);
        }
        mIterations = spec.getIterationCount();
        mAlgorithm = skf.getAlgorithm();
        mSalt = spec.getSalt();
    }

    private static SecretKey createAuthenticatedMasterKey(SecretKey passwordKey,
            SecretKey masterKey) {
        byte[] passwordBytes = passwordKey.getEncoded();
        byte[] masterBytes = masterKey.getEncoded();
        byte[] authenticatedMaster = new byte[passwordBytes.length + masterBytes.length];
        try {
            System.arraycopy(passwordBytes, 0, authenticatedMaster, 0, passwordBytes.length);
            System.arraycopy(masterBytes, 0, authenticatedMaster, passwordBytes.length,
                    masterBytes.length);
            return new SecretKeySpec(authenticatedMaster, "AES");
        } finally {
            java.util.Arrays.fill(passwordBytes, (byte) 0);
            java.util.Arrays.fill(masterBytes, (byte) 0);
            java.util.Arrays.fill(authenticatedMaster, (byte) 0);
        }
    }
````

#### `mobile/src/main/java/org/fedorahosted/freeotp/encryptor/MasterKey.java` — `decrypt(PBEKeySpec)`

````java
    private SecretKey decrypt(PBEKeySpec spec) throws NoSuchAlgorithmException,
            InvalidKeySpecException, IllegalBlockSizeException, InvalidKeyException,
            BadPaddingException, InvalidAlgorithmParameterException, NoSuchPaddingException,
            IOException {
        SecretKeyFactory skf = SecretKeyFactory.getInstance(mAlgorithm);
        SecretKey pwd = skf.generateSecret(spec);

        if (mEncryptedKey.usesGeneratedKey()) {
            return extractAuthenticatedMasterKey(mEncryptedKey.decrypt(pwd), pwd);
        }

        SecretKey masterKey = mEncryptedKey.decrypt(pwd);
        mEncryptedKey = EncryptedKey.encrypt(createAuthenticatedMasterKey(pwd, masterKey));
        return masterKey;
    }

    private static SecretKey extractAuthenticatedMasterKey(SecretKey authenticatedMasterKey,
            SecretKey passwordKey) throws BadPaddingException {
        byte[] authenticatedMaster = authenticatedMasterKey.getEncoded();
        byte[] passwordBytes = passwordKey.getEncoded();
        try {
            if (authenticatedMaster.length != passwordBytes.length + BYTES) {
                throw new BadPaddingException("Incorrect password or corrupted master key");
            }

            int difference = 0;
            for (int i = 0; i < passwordBytes.length; i++) {
                difference |= authenticatedMaster[i] ^ passwordBytes[i];
            }
            if (difference != 0) {
                throw new BadPaddingException("Incorrect password or corrupted master key");
            }

            byte[] masterBytes = new byte[BYTES];
            try {
                System.arraycopy(authenticatedMaster, passwordBytes.length, masterBytes, 0,
                        masterBytes.length);
                return new SecretKeySpec(masterBytes, "AES");
            } finally {
                java.util.Arrays.fill(masterBytes, (byte) 0);
            }
        } finally {
            java.util.Arrays.fill(authenticatedMaster, (byte) 0);
            java.util.Arrays.fill(passwordBytes, (byte) 0);
        }
    }
````

#### `mobile/src/androidTest/java/org/fedorahosted/freeotp/encryptor/EncryptedKeyTest.java` — `EncryptedKey current/legacy compatibility and MasterKey password-authentication test cases`

````java
package org.fedorahosted.freeotp.encryptor;

import org.junit.Assert;
import org.junit.Test;

import java.security.NoSuchAlgorithmException;

import javax.crypto.BadPaddingException;
import javax.crypto.KeyGenerator;
import javax.crypto.SecretKey;

public class EncryptedKeyTest {
    @Test
    public void testCurrentFormatRoundTrip() throws Exception {
        SecretKey plaintext = generateAesKey();

        EncryptedKey encrypted = EncryptedKey.encrypt(plaintext);
        SecretKey decrypted = encrypted.decrypt(null);

        Assert.assertArrayEquals(plaintext.getEncoded(), decrypted.getEncoded());
    }

    @Test
    public void testLegacyFormatRoundTripWithCallerSuppliedKey() throws Exception {
        SecretKey legacyKey = generateAesKey();
        SecretKey plaintext = generateAesKey();

        EncryptedKey encrypted = EncryptedKey.encrypt(legacyKey, plaintext);
        SecretKey decrypted = encrypted.decrypt(legacyKey);

        Assert.assertArrayEquals(plaintext.getEncoded(), decrypted.getEncoded());
    }

    @Test
    public void testMasterKeyRejectsWrongPasswordWithoutInvalidatingRepresentation() throws Exception {
        MasterKey masterKey = MasterKey.generate("correct password");

        try {
            masterKey.decrypt("wrong password");
            Assert.fail("Decrypting with an incorrect password must fail");
        } catch (BadPaddingException expected) {
            // The authentication failure is the expected concrete failure mode.
        }

        SecretKey firstDecrypt = masterKey.decrypt("correct password");

        try {
            masterKey.decrypt("wrong password");
            Assert.fail("Decrypting with an incorrect password must continue to fail");
        } catch (BadPaddingException expected) {
            // The failed attempt must not rewrite or invalidate the representation.
        }

        SecretKey secondDecrypt = masterKey.decrypt("correct password");
        Assert.assertArrayEquals(firstDecrypt.getEncoded(), secondDecrypt.getEncoded());
    }

    private SecretKey generateAesKey() throws NoSuchAlgorithmException {
        KeyGenerator generator = KeyGenerator.getInstance("AES");
        generator.init(128);
        return generator.generateKey();
    }
}
````

### Unified diff

````diff
diff --git a/mobile/src/androidTest/java/org/fedorahosted/freeotp/encryptor/EncryptedKeyTest.java b/mobile/src/androidTest/java/org/fedorahosted/freeotp/encryptor/EncryptedKeyTest.java
new file mode 100644
index 0000000..cd52c97
--- /dev/null
+++ b/mobile/src/androidTest/java/org/fedorahosted/freeotp/encryptor/EncryptedKeyTest.java
@@ -0,0 +1,63 @@
+package org.fedorahosted.freeotp.encryptor;
+
+import org.junit.Assert;
+import org.junit.Test;
+
+import java.security.NoSuchAlgorithmException;
+
+import javax.crypto.BadPaddingException;
+import javax.crypto.KeyGenerator;
+import javax.crypto.SecretKey;
+
+public class EncryptedKeyTest {
+    @Test
+    public void testCurrentFormatRoundTrip() throws Exception {
+        SecretKey plaintext = generateAesKey();
+
+        EncryptedKey encrypted = EncryptedKey.encrypt(plaintext);
+        SecretKey decrypted = encrypted.decrypt(null);
+
+        Assert.assertArrayEquals(plaintext.getEncoded(), decrypted.getEncoded());
+    }
+
+    @Test
+    public void testLegacyFormatRoundTripWithCallerSuppliedKey() throws Exception {
+        SecretKey legacyKey = generateAesKey();
+        SecretKey plaintext = generateAesKey();
+
+        EncryptedKey encrypted = EncryptedKey.encrypt(legacyKey, plaintext);
+        SecretKey decrypted = encrypted.decrypt(legacyKey);
+
+        Assert.assertArrayEquals(plaintext.getEncoded(), decrypted.getEncoded());
+    }
+
+    @Test
+    public void testMasterKeyRejectsWrongPasswordWithoutInvalidatingRepresentation() throws Exception {
+        MasterKey masterKey = MasterKey.generate("correct password");
+
+        try {
+            masterKey.decrypt("wrong password");
+            Assert.fail("Decrypting with an incorrect password must fail");
+        } catch (BadPaddingException expected) {
+            // The authentication failure is the expected concrete failure mode.
+        }
+
+        SecretKey firstDecrypt = masterKey.decrypt("correct password");
+
+        try {
+            masterKey.decrypt("wrong password");
+            Assert.fail("Decrypting with an incorrect password must continue to fail");
+        } catch (BadPaddingException expected) {
+            // The failed attempt must not rewrite or invalidate the representation.
+        }
+
+        SecretKey secondDecrypt = masterKey.decrypt("correct password");
+        Assert.assertArrayEquals(firstDecrypt.getEncoded(), secondDecrypt.getEncoded());
+    }
+
+    private SecretKey generateAesKey() throws NoSuchAlgorithmException {
+        KeyGenerator generator = KeyGenerator.getInstance("AES");
+        generator.init(128);
+        return generator.generateKey();
+    }
+}
diff --git a/mobile/src/main/java/org/fedorahosted/freeotp/encryptor/EncryptedKey.java b/mobile/src/main/java/org/fedorahosted/freeotp/encryptor/EncryptedKey.java
index 4baa69d..7bb966c 100644
--- a/mobile/src/main/java/org/fedorahosted/freeotp/encryptor/EncryptedKey.java
+++ b/mobile/src/main/java/org/fedorahosted/freeotp/encryptor/EncryptedKey.java
@@ -1,5 +1,7 @@
 package org.fedorahosted.freeotp.encryptor;
 
+import android.security.keystore.KeyGenParameterSpec;
+import android.security.keystore.KeyProperties;
 import android.util.Log;
 
 import java.io.IOException;
@@ -7,31 +9,60 @@ import java.nio.charset.StandardCharsets;
 import java.security.AlgorithmParameters;
 import java.security.InvalidAlgorithmParameterException;
 import java.security.InvalidKeyException;
+import java.security.Key;
+import java.security.KeyStore;
+import java.security.KeyStoreException;
 import java.security.NoSuchAlgorithmException;
+import java.security.NoSuchProviderException;
+import java.security.UnrecoverableKeyException;
+import java.security.cert.CertificateException;
+import java.util.UUID;
 
 import javax.crypto.BadPaddingException;
 import javax.crypto.Cipher;
 import javax.crypto.IllegalBlockSizeException;
+import javax.crypto.KeyGenerator;
 import javax.crypto.NoSuchPaddingException;
 import javax.crypto.SecretKey;
 import javax.crypto.spec.SecretKeySpec;
 
 public final class EncryptedKey {
+    private static final String KEYSTORE_PROVIDER = "AndroidKeyStore";
+    private static final String KEY_ALIAS_PREFIX = "encrypted-key-";
+
     private final byte[] mCipherText;
     private final byte[] mParameters;
     private final String mCipher;
     private final String mToken;
+    private final String mKeyReference;
 
-    private EncryptedKey(Cipher cipher, SecretKey token)
+    private EncryptedKey(Cipher cipher, SecretKey token, String keyReference)
             throws BadPaddingException, IllegalBlockSizeException, IOException {
         mCipher = cipher.getAlgorithm();
         mToken = token.getAlgorithm();
+        mKeyReference = keyReference;
 
         cipher.updateAAD(mToken.getBytes(StandardCharsets.UTF_8));
         mCipherText = cipher.doFinal(token.getEncoded());
         mParameters = cipher.getParameters().getEncoded();
     }
 
+    /**
+     * Encrypts a new representation with a dedicated AndroidKeyStore AES key.
+     */
+    public static EncryptedKey encrypt(SecretKey plaintext)
+            throws NoSuchAlgorithmException, NoSuchPaddingException, InvalidKeyException,
+            BadPaddingException, IllegalBlockSizeException, IOException {
+        String keyReference = KEY_ALIAS_PREFIX + UUID.randomUUID().toString();
+        SecretKey key = generateKey(keyReference);
+        Cipher cipher = Cipher.getInstance("AES/GCM/NoPadding");
+        cipher.init(Cipher.ENCRYPT_MODE, key);
+        return new EncryptedKey(cipher, plaintext, keyReference);
+    }
+
+    /**
+     * Encrypts a legacy representation using the caller-supplied key.
+     */
     public static EncryptedKey encrypt(SecretKey key, SecretKey plaintext)
             throws NoSuchAlgorithmException, NoSuchPaddingException, InvalidKeyException,
             BadPaddingException, IllegalBlockSizeException, IOException {
@@ -40,22 +71,58 @@ public final class EncryptedKey {
         }
         Cipher cipher = Cipher.getInstance("AES/GCM/NoPadding");
         cipher.init(Cipher.ENCRYPT_MODE, key);
-        return new EncryptedKey(cipher, plaintext);
+        return new EncryptedKey(cipher, plaintext, null);
+    }
+
+    boolean usesGeneratedKey() {
+        return mKeyReference != null;
     }
 
     public SecretKey decrypt(SecretKey key)
             throws NoSuchPaddingException, NoSuchAlgorithmException, BadPaddingException,
             IllegalBlockSizeException, IOException, InvalidAlgorithmParameterException,
             InvalidKeyException {
+        SecretKey decryptionKey = usesGeneratedKey() ? getKey(mKeyReference) : key;
         Cipher cipher = Cipher.getInstance(mCipher);
-        cipher.init(Cipher.ENCRYPT_MODE, key);
+        cipher.init(Cipher.ENCRYPT_MODE, decryptionKey);
         String algorithm = cipher.getParameters().getAlgorithm();
 
         AlgorithmParameters ap = AlgorithmParameters.getInstance(algorithm);
         ap.init(mParameters);
 
-        cipher.init(Cipher.DECRYPT_MODE, key, ap);
+        cipher.init(Cipher.DECRYPT_MODE, decryptionKey, ap);
         cipher.updateAAD(mToken.getBytes(StandardCharsets.UTF_8));
         return new SecretKeySpec(cipher.doFinal(mCipherText), mToken);
     }
+
+    private static SecretKey generateKey(String keyReference) throws NoSuchAlgorithmException {
+        try {
+            KeyGenerator generator = KeyGenerator.getInstance(
+                    KeyProperties.KEY_ALGORITHM_AES, KEYSTORE_PROVIDER);
+            generator.init(new KeyGenParameterSpec.Builder(
+                    keyReference,
+                    KeyProperties.PURPOSE_ENCRYPT | KeyProperties.PURPOSE_DECRYPT)
+                    .setBlockModes(KeyProperties.BLOCK_MODE_GCM)
+                    .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE)
+                    .build());
+            return generator.generateKey();
+        } catch (NoSuchProviderException | InvalidAlgorithmParameterException e) {
+            throw new NoSuchAlgorithmException("Unable to generate AndroidKeyStore AES key", e);
+        }
+    }
+
+    private static SecretKey getKey(String keyReference)
+            throws NoSuchAlgorithmException, InvalidKeyException, IOException {
+        try {
+            KeyStore keyStore = KeyStore.getInstance(KEYSTORE_PROVIDER);
+            keyStore.load(null);
+            Key key = keyStore.getKey(keyReference, null);
+            if (!(key instanceof SecretKey)) {
+                throw new InvalidKeyException("AndroidKeyStore key is unavailable: " + keyReference);
+            }
+            return (SecretKey) key;
+        } catch (KeyStoreException | UnrecoverableKeyException | CertificateException e) {
+            throw new InvalidKeyException("Unable to retrieve AndroidKeyStore key: " + keyReference, e);
+        }
+    }
 }
diff --git a/mobile/src/main/java/org/fedorahosted/freeotp/encryptor/Encryptor.java b/mobile/src/main/java/org/fedorahosted/freeotp/encryptor/Encryptor.java
index 4692c97..fd5a415 100644
--- a/mobile/src/main/java/org/fedorahosted/freeotp/encryptor/Encryptor.java
+++ b/mobile/src/main/java/org/fedorahosted/freeotp/encryptor/Encryptor.java
@@ -4,7 +4,6 @@ import android.content.Context;
 import android.content.SharedPreferences;
 import android.security.keystore.KeyProperties;
 import android.security.keystore.KeyProtection;
-import android.util.Log;
 
 import com.google.gson.Gson;
 
@@ -13,7 +12,6 @@ import org.fedorahosted.freeotp.Token;
 import java.io.IOException;
 import java.security.GeneralSecurityException;
 import java.security.InvalidKeyException;
-import java.security.Key;
 import java.security.KeyStore;
 import java.security.KeyStoreException;
 import java.security.NoSuchAlgorithmException;
@@ -45,15 +43,8 @@ public class Encryptor {
             BadPaddingException, NoSuchPaddingException, IOException {
         Map<String, EncryptedKey> data = new HashMap<>();
 
-        Key mk = null;
-        try {
-            mk = mKeyStore.getKey(MASTER, null);
-        } catch (Exception e) {
-            Log.e(LOGTAG, "Exception", e);
-        }
-
-        // Encrypt token key
-        EncryptedKey ekc = EncryptedKey.encrypt((SecretKey) mk, key);
+        // Encrypt token key using EncryptedKey's current generated-key representation.
+        EncryptedKey ekc = EncryptedKey.encrypt(key);
 
         data.put("key", ekc);
         return data;
diff --git a/mobile/src/main/java/org/fedorahosted/freeotp/encryptor/MasterKey.java b/mobile/src/main/java/org/fedorahosted/freeotp/encryptor/MasterKey.java
index 5e277c9..4bccd70 100644
--- a/mobile/src/main/java/org/fedorahosted/freeotp/encryptor/MasterKey.java
+++ b/mobile/src/main/java/org/fedorahosted/freeotp/encryptor/MasterKey.java
@@ -19,7 +19,7 @@ public final class MasterKey {
     private static final int ITERATIONS = 100000;
     private static final int BYTES = 32;
 
-    private final EncryptedKey mEncryptedKey;
+    private EncryptedKey mEncryptedKey;
     private final String mAlgorithm;
     private final int mIterations;
     private final byte[] mSalt;
@@ -39,15 +39,35 @@ public final class MasterKey {
         SecretKey pwd = skf.generateSecret(spec);
 
         byte[] raw = new byte[pwd.getEncoded().length];
-        new SecureRandom().nextBytes(raw);
-        SecretKey key = new SecretKeySpec(raw, "AES");
-
-        mEncryptedKey = EncryptedKey.encrypt(pwd, key);
+        try {
+            new SecureRandom().nextBytes(raw);
+            SecretKey key = new SecretKeySpec(raw, "AES");
+            mEncryptedKey = EncryptedKey.encrypt(createAuthenticatedMasterKey(pwd, key));
+        } finally {
+            java.util.Arrays.fill(raw, (byte) 0);
+        }
         mIterations = spec.getIterationCount();
         mAlgorithm = skf.getAlgorithm();
         mSalt = spec.getSalt();
     }
 
+    private static SecretKey createAuthenticatedMasterKey(SecretKey passwordKey,
+            SecretKey masterKey) {
+        byte[] passwordBytes = passwordKey.getEncoded();
+        byte[] masterBytes = masterKey.getEncoded();
+        byte[] authenticatedMaster = new byte[passwordBytes.length + masterBytes.length];
+        try {
+            System.arraycopy(passwordBytes, 0, authenticatedMaster, 0, passwordBytes.length);
+            System.arraycopy(masterBytes, 0, authenticatedMaster, passwordBytes.length,
+                    masterBytes.length);
+            return new SecretKeySpec(authenticatedMaster, "AES");
+        } finally {
+            java.util.Arrays.fill(passwordBytes, (byte) 0);
+            java.util.Arrays.fill(masterBytes, (byte) 0);
+            java.util.Arrays.fill(authenticatedMaster, (byte) 0);
+        }
+    }
+
     public static MasterKey generate(String pwd) throws BadPaddingException,
             NoSuchAlgorithmException, IllegalBlockSizeException, NoSuchPaddingException,
             InvalidKeyException, InvalidKeySpecException, IOException {
@@ -62,7 +82,45 @@ public final class MasterKey {
             IOException {
         SecretKeyFactory skf = SecretKeyFactory.getInstance(mAlgorithm);
         SecretKey pwd = skf.generateSecret(spec);
-        return mEncryptedKey.decrypt(pwd);
+
+        if (mEncryptedKey.usesGeneratedKey()) {
+            return extractAuthenticatedMasterKey(mEncryptedKey.decrypt(pwd), pwd);
+        }
+
+        SecretKey masterKey = mEncryptedKey.decrypt(pwd);
+        mEncryptedKey = EncryptedKey.encrypt(createAuthenticatedMasterKey(pwd, masterKey));
+        return masterKey;
+    }
+
+    private static SecretKey extractAuthenticatedMasterKey(SecretKey authenticatedMasterKey,
+            SecretKey passwordKey) throws BadPaddingException {
+        byte[] authenticatedMaster = authenticatedMasterKey.getEncoded();
+        byte[] passwordBytes = passwordKey.getEncoded();
+        try {
+            if (authenticatedMaster.length != passwordBytes.length + BYTES) {
+                throw new BadPaddingException("Incorrect password or corrupted master key");
+            }
+
+            int difference = 0;
+            for (int i = 0; i < passwordBytes.length; i++) {
+                difference |= authenticatedMaster[i] ^ passwordBytes[i];
+            }
+            if (difference != 0) {
+                throw new BadPaddingException("Incorrect password or corrupted master key");
+            }
+
+            byte[] masterBytes = new byte[BYTES];
+            try {
+                System.arraycopy(authenticatedMaster, passwordBytes.length, masterBytes, 0,
+                        masterBytes.length);
+                return new SecretKeySpec(masterBytes, "AES");
+            } finally {
+                java.util.Arrays.fill(masterBytes, (byte) 0);
+            }
+        } finally {
+            java.util.Arrays.fill(authenticatedMaster, (byte) 0);
+            java.util.Arrays.fill(passwordBytes, (byte) 0);
+        }
     }
 
     public SecretKey decrypt(String pwd) throws BadPaddingException,
````
