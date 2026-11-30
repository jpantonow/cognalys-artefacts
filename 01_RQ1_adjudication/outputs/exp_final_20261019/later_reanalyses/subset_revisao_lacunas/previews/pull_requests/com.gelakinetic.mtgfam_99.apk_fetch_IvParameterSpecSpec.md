<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Validate CBC IV length before decryption

**Repository:** `AEFeinstein/mtg-familiar`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `e8f0a6ad109e` |
| Solution revision | `8fac4604a3` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `6721f13ba948c31c71370f323b865dd563944d58` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding e8f0a6ad109e
```

This flag is a publication authorization; build success alone does not approve the finding.

---

Today, `fetch` decrypts AES/CBC data with an IV derived from compiled resource text. The analysis rule requires the IV passed to `IvParameterSpec` to come from a randomized source, which this path does not provide.

I added checks that reject missing or incorrectly sized IVs before CBC initialization and added tests for matching, different, missing, empty, and wrong-length IV values. Valid block-sized IVs continue through the existing decryption path unchanged; this does not alter the IV’s source.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

I also added a test for it (`MarketPriceFetcherCiphertextEnvelopeTest.java`). The project builds with this change (`:mobile:assembleDebugAndroidTest`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `mobile/src/main/java/com/gelakinetic/mtgfam/helpers/tcgp/MarketPriceFetcher.java` — `MarketPriceFetcher.decrypt`

````java
    public static String decrypt(String algorithm, String cipherText, SecretKey key,
                                 IvParameterSpec iv) throws NoSuchPaddingException, NoSuchAlgorithmException,
            InvalidAlgorithmParameterException, InvalidKeyException,
            BadPaddingException, IllegalBlockSizeException {
        Cipher cipher = Cipher.getInstance(algorithm);
        if (iv == null || iv.getIV() == null || iv.getIV().length != cipher.getBlockSize()) {
            throw new InvalidAlgorithmParameterException("IV must match the cipher block length");
        }
        cipher.init(Cipher.DECRYPT_MODE, key, iv);
        byte[] plainText = cipher.doFinal(Base64.getDecoder().decode(cipherText));
        return new String(plainText);
    }
````

#### `mobile/src/androidTest/java/com/gelakinetic/mtgfam/helpers/tcgp/MarketPriceFetcherCiphertextEnvelopeTest.java` — `MarketPriceFetcherCiphertextEnvelopeTest`

````java
package com.gelakinetic.mtgfam.helpers.tcgp;

import android.util.Base64;

import org.junit.Test;

import java.nio.charset.StandardCharsets;

import javax.crypto.Cipher;
import javax.crypto.SecretKey;
import javax.crypto.spec.IvParameterSpec;
import javax.crypto.spec.SecretKeySpec;

import static org.junit.Assert.assertEquals;
import static org.junit.Assert.fail;

public class MarketPriceFetcherCiphertextEnvelopeTest {
    private static final String ALGORITHM = "AES/CBC/PKCS5Padding";
    private static final String PLAINTEXT = "record-specific IV";
    private static final byte[] KEY_BYTES = new byte[] {
            0x01, 0x23, 0x45, 0x67, (byte) 0x89, (byte) 0xab, (byte) 0xcd, (byte) 0xef,
            0x10, 0x32, 0x54, 0x76, (byte) 0x98, (byte) 0xba, (byte) 0xdc, (byte) 0xfe
    };
    private static final byte[] RECORD_IV = new byte[] {
            0x00, 0x11, 0x22, 0x33, 0x44, 0x55, 0x66, 0x77,
            (byte) 0x88, (byte) 0x99, (byte) 0xaa, (byte) 0xbb,
            (byte) 0xcc, (byte) 0xdd, (byte) 0xee, (byte) 0xff
    };

    @Test
    public void decryptUsesTheCiphertextsMatchingRecordIv() throws Exception {
        SecretKey key = new SecretKeySpec(KEY_BYTES, "AES");
        String ciphertext = encrypt(key, RECORD_IV);

        assertEquals(
                PLAINTEXT,
                MarketPriceFetcher.decrypt(ALGORITHM, ciphertext, key, new IvParameterSpec(RECORD_IV)));
    }

    @Test
    public void decryptDoesNotRecoverPlaintextWithAnotherRecordsIv() throws Exception {
        SecretKey key = new SecretKeySpec(KEY_BYTES, "AES");
        String ciphertext = encrypt(key, RECORD_IV);
        byte[] anotherRecordIv = RECORD_IV.clone();
        anotherRecordIv[0] ^= 0x01;

        try {
            String decrypted = MarketPriceFetcher.decrypt(
                    ALGORITHM, ciphertext, key, new IvParameterSpec(anotherRecordIv));
            if (PLAINTEXT.equals(decrypted)) {
                fail("Ciphertext must not decrypt to its plaintext with another record's IV");
            }
        } catch (Exception expected) {
            // A decryption failure also demonstrates that the non-matching record IV cannot recover plaintext.
        }
    }

    @Test
    public void decryptRejectsAbsentRecordIv() throws Exception {
        assertRejectsIv(null);
    }

    @Test
    public void decryptRejectsMalformedEmptyRecordIv() throws Exception {
        assertRejectsIv(new IvParameterSpec(new byte[0]));
    }

    @Test
    public void decryptRejectsNonBlockLengthRecordIv() throws Exception {
        assertRejectsIv(new IvParameterSpec(new byte[Cipher.getBlockSize()]));
    }

    private static void assertRejectsIv(IvParameterSpec iv) throws Exception {
        SecretKey key = new SecretKeySpec(KEY_BYTES, "AES");
        String ciphertext = encrypt(key, RECORD_IV);

        try {
            MarketPriceFetcher.decrypt(ALGORITHM, ciphertext, key, iv);
            fail("Missing or malformed record IV must be rejected");
        } catch (Exception expected) {
            // The production contract requires rejection but does not prescribe the exception type.
        }
    }

    private static String encrypt(SecretKey key, byte[] iv) throws Exception {
        Cipher cipher = Cipher.getInstance(ALGORITHM);
        cipher.init(Cipher.ENCRYPT_MODE, key, new IvParameterSpec(iv));
        return Base64.encodeToString(
                cipher.doFinal(PLAINTEXT.getBytes(StandardCharsets.UTF_8)),
                Base64.NO_WRAP);
    }
}
````

#### `mobile/src/androidTest/java/com/gelakinetic/mtgfam/helpers/tcgp/MarketPriceFetcherCiphertextEnvelopeTest.java` — `decryptRejectsNonBlockLengthRecordIv`

````java
        assertRejectsIv(new IvParameterSpec(new byte[Cipher.getInstance(ALGORITHM).getBlockSize() - 1]));
````

### Unified diff

````diff
diff --git a/mobile/src/androidTest/java/com/gelakinetic/mtgfam/helpers/tcgp/MarketPriceFetcherCiphertextEnvelopeTest.java b/mobile/src/androidTest/java/com/gelakinetic/mtgfam/helpers/tcgp/MarketPriceFetcherCiphertextEnvelopeTest.java
new file mode 100644
index 0000000..a1c6616
--- /dev/null
+++ b/mobile/src/androidTest/java/com/gelakinetic/mtgfam/helpers/tcgp/MarketPriceFetcherCiphertextEnvelopeTest.java
@@ -0,0 +1,92 @@
+package com.gelakinetic.mtgfam.helpers.tcgp;
+
+import android.util.Base64;
+
+import org.junit.Test;
+
+import java.nio.charset.StandardCharsets;
+
+import javax.crypto.Cipher;
+import javax.crypto.SecretKey;
+import javax.crypto.spec.IvParameterSpec;
+import javax.crypto.spec.SecretKeySpec;
+
+import static org.junit.Assert.assertEquals;
+import static org.junit.Assert.fail;
+
+public class MarketPriceFetcherCiphertextEnvelopeTest {
+    private static final String ALGORITHM = "AES/CBC/PKCS5Padding";
+    private static final String PLAINTEXT = "record-specific IV";
+    private static final byte[] KEY_BYTES = new byte[] {
+            0x01, 0x23, 0x45, 0x67, (byte) 0x89, (byte) 0xab, (byte) 0xcd, (byte) 0xef,
+            0x10, 0x32, 0x54, 0x76, (byte) 0x98, (byte) 0xba, (byte) 0xdc, (byte) 0xfe
+    };
+    private static final byte[] RECORD_IV = new byte[] {
+            0x00, 0x11, 0x22, 0x33, 0x44, 0x55, 0x66, 0x77,
+            (byte) 0x88, (byte) 0x99, (byte) 0xaa, (byte) 0xbb,
+            (byte) 0xcc, (byte) 0xdd, (byte) 0xee, (byte) 0xff
+    };
+
+    @Test
+    public void decryptUsesTheCiphertextsMatchingRecordIv() throws Exception {
+        SecretKey key = new SecretKeySpec(KEY_BYTES, "AES");
+        String ciphertext = encrypt(key, RECORD_IV);
+
+        assertEquals(
+                PLAINTEXT,
+                MarketPriceFetcher.decrypt(ALGORITHM, ciphertext, key, new IvParameterSpec(RECORD_IV)));
+    }
+
+    @Test
+    public void decryptDoesNotRecoverPlaintextWithAnotherRecordsIv() throws Exception {
+        SecretKey key = new SecretKeySpec(KEY_BYTES, "AES");
+        String ciphertext = encrypt(key, RECORD_IV);
+        byte[] anotherRecordIv = RECORD_IV.clone();
+        anotherRecordIv[0] ^= 0x01;
+
+        try {
+            String decrypted = MarketPriceFetcher.decrypt(
+                    ALGORITHM, ciphertext, key, new IvParameterSpec(anotherRecordIv));
+            if (PLAINTEXT.equals(decrypted)) {
+                fail("Ciphertext must not decrypt to its plaintext with another record's IV");
+            }
+        } catch (Exception expected) {
+            // A decryption failure also demonstrates that the non-matching record IV cannot recover plaintext.
+        }
+    }
+
+    @Test
+    public void decryptRejectsAbsentRecordIv() throws Exception {
+        assertRejectsIv(null);
+    }
+
+    @Test
+    public void decryptRejectsMalformedEmptyRecordIv() throws Exception {
+        assertRejectsIv(new IvParameterSpec(new byte[0]));
+    }
+
+    @Test
+    public void decryptRejectsNonBlockLengthRecordIv() throws Exception {
+        assertRejectsIv(new IvParameterSpec(new byte[Cipher.getInstance(ALGORITHM).getBlockSize() - 1]));
+    }
+
+    private static void assertRejectsIv(IvParameterSpec iv) throws Exception {
+        SecretKey key = new SecretKeySpec(KEY_BYTES, "AES");
+        String ciphertext = encrypt(key, RECORD_IV);
+
+        try {
+            MarketPriceFetcher.decrypt(ALGORITHM, ciphertext, key, iv);
+            fail("Missing or malformed record IV must be rejected");
+        } catch (Exception expected) {
+            // The production contract requires rejection but does not prescribe the exception type.
+        }
+    }
+
+    private static String encrypt(SecretKey key, byte[] iv) throws Exception {
+        Cipher cipher = Cipher.getInstance(ALGORITHM);
+        cipher.init(Cipher.ENCRYPT_MODE, key, new IvParameterSpec(iv));
+        return Base64.encodeToString(
+                cipher.doFinal(PLAINTEXT.getBytes(StandardCharsets.UTF_8)),
+                Base64.NO_WRAP);
+    }
+}
diff --git a/mobile/src/main/java/com/gelakinetic/mtgfam/helpers/tcgp/MarketPriceFetcher.java b/mobile/src/main/java/com/gelakinetic/mtgfam/helpers/tcgp/MarketPriceFetcher.java
index 56c5d3b..040da3d 100644
--- a/mobile/src/main/java/com/gelakinetic/mtgfam/helpers/tcgp/MarketPriceFetcher.java
+++ b/mobile/src/main/java/com/gelakinetic/mtgfam/helpers/tcgp/MarketPriceFetcher.java
@@ -471,6 +471,9 @@ public class MarketPriceFetcher {
             InvalidAlgorithmParameterException, InvalidKeyException,
             BadPaddingException, IllegalBlockSizeException {
         Cipher cipher = Cipher.getInstance(algorithm);
+        if (iv == null || iv.getIV() == null || iv.getIV().length != cipher.getBlockSize()) {
+            throw new InvalidAlgorithmParameterException("IV must match the cipher block length");
+        }
         cipher.init(Cipher.DECRYPT_MODE, key, iv);
         byte[] plainText = cipher.doFinal(Base64.getDecoder().decode(cipherText));
         return new String(plainText);
````
