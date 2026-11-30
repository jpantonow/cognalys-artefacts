<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use SecureRandom for stored AES-GCM IVs

**Repository:** `PrivacyDragon/Bookwyrm_Android`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `84d27d2c74e7` |
| Solution revision | `d90e460036` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `bf52cf6eafa3099bb3dd118635ae5b9dbccb1c90` |

**Notes before approving** (for you; not part of the pull request):

- Maintainer decision: Define the operational provenance evidence accepted by GCMParameterSpecSpec's randomized[src] predicate and confirm whether a 12-byte array filled directly by SecureRandom.nextBytes satisfies it.
- `REJECTS_CALLER_SUPPLIED_VALUE`: the patch makes the method reject values its callers may already pass -- a user setting, a stored record or a protocol field -- so existing users stop working: iv: if (iv.length != 12) -> throw new IllegalArgumentException(                              ); | storedIv: if (storedIv.length() != 29) -> throw new IllegalArgumentException(                                             . Keep accepting the values existing callers supply (for example keep the old value working for stored data while new data uses a compliant one), or decide that no client-only fix is safe.
- Before publication, confirm that the runtime monitor recognizes bytes filled directly by java.security.SecureRandom at the reported GCMParameterSpec constructor as satisfying randomized[src]; the adjudicated rule does not define that acceptance criterion (CLM-001, CLM-004, CLM-008).
- Run Android/AndroidKeyStore integration validation outside the unit-test source set: encrypt and decrypt a newly written value, then decrypt ciphertext and IV values persisted by the pre-change writer. The available established unit-test root cannot exercise the AndroidKeyStore lifecycle (CLM-005, CLM-006, CLM-007).
- Validate outside this pipeline that repeated LogIn encryptions with the persistent BookWyrm key alias use distinct IV byte arrays and remain decryptable through StartActivity (CLM-007, CLM-009).

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 84d27d2c74e7
```

This flag is a publication authorization; build success alone does not approve the finding.

What keeps it review-only after validation:

- cause_unconfirmed: A reviewer must first resolve the predicate's accepted provenance evidence before publication can be evaluated.
- cause_unconfirmed: The change itself cannot be selected safely while the governing predicate remains semantically unresolved.

---

In `MainActivity.LogIn`, AES-GCM IV material now comes directly from `SecureRandom` instead of a string generator backed by `Random`. RVSec reported that the `GCMParameterSpec` call's IV material was not observed to come from a randomized source; the previous path did not directly provide randomized IV bytes.

I removed the string generator, store the generated 12-byte IV as tagged hexadecimal, and decode it in `StartActivity` before decryption. The decoder retains the legacy untagged `getBytes()` behavior for existing stored values. Data written by this version is not readable by earlier versions of the app.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/nl/privacydragon/bookwyrm/MainActivity.java` — `SecureRandom import`

````java
import java.security.SecureRandom;
````

#### `app/src/main/java/nl/privacydragon/bookwyrm/MainActivity.java` — `getRandomString`

````java
// Deleted: getRandomString
````

#### `app/src/main/java/nl/privacydragon/bookwyrm/MainActivity.java` — `LogIn and stored-GCM-IV helpers`

````java
        public void LogIn(View view) throws IllegalBlockSizeException, BadPaddingException, KeyStoreException, CertificateException, IOException, NoSuchAlgorithmException, NoSuchProviderException, InvalidAlgorithmParameterException, UnrecoverableKeyException, NoSuchPaddingException, InvalidKeyException {
            //Declaring some things needed. Getting the user input.
            EditText serverInput = (EditText) findViewById(R.id.Instance);
            String server = String.valueOf(serverInput.getText());
            EditText passInput = (EditText) findViewById(R.id.Password);
            String pass = String.valueOf(passInput.getText());
            EditText nameInput = (EditText) findViewById(R.id.Username);
            String name = String.valueOf(nameInput.getText());
            //All fields are required, so if one of them is empty, the user should see a warning.
            if (server.isEmpty() || pass.isEmpty() || name.isEmpty()) {
                TextView ErrorMessage = (TextView) findViewById(R.id.textView5);
                ErrorMessage.setTextColor(Color.YELLOW);
                ErrorMessage.setText("ERROR: All fields are required!");
            } else {
                //Likely this will be the first time the program is run. So create a new key thing in the android key store happening.
                KeyStore keyStore = KeyStore.getInstance("AndroidKeyStore");
                keyStore.load(null);
                if (!keyStore.containsAlias("BookWyrm")) { //Actually, the new key is made here, if it does not exist already.
                    KeyGenerator keyGenerator = KeyGenerator.getInstance(KeyProperties.KEY_ALGORITHM_AES, "AndroidKeyStore");
                    keyGenerator.init(
                            new KeyGenParameterSpec.Builder("BookWyrm",
                                    KeyProperties.PURPOSE_ENCRYPT | KeyProperties.PURPOSE_DECRYPT)
                                    .setBlockModes(KeyProperties.BLOCK_MODE_GCM).setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE)
                                    .setRandomizedEncryptionRequired(false)
                                    .build());
                    keyGenerator.generateKey();
                }
                //Grab the key and initiate the encryption process stuff with a freshly generated GCM IV.
                Key DragonLikeKey = keyStore.getKey("BookWyrm", null);
                Cipher c = Cipher.getInstance("AES/GCM/NoPadding");
                byte[] iv = new byte[12];
                new SecureRandom().nextBytes(iv);
                c.init(Cipher.ENCRYPT_MODE, DragonLikeKey, new GCMParameterSpec(128, iv));
                String storedIv = encodeStoredGcmIv(iv);
                //And now do the encryption!
                byte[] passBytes = c.doFinal(pass.getBytes());
                String passUse = Base64.encodeToString(passBytes, Base64.DEFAULT);
                //And then all the things are stored in the shared preferences.
                //Therefore, first all the shared preferences objects are loaded.
                SharedPreferences sharedPref = MainActivity.this.getSharedPreferences(getString(R.string.server), Context.MODE_PRIVATE);
                SharedPreferences sharedPrefName = MainActivity.this.getSharedPreferences(getString(R.string.name), Context.MODE_PRIVATE);
                SharedPreferences sharedPrefPass = MainActivity.this.getSharedPreferences(getString(R.string.pw), Context.MODE_PRIVATE);
                SharedPreferences sharedPrefMagic = MainActivity.this.getSharedPreferences(getString(R.string.q), Context.MODE_PRIVATE);
                //Then the 'edit' stuff are made for them.
                SharedPreferences.Editor editorName = sharedPrefName.edit();
                SharedPreferences.Editor editorPass = sharedPrefPass.edit();
                SharedPreferences.Editor editorMagic = sharedPrefMagic.edit();
                SharedPreferences.Editor editor = sharedPref.edit();
                //And finally, the values are written to them.
                editor.putString(getString(R.string.server), server);
                editor.apply();
                editorName.putString(getString(R.string.name), name);
                editorName.apply();
                editorPass.putString(getString(R.string.pw), passUse);
                editorPass.apply();
                editorMagic.putString(getString(R.string.q), storedIv);
                editorMagic.apply();
                //Once all that has been done, Bookwyrm can be opened and such!
                startActivity(new Intent(MainActivity.this, nl.privacydragon.bookwyrm.StartActivity.class));
            }
        }

        static String encodeStoredGcmIv(byte[] iv) {
            if (iv.length != 12) {
                throw new IllegalArgumentException("GCM IV must contain 12 bytes");
            }
            StringBuilder encodedIv = new StringBuilder("gcm1:");
            for (byte value : iv) {
                encodedIv.append(Character.forDigit((value >>> 4) & 0x0f, 16));
                encodedIv.append(Character.forDigit(value & 0x0f, 16));
            }
            return encodedIv.toString();
        }

        static byte[] decodeStoredGcmIv(String storedIv) {
            if (!storedIv.startsWith("gcm1:")) {
                return storedIv.getBytes();
            }
            if (storedIv.length() != 29) {
                throw new IllegalArgumentException("Stored GCM IV must contain 12 hexadecimal bytes");
            }
            byte[] iv = new byte[12];
            for (int i = 0; i < iv.length; i++) {
                int high = Character.digit(storedIv.charAt(5 + (i * 2)), 16);
                int low = Character.digit(storedIv.charAt(6 + (i * 2)), 16);
                if (high < 0 || low < 0) {
                    throw new IllegalArgumentException("Stored GCM IV must contain hexadecimal bytes");
                }
                iv[i] = (byte) ((high << 4) | low);
            }
            return iv;
        }
````

#### `app/src/main/java/nl/privacydragon/bookwyrm/StartActivity.java` — `StartActivity decryption path`

````java
            c.init(Cipher.DECRYPT_MODE, DragonLikeKey, new GCMParameterSpec(128, MainActivity.decodeStoredGcmIv(codeMagic)));
````

### Unified diff

````diff
diff --git a/app/src/main/java/nl/privacydragon/bookwyrm/MainActivity.java b/app/src/main/java/nl/privacydragon/bookwyrm/MainActivity.java
index c12723d..d819290 100644
--- a/app/src/main/java/nl/privacydragon/bookwyrm/MainActivity.java
+++ b/app/src/main/java/nl/privacydragon/bookwyrm/MainActivity.java
@@ -24,7 +24,7 @@ import java.security.NoSuchAlgorithmException;
 import java.security.NoSuchProviderException;
 import java.security.UnrecoverableKeyException;
 import java.security.cert.CertificateException;
-import java.util.Random;
+import java.security.SecureRandom;
 
 import javax.crypto.BadPaddingException;
 import javax.crypto.Cipher;
@@ -48,17 +48,6 @@ public class MainActivity extends AppCompatActivity {
             }
         }
 
-        private static String getRandomString() //I just copied this from internet. Yes, I am lazy :). (https://stackoverflow.com/questions/12116092/android-random-string-generator#answer-12116194)
-        {
-            String ALLOWED_CHARACTERS ="0123456789qwertyuiopasdfghjklzxcvbnm!@#$%^&*()_+=][{}";
-            final Random random=new Random();
-            final StringBuilder sb=new StringBuilder(12);
-            for(int i = 0; i< 12; ++i) {
-                sb.append(ALLOWED_CHARACTERS.charAt(random.nextInt(ALLOWED_CHARACTERS.length())));
-            }
-            return sb.toString();
-        }
-
         public void LogIn(View view) throws IllegalBlockSizeException, BadPaddingException, KeyStoreException, CertificateException, IOException, NoSuchAlgorithmException, NoSuchProviderException, InvalidAlgorithmParameterException, UnrecoverableKeyException, NoSuchPaddingException, InvalidKeyException {
             //Declaring some things needed. Getting the user input.
             EditText serverInput = (EditText) findViewById(R.id.Instance);
@@ -86,11 +75,13 @@ public class MainActivity extends AppCompatActivity {
                                     .build());
                     keyGenerator.generateKey();
                 }
-                //Grab the key and initiate the encryption process stuff. For this, a random fixed IV code is generated.
+                //Grab the key and initiate the encryption process stuff with a freshly generated GCM IV.
                 Key DragonLikeKey = keyStore.getKey("BookWyrm", null);
                 Cipher c = Cipher.getInstance("AES/GCM/NoPadding");
-                String magicCode = getRandomString();
-                c.init(Cipher.ENCRYPT_MODE, DragonLikeKey, new GCMParameterSpec(128, magicCode.getBytes()));
+                byte[] iv = new byte[12];
+                new SecureRandom().nextBytes(iv);
+                c.init(Cipher.ENCRYPT_MODE, DragonLikeKey, new GCMParameterSpec(128, iv));
+                String storedIv = encodeStoredGcmIv(iv);
                 //And now do the encryption!
                 byte[] passBytes = c.doFinal(pass.getBytes());
                 String passUse = Base64.encodeToString(passBytes, Base64.DEFAULT);
@@ -112,10 +103,41 @@ public class MainActivity extends AppCompatActivity {
                 editorName.apply();
                 editorPass.putString(getString(R.string.pw), passUse);
                 editorPass.apply();
-                editorMagic.putString(getString(R.string.q), magicCode);
+                editorMagic.putString(getString(R.string.q), storedIv);
                 editorMagic.apply();
                 //Once all that has been done, Bookwyrm can be opened and such!
                 startActivity(new Intent(MainActivity.this, nl.privacydragon.bookwyrm.StartActivity.class));
             }
         }
+
+        static String encodeStoredGcmIv(byte[] iv) {
+            if (iv.length != 12) {
+                throw new IllegalArgumentException("GCM IV must contain 12 bytes");
+            }
+            StringBuilder encodedIv = new StringBuilder("gcm1:");
+            for (byte value : iv) {
+                encodedIv.append(Character.forDigit((value >>> 4) & 0x0f, 16));
+                encodedIv.append(Character.forDigit(value & 0x0f, 16));
+            }
+            return encodedIv.toString();
+        }
+
+        static byte[] decodeStoredGcmIv(String storedIv) {
+            if (!storedIv.startsWith("gcm1:")) {
+                return storedIv.getBytes();
+            }
+            if (storedIv.length() != 29) {
+                throw new IllegalArgumentException("Stored GCM IV must contain 12 hexadecimal bytes");
+            }
+            byte[] iv = new byte[12];
+            for (int i = 0; i < iv.length; i++) {
+                int high = Character.digit(storedIv.charAt(5 + (i * 2)), 16);
+                int low = Character.digit(storedIv.charAt(6 + (i * 2)), 16);
+                if (high < 0 || low < 0) {
+                    throw new IllegalArgumentException("Stored GCM IV must contain hexadecimal bytes");
+                }
+                iv[i] = (byte) ((high << 4) | low);
+            }
+            return iv;
+        }
     }
\ No newline at end of file
diff --git a/app/src/main/java/nl/privacydragon/bookwyrm/StartActivity.java b/app/src/main/java/nl/privacydragon/bookwyrm/StartActivity.java
index 156b724..926420a 100644
--- a/app/src/main/java/nl/privacydragon/bookwyrm/StartActivity.java
+++ b/app/src/main/java/nl/privacydragon/bookwyrm/StartActivity.java
@@ -163,7 +163,7 @@ public class StartActivity extends AppCompatActivity {
         //And then initiating the cipher, so it can be used.
         try {
             assert c != null;
-            c.init(Cipher.DECRYPT_MODE, DragonLikeKey, new GCMParameterSpec(128, codeMagic.getBytes()));
+            c.init(Cipher.DECRYPT_MODE, DragonLikeKey, new GCMParameterSpec(128, MainActivity.decodeStoredGcmIv(codeMagic)));
         } catch (InvalidAlgorithmParameterException | InvalidKeyException e) {
             e.printStackTrace();
         }
````
