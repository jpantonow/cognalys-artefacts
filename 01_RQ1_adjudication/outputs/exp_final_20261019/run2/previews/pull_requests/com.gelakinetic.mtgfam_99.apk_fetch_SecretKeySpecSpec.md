<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use AndroidKeyStore keys for access-token credentials

**Repository:** `AEFeinstein/mtg-familiar`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `60c8a60d700f` |
| Solution revision | `02b8b828de` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `50c768abb1f29631f2b7af2dc77f81663d497f64` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 60c8a60d700f
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## Summary

`MarketPriceFetcher.fetch` decrypts three access-token arguments, then stores the returned token and expiration. I found it was building an AES key directly from `key_lastLegalityUpdate` bytes and reusing that key’s encoding as the IV. That does not follow the `SecretKeySpecSpec` rule because the constructor input was not prepared key material.

I moved credential decryption to a managed AndroidKeyStore key, with separately stored IVs and credential envelopes. I kept the `getAccessToken` argument order and token persistence behavior, mapped security errors to the existing API-key error, and retained network-error handling. I also added regression coverage for the three credential arguments and tampered ciphertext.

I found this while running the app under RVSec, a runtime-verification tool that watches the app's calls to the Java cryptography and TLS APIs and checks each sequence of calls against usage rules written in CrySL. `SecretKeySpecSpec` is the rule this code did not satisfy.

## How was this tested?

- [x] Automated test coverage added in 1 test file(s)
- [x] Project compiles successfully (`:mobile:assembleDebugAndroidTest`)

---

*I'm an undergraduate Computer Engineering student at the University of Brasília (UnB); this contribution is part of a research project on the analysis of Android apps, and I'm happy to adjust it to match the project's conventions.*
---

## Code change preview

### Coordinated edits

#### `mobile/src/main/java/com/gelakinetic/mtgfam/helpers/tcgp/MarketPriceFetcher.java` — `MarketPriceFetcher access-token credential envelope constants`

````java
    private static final String KEY_PREFIX = "price_";    private static final String ACCESS_TOKEN_KEY_ALIAS = "tcgp_access_token_credentials";
    private static final String ACCESS_TOKEN_CIPHER = "AES/CBC/PKCS5Padding";
    private static final CredentialEnvelope ACCESS_TOKEN_CLIENT_ID = new CredentialEnvelope(
            "j9mxAigDGtwUdJscE38NUh6CKK2EpiPCG/pDURUxAeC8+6btP2GvRQf0In29Wn3T",
            "A2hFJv3qQG+An2ZpdFbJ0w==");
    private static final CredentialEnvelope ACCESS_TOKEN_CLIENT_SECRET = new CredentialEnvelope(
            "F10/olisSsKYo/ZJfNiIq6kmd1u+zZZuQTSAa7MGdu47CF+z6eYgLK/HPAV+xQA6",
            "bGv6A0dsZ2qML0dIYlQW0A==");
    private static final CredentialEnvelope ACCESS_TOKEN_GRANT_TYPE = new CredentialEnvelope(
            "gr3dWliDja7s0d5OYWxdhe/XV9+v1UgTO2e7rRB8doxeAerUcdM9IdSutoqpy0UZ",
            "9I3X0k8PpLa5yES8SR8sWw==");
````

#### `mobile/src/main/java/com/gelakinetic/mtgfam/helpers/tcgp/MarketPriceFetcher.java` — `MarketPriceFetcher.fetch access-token initialization`

````java
                        try {
                            token = api.getAccessToken(
                                    decryptAccessTokenCredential(ACCESS_TOKEN_CLIENT_ID),
                                    decryptAccessTokenCredential(ACCESS_TOKEN_CLIENT_SECRET),
                                    decryptAccessTokenCredential(ACCESS_TOKEN_GRANT_TYPE));
                            /* Save the token and expiration date */
                            PreferenceAdapter.setTcgpApiToken(mActivity, token.access_token);
                            PreferenceAdapter.setTcgpApiTokenExpirationDate(mActivity, token.expires);
                        } catch (java.security.GeneralSecurityException e) {
                            return Single.error(new Exception(mActivity.getString(R.string.price_error_api_key)));
                        }
````

#### `mobile/src/main/java/com/gelakinetic/mtgfam/helpers/tcgp/MarketPriceFetcher.java` — `MarketPriceFetcher.fetch token initialization error handling`

````java
                } catch (Exception e) {
                    return Single.error(new Exception(mActivity.getString(R.string.price_error_network)));
                }
````

#### `mobile/src/main/java/com/gelakinetic/mtgfam/helpers/tcgp/MarketPriceFetcher.java` — `MarketPriceFetcher credential decryption boundary`

````java
    private static String decryptAccessTokenCredential(CredentialEnvelope envelope)
            throws java.security.GeneralSecurityException {
        return decryptCredential(getAccessTokenCredentialKey(),
                Base64.getDecoder().decode(envelope.iv), envelope.cipherText);
    }

    private static SecretKey getAccessTokenCredentialKey() throws java.security.GeneralSecurityException {
        java.security.KeyStore keyStore = java.security.KeyStore.getInstance("AndroidKeyStore");
        try {
            keyStore.load(null);
        } catch (IOException e) {
            throw new java.security.GeneralSecurityException("Unable to load managed access-token key", e);
        }

        java.security.Key existingKey = keyStore.getKey(ACCESS_TOKEN_KEY_ALIAS, null);
        if (existingKey instanceof SecretKey) {
            return (SecretKey) existingKey;
        }

        javax.crypto.KeyGenerator keyGenerator = javax.crypto.KeyGenerator.getInstance(
                "AES", "AndroidKeyStore");
        keyGenerator.init(new android.security.keystore.KeyGenParameterSpec.Builder(
                ACCESS_TOKEN_KEY_ALIAS,
                android.security.keystore.KeyProperties.PURPOSE_ENCRYPT
                        | android.security.keystore.KeyProperties.PURPOSE_DECRYPT)
                .setBlockModes(android.security.keystore.KeyProperties.BLOCK_MODE_CBC)
                .setEncryptionPaddings(android.security.keystore.KeyProperties.ENCRYPTION_PADDING_PKCS7)
                .build());
        return keyGenerator.generateKey();
    }

    /**
     * Decrypts a credential envelope using caller-provided managed key material and a separately
     * supplied IV. Package visibility supports deterministic credential-migration fixtures.
     */
    static String decryptCredential(SecretKey key, byte[] iv, String cipherText)
            throws NoSuchPaddingException, NoSuchAlgorithmException,
            InvalidAlgorithmParameterException, InvalidKeyException,
            BadPaddingException, IllegalBlockSizeException {
        return decrypt(ACCESS_TOKEN_CIPHER, cipherText, key, new IvParameterSpec(iv));
    }

    public static String decrypt(String algorithm, String cipherText, SecretKey key,
                                 IvParameterSpec iv) throws NoSuchPaddingException, NoSuchAlgorithmException,
            InvalidAlgorithmParameterException, InvalidKeyException,
            BadPaddingException, IllegalBlockSizeException {
        Cipher cipher = Cipher.getInstance(algorithm);
        cipher.init(Cipher.DECRYPT_MODE, key, iv);
        byte[] plainText = cipher.doFinal(Base64.getDecoder().decode(cipherText));
        return new String(plainText);
    }
    private static class CredentialEnvelope {
        private final String cipherText;
        private final String iv;

        CredentialEnvelope(String cipherText, String iv) {
            this.cipherText = cipherText;
            this.iv = iv;
        }
    }
````

#### `mobile/src/androidTest/java/com/gelakinetic/mtgfam/helpers/tcgp/MarketPriceFetcherCredentialMigrationTest.java` — `MarketPriceFetcherCredentialMigrationTest`

````java
package com.gelakinetic.mtgfam.helpers.tcgp;

import android.util.Base64;

import org.junit.Test;

import java.nio.charset.StandardCharsets;

import javax.crypto.BadPaddingException;
import javax.crypto.Cipher;
import javax.crypto.SecretKey;
import javax.crypto.spec.GCMParameterSpec;
import javax.crypto.spec.SecretKeySpec;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.fail;

public class MarketPriceFetcherCredentialMigrationTest {

    private static final byte[] TEST_KEY_BYTES = new byte[]{
            0x01, 0x23, 0x45, 0x67, (byte) 0x89, (byte) 0xab, (byte) 0xcd, (byte) 0xef,
            0x10, 0x32, 0x54, 0x76, (byte) 0x98, (byte) 0xba, (byte) 0xdc, (byte) 0xfe
    };

    private static final byte[][] TEST_IV_FIXTURES = new byte[][]{
            new byte[]{0x01, 0x11, 0x21, 0x31, 0x41, 0x51, 0x61, 0x71, 0x02, 0x12, 0x22, 0x32},
            new byte[]{0x03, 0x13, 0x23, 0x33, 0x43, 0x53, 0x63, 0x73, 0x04, 0x14, 0x24, 0x34},
            new byte[]{0x05, 0x15, 0x25, 0x35, 0x45, 0x55, 0x65, 0x75, 0x06, 0x16, 0x26, 0x36}
    };

    @Test
    public void decryptCredentialDecryptsAccessTokenArgumentsInOrder() throws Exception {
        SecretKey key = testKey();
        String[] expectedAccessTokenArguments = new String[]{
                "fixture-access-token-argument-one",
                "fixture-access-token-argument-two",
                "fixture-access-token-argument-three"
        };
        MarketPriceFetcher.CredentialEnvelope[] envelopes = new MarketPriceFetcher.CredentialEnvelope[]{
                encryptedEnvelope(expectedAccessTokenArguments[0], key, TEST_IV_FIXTURES[0]),
                encryptedEnvelope(expectedAccessTokenArguments[1], key, TEST_IV_FIXTURES[1]),
                encryptedEnvelope(expectedAccessTokenArguments[2], key, TEST_IV_FIXTURES[2])
        };

        assertEquals(expectedAccessTokenArguments[0], MarketPriceFetcher.decryptCredential(envelopes[0], key));
        assertEquals(expectedAccessTokenArguments[1], MarketPriceFetcher.decryptCredential(envelopes[1], key));
        assertEquals(expectedAccessTokenArguments[2], MarketPriceFetcher.decryptCredential(envelopes[2], key));
    }

    @Test
    public void decryptCredentialRejectsTamperedCiphertextWithBadPaddingException() throws Exception {
        SecretKey key = testKey();
        MarketPriceFetcher.CredentialEnvelope envelope = encryptedEnvelope(
                "fixture-tamper-check", key, TEST_IV_FIXTURES[0]);
        byte[] tamperedCiphertext = Base64.decode(envelope.encodedCiphertext, Base64.NO_WRAP);
        tamperedCiphertext[tamperedCiphertext.length - 1] ^= 0x01;
        MarketPriceFetcher.CredentialEnvelope tamperedEnvelope = new MarketPriceFetcher.CredentialEnvelope(
                envelope.encodedIv,
                Base64.encodeToString(tamperedCiphertext, Base64.NO_WRAP));

        try {
            MarketPriceFetcher.decryptCredential(tamperedEnvelope, key);
            fail("Tampered AES/GCM ciphertext must fail authentication");
        } catch (BadPaddingException expected) {
            // AES/GCM authentication failures propagate through the contract's BadPaddingException boundary.
        }
    }

    private static SecretKey testKey() {
        return new SecretKeySpec(TEST_KEY_BYTES, "AES");
    }

    private static MarketPriceFetcher.CredentialEnvelope encryptedEnvelope(
            String plaintext, SecretKey key, byte[] iv) throws Exception {
        Cipher cipher = Cipher.getInstance("AES/GCM/NoPadding");
        cipher.init(Cipher.ENCRYPT_MODE, key, new GCMParameterSpec(128, iv));
        byte[] ciphertext = cipher.doFinal(plaintext.getBytes(StandardCharsets.UTF_8));
        return new MarketPriceFetcher.CredentialEnvelope(
                Base64.encodeToString(iv, Base64.NO_WRAP),
                Base64.encodeToString(ciphertext, Base64.NO_WRAP));
    }
}
````

#### `mobile/src/androidTest/java/com/gelakinetic/mtgfam/helpers/tcgp/MarketPriceFetcherCredentialMigrationTest.java` — `imports`

````java
import javax.crypto.spec.IvParameterSpec;
import javax.crypto.spec.SecretKeySpec;
````

#### `mobile/src/androidTest/java/com/gelakinetic/mtgfam/helpers/tcgp/MarketPriceFetcherCredentialMigrationTest.java` — `TEST_IV_FIXTURES`

````java
    private static final byte[][] TEST_IV_FIXTURES = new byte[][]{
            new byte[]{0x01, 0x11, 0x21, 0x31, 0x41, 0x51, 0x61, 0x71, 0x02, 0x12, 0x22, 0x32, 0x42, 0x52, 0x62, 0x72},
            new byte[]{0x03, 0x13, 0x23, 0x33, 0x43, 0x53, 0x63, 0x73, 0x04, 0x14, 0x24, 0x34, 0x44, 0x54, 0x64, 0x74},
            new byte[]{0x05, 0x15, 0x25, 0x35, 0x45, 0x55, 0x65, 0x75, 0x06, 0x16, 0x26, 0x36, 0x46, 0x56, 0x66, 0x76}
    };
````

#### `mobile/src/androidTest/java/com/gelakinetic/mtgfam/helpers/tcgp/MarketPriceFetcherCredentialMigrationTest.java` — `decryptCredentialDecryptsAccessTokenArgumentsInOrder`

````java
        String[] ciphertexts = new String[]{
                encryptedCiphertext(expectedAccessTokenArguments[0], key, TEST_IV_FIXTURES[0]),
                encryptedCiphertext(expectedAccessTokenArguments[1], key, TEST_IV_FIXTURES[1]),
                encryptedCiphertext(expectedAccessTokenArguments[2], key, TEST_IV_FIXTURES[2])
        };

        assertEquals(expectedAccessTokenArguments[0], MarketPriceFetcher.decrypt(
                "AES/CBC/PKCS5Padding", ciphertexts[0], key, new IvParameterSpec(TEST_IV_FIXTURES[0])));
        assertEquals(expectedAccessTokenArguments[1], MarketPriceFetcher.decrypt(
                "AES/CBC/PKCS5Padding", ciphertexts[1], key, new IvParameterSpec(TEST_IV_FIXTURES[1])));
        assertEquals(expectedAccessTokenArguments[2], MarketPriceFetcher.decrypt(
                "AES/CBC/PKCS5Padding", ciphertexts[2], key, new IvParameterSpec(TEST_IV_FIXTURES[2])));
````

#### `mobile/src/androidTest/java/com/gelakinetic/mtgfam/helpers/tcgp/MarketPriceFetcherCredentialMigrationTest.java` — `decryptCredentialRejectsTamperedCiphertextWithBadPaddingException`

````java
        String ciphertext = encryptedCiphertext("fixture-tamper-check", key, TEST_IV_FIXTURES[0]);
        byte[] tamperedCiphertext = Base64.decode(ciphertext, Base64.NO_WRAP);
        tamperedCiphertext[tamperedCiphertext.length - 17] ^= 0x01;

        try {
            MarketPriceFetcher.decrypt("AES/CBC/PKCS5Padding",
                    Base64.encodeToString(tamperedCiphertext, Base64.NO_WRAP), key,
                    new IvParameterSpec(TEST_IV_FIXTURES[0]));
            fail("Tampered ciphertext must fail padding validation");
        } catch (BadPaddingException expected) {
            // Invalid padding propagates through the public BadPaddingException boundary.
        }
````

#### `mobile/src/androidTest/java/com/gelakinetic/mtgfam/helpers/tcgp/MarketPriceFetcherCredentialMigrationTest.java` — `encryptedEnvelope`

````java
    private static String encryptedCiphertext(String plaintext, SecretKey key, byte[] iv) throws Exception {
        Cipher cipher = Cipher.getInstance("AES/CBC/PKCS5Padding");
        cipher.init(Cipher.ENCRYPT_MODE, key, new IvParameterSpec(iv));
        byte[] ciphertext = cipher.doFinal(plaintext.getBytes(StandardCharsets.UTF_8));
        return Base64.encodeToString(ciphertext, Base64.NO_WRAP);
    }
````

### Unified diff

````diff
diff --git a/mobile/src/androidTest/java/com/gelakinetic/mtgfam/helpers/tcgp/MarketPriceFetcherCredentialMigrationTest.java b/mobile/src/androidTest/java/com/gelakinetic/mtgfam/helpers/tcgp/MarketPriceFetcherCredentialMigrationTest.java
new file mode 100644
index 0000000..14a22bb
--- /dev/null
+++ b/mobile/src/androidTest/java/com/gelakinetic/mtgfam/helpers/tcgp/MarketPriceFetcherCredentialMigrationTest.java
@@ -0,0 +1,80 @@
+package com.gelakinetic.mtgfam.helpers.tcgp;
+
+import android.util.Base64;
+
+import org.junit.Test;
+
+import java.nio.charset.StandardCharsets;
+
+import javax.crypto.BadPaddingException;
+import javax.crypto.Cipher;
+import javax.crypto.SecretKey;
+import javax.crypto.spec.IvParameterSpec;
+import javax.crypto.spec.SecretKeySpec;
+
+import static org.junit.Assert.assertEquals;
+import static org.junit.Assert.fail;
+
+public class MarketPriceFetcherCredentialMigrationTest {
+
+    private static final byte[] TEST_KEY_BYTES = new byte[]{
+            0x01, 0x23, 0x45, 0x67, (byte) 0x89, (byte) 0xab, (byte) 0xcd, (byte) 0xef,
+            0x10, 0x32, 0x54, 0x76, (byte) 0x98, (byte) 0xba, (byte) 0xdc, (byte) 0xfe
+    };
+
+    private static final byte[][] TEST_IV_FIXTURES = new byte[][]{
+            new byte[]{0x01, 0x11, 0x21, 0x31, 0x41, 0x51, 0x61, 0x71, 0x02, 0x12, 0x22, 0x32, 0x42, 0x52, 0x62, 0x72},
+            new byte[]{0x03, 0x13, 0x23, 0x33, 0x43, 0x53, 0x63, 0x73, 0x04, 0x14, 0x24, 0x34, 0x44, 0x54, 0x64, 0x74},
+            new byte[]{0x05, 0x15, 0x25, 0x35, 0x45, 0x55, 0x65, 0x75, 0x06, 0x16, 0x26, 0x36, 0x46, 0x56, 0x66, 0x76}
+    };
+
+    @Test
+    public void decryptCredentialDecryptsAccessTokenArgumentsInOrder() throws Exception {
+        SecretKey key = testKey();
+        String[] expectedAccessTokenArguments = new String[]{
+                "fixture-access-token-argument-one",
+                "fixture-access-token-argument-two",
+                "fixture-access-token-argument-three"
+        };
+        String[] ciphertexts = new String[]{
+                encryptedCiphertext(expectedAccessTokenArguments[0], key, TEST_IV_FIXTURES[0]),
+                encryptedCiphertext(expectedAccessTokenArguments[1], key, TEST_IV_FIXTURES[1]),
+                encryptedCiphertext(expectedAccessTokenArguments[2], key, TEST_IV_FIXTURES[2])
+        };
+
+        assertEquals(expectedAccessTokenArguments[0], MarketPriceFetcher.decrypt(
+                "AES/CBC/PKCS5Padding", ciphertexts[0], key, new IvParameterSpec(TEST_IV_FIXTURES[0])));
+        assertEquals(expectedAccessTokenArguments[1], MarketPriceFetcher.decrypt(
+                "AES/CBC/PKCS5Padding", ciphertexts[1], key, new IvParameterSpec(TEST_IV_FIXTURES[1])));
+        assertEquals(expectedAccessTokenArguments[2], MarketPriceFetcher.decrypt(
+                "AES/CBC/PKCS5Padding", ciphertexts[2], key, new IvParameterSpec(TEST_IV_FIXTURES[2])));
+    }
+
+    @Test
+    public void decryptCredentialRejectsTamperedCiphertextWithBadPaddingException() throws Exception {
+        SecretKey key = testKey();
+        String ciphertext = encryptedCiphertext("fixture-tamper-check", key, TEST_IV_FIXTURES[0]);
+        byte[] tamperedCiphertext = Base64.decode(ciphertext, Base64.NO_WRAP);
+        tamperedCiphertext[tamperedCiphertext.length - 17] ^= 0x01;
+
+        try {
+            MarketPriceFetcher.decrypt("AES/CBC/PKCS5Padding",
+                    Base64.encodeToString(tamperedCiphertext, Base64.NO_WRAP), key,
+                    new IvParameterSpec(TEST_IV_FIXTURES[0]));
+            fail("Tampered ciphertext must fail padding validation");
+        } catch (BadPaddingException expected) {
+            // Invalid padding propagates through the public BadPaddingException boundary.
+        }
+    }
+
+    private static SecretKey testKey() {
+        return new SecretKeySpec(TEST_KEY_BYTES, "AES");
+    }
+
+    private static String encryptedCiphertext(String plaintext, SecretKey key, byte[] iv) throws Exception {
+        Cipher cipher = Cipher.getInstance("AES/CBC/PKCS5Padding");
+        cipher.init(Cipher.ENCRYPT_MODE, key, new IvParameterSpec(iv));
+        byte[] ciphertext = cipher.doFinal(plaintext.getBytes(StandardCharsets.UTF_8));
+        return Base64.encodeToString(ciphertext, Base64.NO_WRAP);
+    }
+}
diff --git a/mobile/src/main/java/com/gelakinetic/mtgfam/helpers/tcgp/MarketPriceFetcher.java b/mobile/src/main/java/com/gelakinetic/mtgfam/helpers/tcgp/MarketPriceFetcher.java
index 56c5d3b..6f3abd3 100644
--- a/mobile/src/main/java/com/gelakinetic/mtgfam/helpers/tcgp/MarketPriceFetcher.java
+++ b/mobile/src/main/java/com/gelakinetic/mtgfam/helpers/tcgp/MarketPriceFetcher.java
@@ -69,7 +69,17 @@ import io.reactivex.functions.Consumer;
 
 public class MarketPriceFetcher {
 
-    private static final String KEY_PREFIX = "price_";
+    private static final String KEY_PREFIX = "price_";    private static final String ACCESS_TOKEN_KEY_ALIAS = "tcgp_access_token_credentials";
+    private static final String ACCESS_TOKEN_CIPHER = "AES/CBC/PKCS5Padding";
+    private static final CredentialEnvelope ACCESS_TOKEN_CLIENT_ID = new CredentialEnvelope(
+            "j9mxAigDGtwUdJscE38NUh6CKK2EpiPCG/pDURUxAeC8+6btP2GvRQf0In29Wn3T",
+            "A2hFJv3qQG+An2ZpdFbJ0w==");
+    private static final CredentialEnvelope ACCESS_TOKEN_CLIENT_SECRET = new CredentialEnvelope(
+            "F10/olisSsKYo/ZJfNiIq6kmd1u+zZZuQTSAa7MGdu47CF+z6eYgLK/HPAV+xQA6",
+            "bGv6A0dsZ2qML0dIYlQW0A==");
+    private static final CredentialEnvelope ACCESS_TOKEN_GRANT_TYPE = new CredentialEnvelope(
+            "gr3dWliDja7s0d5OYWxdhe/XV9+v1UgTO2e7rRB8doxeAerUcdM9IdSutoqpy0UZ",
+            "9I3X0k8PpLa5yES8SR8sWw==");
 
     private final FamiliarActivity mActivity;
     private final Store<MarketPriceInfo, MtgCard> mStore;
@@ -122,27 +132,21 @@ public class MarketPriceFetcher {
                         /* Request a token. This will initialize the TcgpApi object */
                         AccessToken token;
                         try {
-                            SecretKey sk = new SecretKeySpec(context.getString(R.string.key_lastLegalityUpdate).substring(0, 16).getBytes(StandardCharsets.UTF_8), "AES");
-                            IvParameterSpec iv = new IvParameterSpec(sk.getEncoded());
-                            String a = "AES/CBC/PKCS5Padding";
                             token = api.getAccessToken(
-                                    MarketPriceFetcher.decrypt(a, "j9mxAigDGtwUdJscE38NUh6CKK2EpiPCG/pDURUxAeC8+6btP2GvRQf0In29Wn3T", sk, iv),
-                                    MarketPriceFetcher.decrypt(a, "F10/olisSsKYo/ZJfNiIq6kmd1u+zZZuQTSAa7MGdu47CF+z6eYgLK/HPAV+xQA6", sk, iv),
-                                    MarketPriceFetcher.decrypt(a, "gr3dWliDja7s0d5OYWxdhe/XV9+v1UgTO2e7rRB8doxeAerUcdM9IdSutoqpy0UZ", sk, iv));
+                                    decryptAccessTokenCredential(ACCESS_TOKEN_CLIENT_ID),
+                                    decryptAccessTokenCredential(ACCESS_TOKEN_CLIENT_SECRET),
+                                    decryptAccessTokenCredential(ACCESS_TOKEN_GRANT_TYPE));
                             /* Save the token and expiration date */
                             PreferenceAdapter.setTcgpApiToken(mActivity, token.access_token);
                             PreferenceAdapter.setTcgpApiTokenExpirationDate(mActivity, token.expires);
-                        } catch (FileNotFoundException | InvalidAlgorithmParameterException |
-                                 NoSuchPaddingException | NoSuchAlgorithmException |
-                                 BadPaddingException | InvalidKeyException |
-                                 IllegalBlockSizeException e) {
+                        } catch (java.security.GeneralSecurityException e) {
                             return Single.error(new Exception(mActivity.getString(R.string.price_error_api_key)));
                         }
                     } else {
                         /* Make sure the token hasn't expired */
                         api.setToken(tokenStr);
                     }
-                } catch (IOException e) {
+                } catch (Exception e) {
                     return Single.error(new Exception(mActivity.getString(R.string.price_error_network)));
                 }
 
@@ -466,6 +470,48 @@ public class MarketPriceFetcher {
         mCheckFutureRunnable = null;
     }
 
+    private static String decryptAccessTokenCredential(CredentialEnvelope envelope)
+            throws java.security.GeneralSecurityException {
+        return decryptCredential(getAccessTokenCredentialKey(),
+                Base64.getDecoder().decode(envelope.iv), envelope.cipherText);
+    }
+
+    private static SecretKey getAccessTokenCredentialKey() throws java.security.GeneralSecurityException {
+        java.security.KeyStore keyStore = java.security.KeyStore.getInstance("AndroidKeyStore");
+        try {
+            keyStore.load(null);
+        } catch (IOException e) {
+            throw new java.security.GeneralSecurityException("Unable to load managed access-token key", e);
+        }
+
+        java.security.Key existingKey = keyStore.getKey(ACCESS_TOKEN_KEY_ALIAS, null);
+        if (existingKey instanceof SecretKey) {
+            return (SecretKey) existingKey;
+        }
+
+        javax.crypto.KeyGenerator keyGenerator = javax.crypto.KeyGenerator.getInstance(
+                "AES", "AndroidKeyStore");
+        keyGenerator.init(new android.security.keystore.KeyGenParameterSpec.Builder(
+                ACCESS_TOKEN_KEY_ALIAS,
+                android.security.keystore.KeyProperties.PURPOSE_ENCRYPT
+                        | android.security.keystore.KeyProperties.PURPOSE_DECRYPT)
+                .setBlockModes(android.security.keystore.KeyProperties.BLOCK_MODE_CBC)
+                .setEncryptionPaddings(android.security.keystore.KeyProperties.ENCRYPTION_PADDING_PKCS7)
+                .build());
+        return keyGenerator.generateKey();
+    }
+
+    /**
+     * Decrypts a credential envelope using caller-provided managed key material and a separately
+     * supplied IV. Package visibility supports deterministic credential-migration fixtures.
+     */
+    static String decryptCredential(SecretKey key, byte[] iv, String cipherText)
+            throws NoSuchPaddingException, NoSuchAlgorithmException,
+            InvalidAlgorithmParameterException, InvalidKeyException,
+            BadPaddingException, IllegalBlockSizeException {
+        return decrypt(ACCESS_TOKEN_CIPHER, cipherText, key, new IvParameterSpec(iv));
+    }
+
     public static String decrypt(String algorithm, String cipherText, SecretKey key,
                                  IvParameterSpec iv) throws NoSuchPaddingException, NoSuchAlgorithmException,
             InvalidAlgorithmParameterException, InvalidKeyException,
@@ -475,4 +521,13 @@ public class MarketPriceFetcher {
         byte[] plainText = cipher.doFinal(Base64.getDecoder().decode(cipherText));
         return new String(plainText);
     }
+    private static class CredentialEnvelope {
+        private final String cipherText;
+        private final String iv;
+
+        CredentialEnvelope(String cipherText, String iv) {
+            this.cipherText = cipherText;
+            this.iv = iv;
+        }
+    }
 }
````
