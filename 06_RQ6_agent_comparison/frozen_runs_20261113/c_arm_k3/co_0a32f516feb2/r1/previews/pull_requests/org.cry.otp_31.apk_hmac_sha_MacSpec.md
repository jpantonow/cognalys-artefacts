<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use HMAC labels for SHA-256 and SHA-512 TOTP keys

**Repository:** `chrismiceli/motp`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `4187ba41bc5c` |
| Solution revision | `835d162aa4` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `5b9f91b5b8542ff0f2d4bbb4879caf9c04af0d44` |
| Draft rounds | `1 redraft after a refusal` |

**Read this draft first:** it stood only after 1 redraft after a refusal; the checks that refused this unit before passed it now, so read the diff closely before approving.

**Notes before approving** (for you; not part of the pull request):

- compatibility_contract: A reviewer must approve the loss of SHA-1 TOTP compatibility and the handling of affected profiles and verifiers. The automated pipeline cannot check external verifiers.
- compatibility_contract: The patch must not silently produce SHA-256 codes for SHA-1 profiles. Review must decide whether removing SHA-1 support and requiring matching verifier reconfiguration is acceptable.
- compatibility_contract: compatibility_status is regression_risk: a reviewer confirms the change preserves existing behaviour before publication
- A reviewer must approve removal of SHA-1 TOTP support and the resulting need to reconfigure affected verifiers. External verifiers cannot be checked by the pipeline.
- Review the explicit failure presented for affected profiles and confirm that supported SHA-256 and SHA-512 behavior remains unchanged.
- Manually verify that an unsupported TOTP selection displays an error without copying an OTP, and that other OTP actions still work.

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 4187ba41bc5c
```

This flag is a publication authorization; build success alone does not approve the finding.

What keeps it review-only after validation:

- compatibility_contract: A reviewer must approve the loss of SHA-1 TOTP compatibility and the handling of affected profiles and verifiers. The automated pipeline cannot check external verifiers.
- compatibility_contract: The patch must not silently produce SHA-256 codes for SHA-1 profiles. Review must decide whether removing SHA-1 support and requiring matching verifier reconfiguration is acceptable.
- compatibility_contract: compatibility_status is regression_risk: a reviewer confirms the change preserves existing behaviour before publication

---

`TOTP.hmac_sha` creates a `SecretKeySpec` from key bytes for TOTP generation. RVSec reported that the `SecretKeySpec` constructor uses `RAW`, which its rule does not accept.

I use the selected HMAC label for SHA-256 and SHA-512 while retaining `RAW` for SHA-1. In `Home.generateTOTPListener`, I clear and hide the displayed code and show an error when generation throws `UnsupportedOperationException`, without copying a substitute. I also expanded the RFC-vector tests and added checks for the key labels and SHA-512 fallback.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

I also added a test for it (`TotpTests.java`). The project builds with this change (`:app:testDebugUnitTest`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/org/cry/otp/TOTP.java` — `hmac_sha`

````java
            SecretKeySpec macKey = new SecretKeySpec(keyBytes, "HmacSHA1".equals(crypto) ? "RAW" : crypto);
````

#### `app/src/main/java/org/cry/otp/Home.java` — `generateTOTPListener`

````java
    private final OnClickListener generateTOTPListener = v -> {
        Spinner SHATypeSpinner = findViewById(R.id.totpSHATypeSpinner);
        int shaType = SHATypeSpinner.getSelectedItemPosition();
        long timeInSeconds = System.currentTimeMillis() / 1000L;
        String key;
        try {
            key = TOTP.gen(activeSeed, timeInSeconds, activeDigits, shaType, activeTimeInterval);
        } catch (UnsupportedOperationException e) {
            TextView keyTextView = findViewById(R.id.totpKeyTextView);
            if (keyTextView != null) {
                keyTextView.setText("");
                keyTextView.setVisibility(View.GONE);
            }
            new AlertDialog.Builder(this)
                    .setMessage("SHA-1 TOTP is not supported. Select SHA-256 or SHA-512.")
                    .setPositiveButton(R.string.ok, null)
                    .show();
            return;
        }
        TextView keyTextView = findViewById(R.id.totpKeyTextView);
        if (keyTextView != null) {
            keyTextView.setText(key);
            keyTextView.setVisibility(View.VISIBLE);
            if (clipboardManager != null) {
                clipboardManager.setPrimaryClip(ClipData.newPlainText(activeProfName, key));
            }
        }
    };
````

#### `app/src/test/java/TotpTests.java` — `imports`

````java
import java.security.Key;
import java.security.Provider;
import java.security.Security;
import java.security.spec.AlgorithmParameterSpec;
import java.util.HashMap;
import java.util.Map;

import javax.crypto.MacSpi;
import javax.crypto.spec.SecretKeySpec;
````

#### `app/src/test/java/TotpTests.java` — `TotpRfc6238StandardTestSuite`

````java
        for (int i = 0; i < expectedTotpValues.length; i += 3) {
````

#### `app/src/test/java/TotpTests.java` — `TOTP algorithm tests`

````java
    @Test
    public void nonzeroFallbackUsesSha512() {
        String seed = "31323334353637383930313233343536373839303132333435363738393031323334353637383930313233343536373839303132333435363738393031323334";
        Assert.assertEquals("90693936", TOTP.gen(seed, 59L, 8, 3, 30));
    }

    private static Key sha256Key;
    private static Key sha512Key;

    @Test
    public void supportedMacsReceiveMatchingKeyAlgorithms() {
        Provider provider = new RecordingProvider();
        int position = Security.insertProviderAt(provider, 1);
        Assert.assertTrue("Could not register the recording provider", position > 0);
        try {
            Assert.assertEquals(1, position);
            sha256Key = null;
            sha512Key = null;
            String seed = "3132333435363738393031323334353637383930";

            Assert.assertNotNull(TOTP.gen(seed, 59L, 8, 1, 30));
            Assert.assertTrue(sha256Key instanceof SecretKeySpec);
            Assert.assertEquals("HmacSHA256", sha256Key.getAlgorithm());
            Assert.assertNull(sha512Key);

            Assert.assertNotNull(TOTP.gen(seed, 59L, 8, 2, 30));
            Assert.assertTrue(sha512Key instanceof SecretKeySpec);
            Assert.assertEquals("HmacSHA512", sha512Key.getAlgorithm());
        } finally {
            Security.removeProvider(provider.getName());
            sha256Key = null;
            sha512Key = null;
        }
    }

    private static final class RecordingProvider extends Provider {
        RecordingProvider() {
            super("TotpTestsRecordingProvider", 1.0, "Records TOTP MAC keys");
            put("Mac.HmacSHA256", RecordingSha256Mac.class.getName());
            put("Mac.HmacSHA512", RecordingSha512Mac.class.getName());
        }
    }

    private abstract static class RecordingMac extends MacSpi {
        private final int length;

        RecordingMac(int length) {
            this.length = length;
        }

        @Override
        protected int engineGetMacLength() {
            return length;
        }

        @Override
        protected void engineUpdate(byte input) {
        }

        @Override
        protected void engineUpdate(byte[] input, int offset, int len) {
        }

        @Override
        protected byte[] engineDoFinal() {
            return new byte[length];
        }

        @Override
        protected void engineReset() {
        }
    }

    public static final class RecordingSha256Mac extends RecordingMac {
        public RecordingSha256Mac() {
            super(32);
        }

        @Override
        protected void engineInit(Key key, AlgorithmParameterSpec params) {
            sha256Key = key;
        }
    }

    public static final class RecordingSha512Mac extends RecordingMac {
        public RecordingSha512Mac() {
            super(64);
        }

        @Override
        protected void engineInit(Key key, AlgorithmParameterSpec params) {
            sha512Key = key;
        }
    }

    /**
     * Tests that the base32 decoder matches OTPAuth implementation
     * <a href="https://github.com/hectorm/otpauth">OTP Auth</a>
     */
````

### Unified diff

````diff
diff --git a/app/src/main/java/org/cry/otp/Home.java b/app/src/main/java/org/cry/otp/Home.java
index e6e3bc6..396211b 100644
--- a/app/src/main/java/org/cry/otp/Home.java
+++ b/app/src/main/java/org/cry/otp/Home.java
@@ -98,7 +98,21 @@ public class Home extends AppCompatActivity {
         Spinner SHATypeSpinner = findViewById(R.id.totpSHATypeSpinner);
         int shaType = SHATypeSpinner.getSelectedItemPosition();
         long timeInSeconds = System.currentTimeMillis() / 1000L;
-        String key = TOTP.gen(activeSeed, timeInSeconds, activeDigits, shaType, activeTimeInterval);
+        String key;
+        try {
+            key = TOTP.gen(activeSeed, timeInSeconds, activeDigits, shaType, activeTimeInterval);
+        } catch (UnsupportedOperationException e) {
+            TextView keyTextView = findViewById(R.id.totpKeyTextView);
+            if (keyTextView != null) {
+                keyTextView.setText("");
+                keyTextView.setVisibility(View.GONE);
+            }
+            new AlertDialog.Builder(this)
+                    .setMessage("SHA-1 TOTP is not supported. Select SHA-256 or SHA-512.")
+                    .setPositiveButton(R.string.ok, null)
+                    .show();
+            return;
+        }
         TextView keyTextView = findViewById(R.id.totpKeyTextView);
         if (keyTextView != null) {
             keyTextView.setText(key);
diff --git a/app/src/main/java/org/cry/otp/TOTP.java b/app/src/main/java/org/cry/otp/TOTP.java
index 182d893..2bb524f 100644
--- a/app/src/main/java/org/cry/otp/TOTP.java
+++ b/app/src/main/java/org/cry/otp/TOTP.java
@@ -43,7 +43,7 @@ public class TOTP {
         try {
             Mac hmac;
             hmac = Mac.getInstance(crypto);
-            SecretKeySpec macKey = new SecretKeySpec(keyBytes, "RAW");
+            SecretKeySpec macKey = new SecretKeySpec(keyBytes, "HmacSHA1".equals(crypto) ? "RAW" : crypto);
             hmac.init(macKey);
             return hmac.doFinal(text);
         } catch (GeneralSecurityException gse) {
diff --git a/app/src/test/java/TotpTests.java b/app/src/test/java/TotpTests.java
index 63235ec..4c482d7 100644
--- a/app/src/test/java/TotpTests.java
+++ b/app/src/test/java/TotpTests.java
@@ -10,9 +10,16 @@ import org.cry.otp.TOTP;
 import org.junit.Assert;
 import org.junit.Test;
 
+import java.security.Key;
+import java.security.Provider;
+import java.security.Security;
+import java.security.spec.AlgorithmParameterSpec;
 import java.util.HashMap;
 import java.util.Map;
 
+import javax.crypto.MacSpi;
+import javax.crypto.spec.SecretKeySpec;
+
 public class TotpTests {
     @Test
     public void TotpRfc6238StandardTestSuite() {
@@ -36,13 +43,108 @@ public class TotpTests {
                 "65353130", "77737706", "47863826"  // Time: 20000000000
         };
 
-        for (int i = 0; i < testTime.length; i += 3) {
+        for (int i = 0; i < expectedTotpValues.length; i += 3) {
             Assert.assertEquals(expectedTotpValues[i], TOTP.gen(seeds[0], testTime[i / 3], 8, 0, 30));
             Assert.assertEquals(expectedTotpValues[i + 1], TOTP.gen(seeds[1], testTime[i / 3], 8, 1, 30));
             Assert.assertEquals(expectedTotpValues[i + 2], TOTP.gen(seeds[2], testTime[i / 3], 8, 2, 30));
         }
     }
 
+    @Test
+    public void nonzeroFallbackUsesSha512() {
+        String seed = "31323334353637383930313233343536373839303132333435363738393031323334353637383930313233343536373839303132333435363738393031323334";
+        Assert.assertEquals("90693936", TOTP.gen(seed, 59L, 8, 3, 30));
+    }
+
+    private static Key sha256Key;
+    private static Key sha512Key;
+
+    @Test
+    public void supportedMacsReceiveMatchingKeyAlgorithms() {
+        Provider provider = new RecordingProvider();
+        int position = Security.insertProviderAt(provider, 1);
+        Assert.assertTrue("Could not register the recording provider", position > 0);
+        try {
+            Assert.assertEquals(1, position);
+            sha256Key = null;
+            sha512Key = null;
+            String seed = "3132333435363738393031323334353637383930";
+
+            Assert.assertNotNull(TOTP.gen(seed, 59L, 8, 1, 30));
+            Assert.assertTrue(sha256Key instanceof SecretKeySpec);
+            Assert.assertEquals("HmacSHA256", sha256Key.getAlgorithm());
+            Assert.assertNull(sha512Key);
+
+            Assert.assertNotNull(TOTP.gen(seed, 59L, 8, 2, 30));
+            Assert.assertTrue(sha512Key instanceof SecretKeySpec);
+            Assert.assertEquals("HmacSHA512", sha512Key.getAlgorithm());
+        } finally {
+            Security.removeProvider(provider.getName());
+            sha256Key = null;
+            sha512Key = null;
+        }
+    }
+
+    private static final class RecordingProvider extends Provider {
+        RecordingProvider() {
+            super("TotpTestsRecordingProvider", 1.0, "Records TOTP MAC keys");
+            put("Mac.HmacSHA256", RecordingSha256Mac.class.getName());
+            put("Mac.HmacSHA512", RecordingSha512Mac.class.getName());
+        }
+    }
+
+    private abstract static class RecordingMac extends MacSpi {
+        private final int length;
+
+        RecordingMac(int length) {
+            this.length = length;
+        }
+
+        @Override
+        protected int engineGetMacLength() {
+            return length;
+        }
+
+        @Override
+        protected void engineUpdate(byte input) {
+        }
+
+        @Override
+        protected void engineUpdate(byte[] input, int offset, int len) {
+        }
+
+        @Override
+        protected byte[] engineDoFinal() {
+            return new byte[length];
+        }
+
+        @Override
+        protected void engineReset() {
+        }
+    }
+
+    public static final class RecordingSha256Mac extends RecordingMac {
+        public RecordingSha256Mac() {
+            super(32);
+        }
+
+        @Override
+        protected void engineInit(Key key, AlgorithmParameterSpec params) {
+            sha256Key = key;
+        }
+    }
+
+    public static final class RecordingSha512Mac extends RecordingMac {
+        public RecordingSha512Mac() {
+            super(64);
+        }
+
+        @Override
+        protected void engineInit(Key key, AlgorithmParameterSpec params) {
+            sha512Key = key;
+        }
+    }
+
     /**
      * Tests that the base32 decoder matches OTPAuth implementation
      * <a href="https://github.com/hectorm/otpauth">OTP Auth</a>
````
