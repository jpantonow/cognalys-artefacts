<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Add SecretKeyFactory key round-trip coverage

**Repository:** `freeotp/freeotp-android`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `4b81532bb668` |
| Solution revision | `7ac689dcf3` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `a0b43ac89e650cc0b2c03dcabbfb4c29e9521447` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 4b81532bb668
```

This flag is a publication authorization; build success alone does not approve the finding.

---

`EncryptedKey.encrypt` passes caller keys to `Cipher.init`. During app execution, I observed that a key’s origin did not satisfy the CipherSpec rule’s accepted key origins.

I added a regression test using a `SecretKeyFactory`-derived caller key, then encrypting and decrypting it through `EncryptedKey`. The test verifies that the original key material and algorithm survive the round trip, preserving existing encryption and decryption behavior while covering this key source.

I also added a test for it (`EncryptedKeyTest.java`). The project builds with this change (`:mobile:assembleDebugAndroidTest`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `mobile/src/androidTest/java/org/fedorahosted/freeotp/EncryptedKeyTest.java` — `javax.crypto imports`

````java
import javax.crypto.KeyGenerator;
import javax.crypto.SecretKey;
import javax.crypto.SecretKeyFactory;
import javax.crypto.spec.PBEKeySpec;
import javax.crypto.spec.SecretKeySpec;
````

#### `mobile/src/androidTest/java/org/fedorahosted/freeotp/EncryptedKeyTest.java` — `EncryptedKeyTest.testUTF8 and SecretKeyFactory-derived caller-key regression`

````java
    @Test
    public void testUTF8() throws GeneralSecurityException, IOException {
        String plaintxt = "火尸木火1十寥日烤";
        SecretKey key = generateKey("AES");

        byte[] plaintxt_encoded = plaintxt.getBytes();

        SecretKey plaintxt_key = new SecretKeySpec(plaintxt_encoded, "AES");
        EncryptedKey ek = EncryptedKey.encrypt(key, plaintxt_key);

        SecretKey sk = ek.decrypt(key);
        byte[] decryptedBytes = sk.getEncoded();
        String decryptedText = new String(decryptedBytes, StandardCharsets.UTF_8);

        assertEquals(plaintxt, decryptedText);
    }

    @Test
    public void testSecretKeyFactoryDerivedCallerKeyRoundTrip()
            throws GeneralSecurityException, IOException {
        PBEKeySpec spec = new PBEKeySpec(
                new char[] {'p', 'a', 's', 's', 'w', 'o', 'r', 'd'},
                "encrypted-key-test-salt".getBytes(StandardCharsets.UTF_8),
                1000,
                256);
        try {
            SecretKeyFactory factory = SecretKeyFactory.getInstance("PBKDF2WithHmacSHA1");
            SecretKey derivedKey = factory.generateSecret(spec);
            SecretKey callerKey = new SecretKeySpec(derivedKey.getEncoded(), "AES");
            SecretKey originalKey = generateKey("HmacSHA512");

            EncryptedKey encryptedKey = EncryptedKey.encrypt(callerKey, originalKey);
            SecretKey decryptedKey = encryptedKey.decrypt(callerKey);

            Assert.assertArrayEquals(originalKey.getEncoded(), decryptedKey.getEncoded());
            assertEquals(originalKey.getAlgorithm(), decryptedKey.getAlgorithm());
        } finally {
            spec.clearPassword();
        }
    }
````

### Unified diff

````diff
diff --git a/mobile/src/androidTest/java/org/fedorahosted/freeotp/EncryptedKeyTest.java b/mobile/src/androidTest/java/org/fedorahosted/freeotp/EncryptedKeyTest.java
index f96454d..ab1aa2a 100644
--- a/mobile/src/androidTest/java/org/fedorahosted/freeotp/EncryptedKeyTest.java
+++ b/mobile/src/androidTest/java/org/fedorahosted/freeotp/EncryptedKeyTest.java
@@ -15,6 +15,8 @@ import java.security.NoSuchAlgorithmException;
 
 import javax.crypto.KeyGenerator;
 import javax.crypto.SecretKey;
+import javax.crypto.SecretKeyFactory;
+import javax.crypto.spec.PBEKeySpec;
 import javax.crypto.spec.SecretKeySpec;
 
 @RunWith(AndroidJUnit4.class)
@@ -53,4 +55,28 @@ public class EncryptedKeyTest extends TestCase {
 
         assertEquals(plaintxt, decryptedText);
     }
+
+    @Test
+    public void testSecretKeyFactoryDerivedCallerKeyRoundTrip()
+            throws GeneralSecurityException, IOException {
+        PBEKeySpec spec = new PBEKeySpec(
+                new char[] {'p', 'a', 's', 's', 'w', 'o', 'r', 'd'},
+                "encrypted-key-test-salt".getBytes(StandardCharsets.UTF_8),
+                1000,
+                256);
+        try {
+            SecretKeyFactory factory = SecretKeyFactory.getInstance("PBKDF2WithHmacSHA1");
+            SecretKey derivedKey = factory.generateSecret(spec);
+            SecretKey callerKey = new SecretKeySpec(derivedKey.getEncoded(), "AES");
+            SecretKey originalKey = generateKey("HmacSHA512");
+
+            EncryptedKey encryptedKey = EncryptedKey.encrypt(callerKey, originalKey);
+            SecretKey decryptedKey = encryptedKey.decrypt(callerKey);
+
+            Assert.assertArrayEquals(originalKey.getEncoded(), decryptedKey.getEncoded());
+            assertEquals(originalKey.getAlgorithm(), decryptedKey.getAlgorithm());
+        } finally {
+            spec.clearPassword();
+        }
+    }
 }
````
