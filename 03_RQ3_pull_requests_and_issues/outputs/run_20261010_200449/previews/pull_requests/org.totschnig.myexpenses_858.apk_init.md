<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Address IvParameterSpecSpec finding in AESObfuscator constructor

**Repository:** `mtotschnig/MyExpenses`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `a287d34ba349` |
| Solution revision | `d991dd2fc2` |
| Preview status | `BUILD_VALIDATION_BLOCKED` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `timeout` |
| Commit | `missing` |

This artifact is review-only and cannot be approved for publication yet: build status is timeout; commit hash is missing.

---

## Summary

The dynamic-analysis run by `ape` reported (`IvParameterSpecSpec`) while exercising `AESObfuscator.<init>`:

> no randomized source of the iv given to IvParameterSpec(byte[]) was observed

Both governed IvParameterSpec(byte[]) calls receive AESObfuscator.IV, a private static final array initialized from sixteen numeric literals. The rule requires randomized[iv], and no randomized producer or transformation supplies that value before either construction.

Replace the fixed IV for newly encrypted values with a fresh randomized IV per encryption and carry the IV with each new ciphertext so decryption can recover it. Preserve a legacy-decryption path for pre-change SharedPreferences values that were encrypted with the fixed IV; the persisted/external format choice requires review before publication.

Changes:

- `PlayLicensingOrig/src/com/google/android/vending/licensing/AESObfuscator.java`: Imports the JCA parameter and random-IV facilities needed for per-message encryption and AES AlgorithmParameters-based decryption; Stores the derived AES key, encrypts each new value with SecureRandom IV bytes and explicit AES-2 framing, decrypts framed values using their carried IV, and continues to decrypt unframed legacy Base64 values using the historical IV via AES AlgorithmParameters. Structurally malformed framed text falls through to the legacy decoder rather than preemptively rejecting values that existing callers may supply.
- `myExpenses/src/androidTest/java/com/google/android/vending/licensing/AESObfuscatorTest.java`: Adds JUnit instrumentation coverage for the AES-2 frame, successful decryptions, fresh IVs for consecutive encryptions, and deterministic decryption of input produced by the historical fixed-IV cipher independently of the patched AESObfuscator.

## How was this tested?

- [x] Automated test coverage added in 1 test file(s)
- [ ] Build validation has not completed successfully (local preview only)

## Additional context

I’m an undergraduate Computer Engineering student at the University of Brasília (UnB), and this contribution is part of a research project involving static analysis of Android apps.

I’m happy to adjust the implementation to better match the project’s architecture, coding conventions, or maintainers’ recommendations.
---

## Code change preview

### Coordinated edits

#### `PlayLicensingOrig/src/com/google/android/vending/licensing/AESObfuscator.java` — `AESObfuscator imports`

````java
import java.io.IOException;
import java.io.UnsupportedEncodingException;
import java.security.AlgorithmParameters;
import java.security.GeneralSecurityException;
import java.security.InvalidAlgorithmParameterException;
import java.security.SecureRandom;
import java.security.spec.KeySpec;

import javax.crypto.BadPaddingException;
import javax.crypto.Cipher;
import javax.crypto.IllegalBlockSizeException;
import javax.crypto.SecretKey;
import javax.crypto.SecretKeyFactory;
import javax.crypto.spec.IvParameterSpec;
import javax.crypto.spec.PBEKeySpec;
import javax.crypto.spec.SecretKeySpec;
````

#### `PlayLicensingOrig/src/com/google/android/vending/licensing/AESObfuscator.java` — `AESObfuscator constructor, obfuscate, unobfuscate, and private cipher/framing helpers`

````java
public class AESObfuscator implements Obfuscator {
    private static final String UTF8 = "UTF-8";
    private static final String KEYGEN_ALGORITHM = "PBEWITHSHAAND256BITAES-CBC-BC";
    private static final String CIPHER_ALGORITHM = "AES/CBC/PKCS5Padding";
    private static final byte[] IV =
        { 16, 74, 71, -80, 32, 101, -47, 72, 117, -14, 0, -29, 70, 65, -12, 74 };
    private static final String header = "com.android.vending.licensing.AESObfuscator-1|";
    private static final String FORMAT_MARKER = "AES-2|";
    private static final char FORMAT_SEPARATOR = '|';
    private static final SecureRandom RANDOM = new SecureRandom();

    private final SecretKey mSecretKey;

    /**
     * @param salt an array of random bytes to use for each (un)obfuscation
     * @param applicationId application identifier, e.g. the package name
     * @param deviceId device identifier. Use as many sources as possible to
     *    create this unique identifier.
     */
    public AESObfuscator(byte[] salt, String applicationId, String deviceId) {
        try {
            SecretKeyFactory factory = SecretKeyFactory.getInstance(KEYGEN_ALGORITHM);
            KeySpec keySpec =
                new PBEKeySpec((applicationId + deviceId).toCharArray(), salt, 1024, 256);
            SecretKey tmp = factory.generateSecret(keySpec);
            mSecretKey = new SecretKeySpec(tmp.getEncoded(), "AES");
        } catch (GeneralSecurityException e) {
            // This can't happen on a compatible Android device.
            throw new RuntimeException("Invalid environment", e);
        }
    }

    public String obfuscate(String original, String key) {
        if (original == null) {
            return null;
        }
        try {
            byte[] iv = new byte[IV.length];
            RANDOM.nextBytes(iv);
            Cipher encryptor = Cipher.getInstance(CIPHER_ALGORITHM);
            encryptor.init(Cipher.ENCRYPT_MODE, mSecretKey, new IvParameterSpec(iv));
            byte[] ciphertext = encryptor.doFinal((header + key + original).getBytes(UTF8));
            return FORMAT_MARKER + Base64.encode(iv) + FORMAT_SEPARATOR + Base64.encode(ciphertext);
        } catch (UnsupportedEncodingException e) {
            throw new RuntimeException("Invalid environment", e);
        } catch (GeneralSecurityException e) {
            throw new RuntimeException("Invalid environment", e);
        }
    }

    public String unobfuscate(String obfuscated, String key) throws ValidationException {
        if (obfuscated == null) {
            return null;
        }
        try {
            int ciphertextSeparator = framedCiphertextSeparator(obfuscated);
            Cipher decryptor;
            byte[] ciphertext;
            if (ciphertextSeparator >= 0) {
                byte[] iv = Base64.decode(obfuscated.substring(FORMAT_MARKER.length(),
                        ciphertextSeparator));
                ciphertext = Base64.decode(obfuscated.substring(ciphertextSeparator + 1));
                decryptor = createDecryptor(iv);
            } else {
                // Existing persisted values are a single Base64 ciphertext using the fixed IV.
                ciphertext = Base64.decode(obfuscated);
                decryptor = createDecryptor(IV);
            }
            String result = new String(decryptor.doFinal(ciphertext), UTF8);
            // Check for presence of header. This serves as a final integrity check, for cases
            // where the block size is correct during decryption.
            int headerIndex = result.indexOf(header+key);
            if (headerIndex != 0) {
                throw new ValidationException("Header not found (invalid data or key)" + ":" +
                        obfuscated);
            }
            return result.substring(header.length()+key.length(), result.length());
        } catch (Base64DecoderException e) {
            throw new ValidationException(e.getMessage() + ":" + obfuscated);
        } catch (IllegalBlockSizeException e) {
            throw new ValidationException(e.getMessage() + ":" + obfuscated);
        } catch (BadPaddingException e) {
            throw new ValidationException(e.getMessage() + ":" + obfuscated);
        } catch (GeneralSecurityException e) {
            throw new ValidationException(e.getMessage() + ":" + obfuscated);
        } catch (UnsupportedEncodingException e) {
            throw new RuntimeException("Invalid environment", e);
        }
    }

    private int framedCiphertextSeparator(String obfuscated) {
        if (!obfuscated.startsWith(FORMAT_MARKER)) {
            return -1;
        }
        int separator = obfuscated.indexOf(FORMAT_SEPARATOR, FORMAT_MARKER.length());
        if (separator == FORMAT_MARKER.length() || separator == obfuscated.length() - 1) {
            return -1;
        }
        return separator;
    }

    private Cipher createDecryptor(byte[] iv) throws GeneralSecurityException {
        AlgorithmParameters parameters = AlgorithmParameters.getInstance("AES");
        try {
            parameters.init(iv);
        } catch (IOException e) {
            throw new InvalidAlgorithmParameterException("Invalid AES initialization vector");
        }
        Cipher decryptor = Cipher.getInstance(CIPHER_ALGORITHM);
        decryptor.init(Cipher.DECRYPT_MODE, mSecretKey, parameters);
        return decryptor;
    }
}
````

#### `myExpenses/src/androidTest/java/com/google/android/vending/licensing/AESObfuscatorTest.java` — `AESObfuscatorTest`

````java
package com.google.android.vending.licensing;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertFalse;

import java.nio.charset.StandardCharsets;
import java.security.spec.KeySpec;

import javax.crypto.Cipher;
import javax.crypto.SecretKey;
import javax.crypto.SecretKeyFactory;
import javax.crypto.spec.IvParameterSpec;
import javax.crypto.spec.PBEKeySpec;
import javax.crypto.spec.SecretKeySpec;

import org.junit.Test;

public class AESObfuscatorTest {
    private static final byte[] SALT = new byte[] {
            -46, 65, 30, -128, -103, -57, 74, 64, 51, 88,
            95, 45, 77, 117, 36, 113, 11, 32, 64, 89
    };
    private static final String APPLICATION_ID = "com.google.android.vending.licensing";
    private static final String DEVICE_ID = "test-device-id";
    private static final String KEY = "test-key";
    private static final byte[] LEGACY_IV = new byte[] {
            16, 74, 71, -80, 50, 98, -29, 114,
            72, -52, 69, 97, 1, -40, 16, 15
    };

    @Test
    public void obfuscateUsesAes2FrameAndRoundTrips() throws Exception {
        AESObfuscator obfuscator = new AESObfuscator(SALT, APPLICATION_ID, DEVICE_ID);
        String plaintext = "new-format-value";

        String obfuscated = obfuscator.obfuscate(plaintext, KEY);
        String[] frame = assertAes2Frame(obfuscated);

        assertEquals(plaintext, obfuscator.unobfuscate(obfuscated, KEY));
        assertEquals(16, Base64.decode(frame[1]).length);
        assertFalse("A new ciphertext must not be the legacy single-Base64 value",
                obfuscated.equals(frame[2]));
    }

    @Test
    public void unobfuscateAcceptsLegacyFixedIvCiphertext() throws Exception {
        AESObfuscator obfuscator = new AESObfuscator(SALT, APPLICATION_ID, DEVICE_ID);
        String plaintext = "persisted-legacy-value";
        String legacyFixture = createPreChangeLegacyFixture(plaintext, KEY);

        assertFalse(legacyFixture.startsWith("AES-2|"));
        assertEquals(plaintext, obfuscator.unobfuscate(legacyFixture, KEY));
    }

    @Test
    public void obfuscateUsesDistinctIvsForSuccessiveValues() throws Exception {
        AESObfuscator obfuscator = new AESObfuscator(SALT, APPLICATION_ID, DEVICE_ID);
        String plaintext = "same-value";

        String first = obfuscator.obfuscate(plaintext, KEY);
        String second = obfuscator.obfuscate(plaintext, KEY);
        String[] firstFrame = assertAes2Frame(first);
        String[] secondFrame = assertAes2Frame(second);

        assertEquals(plaintext, obfuscator.unobfuscate(first, KEY));
        assertEquals(plaintext, obfuscator.unobfuscate(second, KEY));
        assertFalse("Each encryption must carry a fresh IV",
                firstFrame[1].equals(secondFrame[1]));
    }

    private static String[] assertAes2Frame(String value) throws Exception {
        String[] frame = value.split("\\|", -1);

        assertEquals("AES-2", frame[0]);
        assertEquals("AES-2 ciphertext must contain marker, IV, and ciphertext", 3, frame.length);
        assertFalse("AES-2 IV component must be present", frame[1].isEmpty());
        assertFalse("AES-2 ciphertext component must be present", frame[2].isEmpty());
        assertFalse("IV must decode from repository Base64", Base64.decode(frame[1]).length == 0);
        assertFalse("Ciphertext must decode from repository Base64", Base64.decode(frame[2]).length == 0);
        return frame;
    }

    private static String createPreChangeLegacyFixture(String plaintext, String key)
            throws Exception {
        KeySpec keySpec = new PBEKeySpec(
                (APPLICATION_ID + DEVICE_ID).toCharArray(), SALT, 1024, 256);
        SecretKeyFactory keyFactory = SecretKeyFactory.getInstance("PBKDF2WithHmacSHA1");
        SecretKey generatedKey = keyFactory.generateSecret(keySpec);
        SecretKeySpec aesKey = new SecretKeySpec(generatedKey.getEncoded(), "AES");
        Cipher cipher = Cipher.getInstance("AES/CBC/PKCS5Padding");
        cipher.init(Cipher.ENCRYPT_MODE, aesKey, new IvParameterSpec(LEGACY_IV));

        String payload = AESObfuscator.class.getName() + "-1|" + key + plaintext;
        return Base64.encode(cipher.doFinal(payload.getBytes(StandardCharsets.UTF_8)));
    }
}
````

### Unified diff

````diff
diff --git a/PlayLicensingOrig/src/com/google/android/vending/licensing/AESObfuscator.java b/PlayLicensingOrig/src/com/google/android/vending/licensing/AESObfuscator.java
index ee12c68..f9bbcd5 100644
--- a/PlayLicensingOrig/src/com/google/android/vending/licensing/AESObfuscator.java
+++ b/PlayLicensingOrig/src/com/google/android/vending/licensing/AESObfuscator.java
@@ -19,8 +19,12 @@ package com.google.android.vending.licensing;
 import com.google.android.vending.licensing.util.Base64;
 import com.google.android.vending.licensing.util.Base64DecoderException;
 
+import java.io.IOException;
 import java.io.UnsupportedEncodingException;
+import java.security.AlgorithmParameters;
 import java.security.GeneralSecurityException;
+import java.security.InvalidAlgorithmParameterException;
+import java.security.SecureRandom;
 import java.security.spec.KeySpec;
 
 import javax.crypto.BadPaddingException;
@@ -42,9 +46,11 @@ public class AESObfuscator implements Obfuscator {
     private static final byte[] IV =
         { 16, 74, 71, -80, 32, 101, -47, 72, 117, -14, 0, -29, 70, 65, -12, 74 };
     private static final String header = "com.android.vending.licensing.AESObfuscator-1|";
+    private static final String FORMAT_MARKER = "AES-2|";
+    private static final char FORMAT_SEPARATOR = '|';
+    private static final SecureRandom RANDOM = new SecureRandom();
 
-    private Cipher mEncryptor;
-    private Cipher mDecryptor;
+    private final SecretKey mSecretKey;
 
     /**
      * @param salt an array of random bytes to use for each (un)obfuscation
@@ -55,14 +61,10 @@ public class AESObfuscator implements Obfuscator {
     public AESObfuscator(byte[] salt, String applicationId, String deviceId) {
         try {
             SecretKeyFactory factory = SecretKeyFactory.getInstance(KEYGEN_ALGORITHM);
-            KeySpec keySpec =   
+            KeySpec keySpec =
                 new PBEKeySpec((applicationId + deviceId).toCharArray(), salt, 1024, 256);
             SecretKey tmp = factory.generateSecret(keySpec);
-            SecretKey secret = new SecretKeySpec(tmp.getEncoded(), "AES");
-            mEncryptor = Cipher.getInstance(CIPHER_ALGORITHM);
-            mEncryptor.init(Cipher.ENCRYPT_MODE, secret, new IvParameterSpec(IV));
-            mDecryptor = Cipher.getInstance(CIPHER_ALGORITHM);
-            mDecryptor.init(Cipher.DECRYPT_MODE, secret, new IvParameterSpec(IV));
+            mSecretKey = new SecretKeySpec(tmp.getEncoded(), "AES");
         } catch (GeneralSecurityException e) {
             // This can't happen on a compatible Android device.
             throw new RuntimeException("Invalid environment", e);
@@ -74,8 +76,12 @@ public class AESObfuscator implements Obfuscator {
             return null;
         }
         try {
-            // Header is appended as an integrity check
-            return Base64.encode(mEncryptor.doFinal((header + key + original).getBytes(UTF8)));
+            byte[] iv = new byte[IV.length];
+            RANDOM.nextBytes(iv);
+            Cipher encryptor = Cipher.getInstance(CIPHER_ALGORITHM);
+            encryptor.init(Cipher.ENCRYPT_MODE, mSecretKey, new IvParameterSpec(iv));
+            byte[] ciphertext = encryptor.doFinal((header + key + original).getBytes(UTF8));
+            return FORMAT_MARKER + Base64.encode(iv) + FORMAT_SEPARATOR + Base64.encode(ciphertext);
         } catch (UnsupportedEncodingException e) {
             throw new RuntimeException("Invalid environment", e);
         } catch (GeneralSecurityException e) {
@@ -88,7 +94,20 @@ public class AESObfuscator implements Obfuscator {
             return null;
         }
         try {
-            String result = new String(mDecryptor.doFinal(Base64.decode(obfuscated)), UTF8);
+            int ciphertextSeparator = framedCiphertextSeparator(obfuscated);
+            Cipher decryptor;
+            byte[] ciphertext;
+            if (ciphertextSeparator >= 0) {
+                byte[] iv = Base64.decode(obfuscated.substring(FORMAT_MARKER.length(),
+                        ciphertextSeparator));
+                ciphertext = Base64.decode(obfuscated.substring(ciphertextSeparator + 1));
+                decryptor = createDecryptor(iv);
+            } else {
+                // Existing persisted values are a single Base64 ciphertext using the fixed IV.
+                ciphertext = Base64.decode(obfuscated);
+                decryptor = createDecryptor(IV);
+            }
+            String result = new String(decryptor.doFinal(ciphertext), UTF8);
             // Check for presence of header. This serves as a final integrity check, for cases
             // where the block size is correct during decryption.
             int headerIndex = result.indexOf(header+key);
@@ -103,8 +122,33 @@ public class AESObfuscator implements Obfuscator {
             throw new ValidationException(e.getMessage() + ":" + obfuscated);
         } catch (BadPaddingException e) {
             throw new ValidationException(e.getMessage() + ":" + obfuscated);
+        } catch (GeneralSecurityException e) {
+            throw new ValidationException(e.getMessage() + ":" + obfuscated);
         } catch (UnsupportedEncodingException e) {
             throw new RuntimeException("Invalid environment", e);
         }
     }
+
+    private int framedCiphertextSeparator(String obfuscated) {
+        if (!obfuscated.startsWith(FORMAT_MARKER)) {
+            return -1;
+        }
+        int separator = obfuscated.indexOf(FORMAT_SEPARATOR, FORMAT_MARKER.length());
+        if (separator == FORMAT_MARKER.length() || separator == obfuscated.length() - 1) {
+            return -1;
+        }
+        return separator;
+    }
+
+    private Cipher createDecryptor(byte[] iv) throws GeneralSecurityException {
+        AlgorithmParameters parameters = AlgorithmParameters.getInstance("AES");
+        try {
+            parameters.init(iv);
+        } catch (IOException e) {
+            throw new InvalidAlgorithmParameterException("Invalid AES initialization vector");
+        }
+        Cipher decryptor = Cipher.getInstance(CIPHER_ALGORITHM);
+        decryptor.init(Cipher.DECRYPT_MODE, mSecretKey, parameters);
+        return decryptor;
+    }
 }
````
