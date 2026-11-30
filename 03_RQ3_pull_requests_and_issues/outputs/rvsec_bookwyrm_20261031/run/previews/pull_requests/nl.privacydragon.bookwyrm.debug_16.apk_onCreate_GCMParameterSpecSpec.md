<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use random IVs for AES-GCM encryption

**Repository:** `PrivacyDragon/Bookwyrm_Android`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `31920d191439` |
| Solution revision | `c8949e2593` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `8451dae44d84391fa8642b226ef1d3bd38c25d23` |

**Notes before approving** (for you; not part of the pull request):

- compatibility_contract: Review the migration/fallback decoding path for existing stored ciphertext/IV pairs before publication.
- runtime_behavior: The pipeline does not execute Android instrumentation tests or exercise AndroidKeyStore on a device.
- Review persisted-data compatibility using an installation containing pre-change unmarked R.string.q/R.string.pw pairs. The fallback must retain the former IV string-to-bytes recovery and decrypt the ciphertext paired with that value; marked current entries must decode their persisted IV payload and use it only with its paired ciphertext (CLM-004).
- Run the current-format and legacy-format flows on supported Android devices/providers using the AndroidKeyStore AES/GCM/NoPadding key under alias BookWyrm. Confirm provider acceptance of the fresh 12-byte IV, encryption/decryption round trips, and legacy decryption; the JVM test cannot exercise AndroidKeyStore or provider behavior (CLM-002, CLM-003).

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 31920d191439
```

This flag is a publication authorization; build success alone does not approve the finding.

What keeps it review-only after validation:

- compatibility_contract: Review the migration/fallback decoding path for existing stored ciphertext/IV pairs before publication.

---

`StartActivity.onCreate` initializes `GCMParameterSpec` with IV bytes derived from `codeMagic`. RVSec reported that this call’s IV material was not observed to come from a randomized source, which does not provide a fresh random IV for each encryption.

I now generate a fresh 12-byte IV with `SecureRandom`, store its marked Base64 form with the ciphertext, and use that IV for decryption. Data written by this version is not readable by earlier versions of the app.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/nl/privacydragon/bookwyrm/MainActivity.java` — `MainActivity imports`

````java
import java.security.SecureRandom;
````

#### `app/src/main/java/nl/privacydragon/bookwyrm/MainActivity.java` — `MainActivity AES-GCM encryption/persistence path and package-visible GcmIvFormat utility`

````java
public class MainActivity extends AppCompatActivity {

        @Override
        protected void onCreate(Bundle savedInstanceState) {
            super.onCreate(savedInstanceState);
            setContentView(R.layout.activity_main);
            //Check whether there is something stored. Only if there is already something stored, proceed to BookWyrm.
            SharedPreferences sharedPref = MainActivity.this.getSharedPreferences(getString(R.string.server), Context.MODE_PRIVATE);
            String defaultValue = "none";
            String server = sharedPref.getString(getString(R.string.server), defaultValue);
            if (!"none".equals(server)) {
                startActivity(new Intent(MainActivity.this, nl.privacydragon.bookwyrm.StartActivity.class));
            }
        }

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
                //Grab the key and initiate the encryption process stuff. For this, a random fixed IV code is generated.
                Key DragonLikeKey = keyStore.getKey("BookWyrm", null);
                Cipher c = Cipher.getInstance("AES/GCM/NoPadding");
                byte[] iv = GcmIvFormat.newIv();
                c.init(Cipher.ENCRYPT_MODE, DragonLikeKey, new GCMParameterSpec(128, iv));
                //And now do the encryption!
                byte[] passBytes = c.doFinal(pass.getBytes());
                String passUse = Base64.encodeToString(passBytes, Base64.DEFAULT);
                String storedIv = GcmIvFormat.format(iv);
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
    }

final class GcmIvFormat {
    private static final String CURRENT_FORMAT_PREFIX = "GCM1:";
    private static final int GCM_IV_LENGTH_BYTES = 12;

    private GcmIvFormat() {
    }

    static byte[] newIv() {
        byte[] iv = new byte[GCM_IV_LENGTH_BYTES];
        new SecureRandom().nextBytes(iv);
        return iv;
    }

    static String format(byte[] iv) {
        if (iv.length != GCM_IV_LENGTH_BYTES) {
            throw new IllegalArgumentException("AES-GCM IV must be 12 bytes");
        }
        return CURRENT_FORMAT_PREFIX + Base64.encodeToString(iv, Base64.DEFAULT);
    }

    static boolean isCurrentFormat(String storedIv) {
        return storedIv != null && storedIv.startsWith(CURRENT_FORMAT_PREFIX);
    }

    static String extractBase64Payload(String storedIv) {
        if (!isCurrentFormat(storedIv)) {
            throw new IllegalArgumentException("Stored IV is not in the current format");
        }
        return storedIv.substring(CURRENT_FORMAT_PREFIX.length());
    }
}
````

#### `app/src/main/java/nl/privacydragon/bookwyrm/StartActivity.java` — `StartActivity.onCreate`

````java
        //And then initiating the cipher, so it can be used.
        byte[] initializationVector;
        if (GcmIvFormat.isCurrentFormat(codeMagic)) {
            initializationVector = Base64.decode(GcmIvFormat.extractBase64Payload(codeMagic), Base64.DEFAULT);
        } else {
            initializationVector = codeMagic.getBytes();
        }
        try {
            assert c != null;
            c.init(Cipher.DECRYPT_MODE, DragonLikeKey, new GCMParameterSpec(128, initializationVector));
        } catch (InvalidAlgorithmParameterException | InvalidKeyException e) {
            e.printStackTrace();
        }
````

### Unified diff

````diff
diff --git a/app/src/main/java/nl/privacydragon/bookwyrm/MainActivity.java b/app/src/main/java/nl/privacydragon/bookwyrm/MainActivity.java
index c12723d..721b377 100644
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
@@ -89,11 +78,12 @@ public class MainActivity extends AppCompatActivity {
                 //Grab the key and initiate the encryption process stuff. For this, a random fixed IV code is generated.
                 Key DragonLikeKey = keyStore.getKey("BookWyrm", null);
                 Cipher c = Cipher.getInstance("AES/GCM/NoPadding");
-                String magicCode = getRandomString();
-                c.init(Cipher.ENCRYPT_MODE, DragonLikeKey, new GCMParameterSpec(128, magicCode.getBytes()));
+                byte[] iv = GcmIvFormat.newIv();
+                c.init(Cipher.ENCRYPT_MODE, DragonLikeKey, new GCMParameterSpec(128, iv));
                 //And now do the encryption!
                 byte[] passBytes = c.doFinal(pass.getBytes());
                 String passUse = Base64.encodeToString(passBytes, Base64.DEFAULT);
+                String storedIv = GcmIvFormat.format(iv);
                 //And then all the things are stored in the shared preferences.
                 //Therefore, first all the shared preferences objects are loaded.
                 SharedPreferences sharedPref = MainActivity.this.getSharedPreferences(getString(R.string.server), Context.MODE_PRIVATE);
@@ -112,10 +102,42 @@ public class MainActivity extends AppCompatActivity {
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
-    }
\ No newline at end of file
+    }
+
+final class GcmIvFormat {
+    private static final String CURRENT_FORMAT_PREFIX = "GCM1:";
+    private static final int GCM_IV_LENGTH_BYTES = 12;
+
+    private GcmIvFormat() {
+    }
+
+    static byte[] newIv() {
+        byte[] iv = new byte[GCM_IV_LENGTH_BYTES];
+        new SecureRandom().nextBytes(iv);
+        return iv;
+    }
+
+    static String format(byte[] iv) {
+        if (iv.length != GCM_IV_LENGTH_BYTES) {
+            throw new IllegalArgumentException("AES-GCM IV must be 12 bytes");
+        }
+        return CURRENT_FORMAT_PREFIX + Base64.encodeToString(iv, Base64.DEFAULT);
+    }
+
+    static boolean isCurrentFormat(String storedIv) {
+        return storedIv != null && storedIv.startsWith(CURRENT_FORMAT_PREFIX);
+    }
+
+    static String extractBase64Payload(String storedIv) {
+        if (!isCurrentFormat(storedIv)) {
+            throw new IllegalArgumentException("Stored IV is not in the current format");
+        }
+        return storedIv.substring(CURRENT_FORMAT_PREFIX.length());
+    }
+}
\ No newline at end of file
diff --git a/app/src/main/java/nl/privacydragon/bookwyrm/StartActivity.java b/app/src/main/java/nl/privacydragon/bookwyrm/StartActivity.java
index 156b724..6624071 100644
--- a/app/src/main/java/nl/privacydragon/bookwyrm/StartActivity.java
+++ b/app/src/main/java/nl/privacydragon/bookwyrm/StartActivity.java
@@ -161,9 +161,15 @@ public class StartActivity extends AppCompatActivity {
             e.printStackTrace();
         }
         //And then initiating the cipher, so it can be used.
+        byte[] initializationVector;
+        if (GcmIvFormat.isCurrentFormat(codeMagic)) {
+            initializationVector = Base64.decode(GcmIvFormat.extractBase64Payload(codeMagic), Base64.DEFAULT);
+        } else {
+            initializationVector = codeMagic.getBytes();
+        }
         try {
             assert c != null;
-            c.init(Cipher.DECRYPT_MODE, DragonLikeKey, new GCMParameterSpec(128, codeMagic.getBytes()));
+            c.init(Cipher.DECRYPT_MODE, DragonLikeKey, new GCMParameterSpec(128, initializationVector));
         } catch (InvalidAlgorithmParameterException | InvalidKeyException e) {
             e.printStackTrace();
         }
````
