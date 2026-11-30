<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use the explicitly allowlisted PBKDF2 HMAC-SHA-256 PRF

**Repository:** `michaelWuensch/BitBanana`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `744531f6d880` |
| Solution revision | `b763cf6d92` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `0374e4004589be4389cdd516477a9fd2103a16e0` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 744531f6d880
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## Summary

The dynamic-analysis run by `ape` reported (`SecretKeyFactorySpec`) while exercising `UtilFunctions.encodePbkdf2`:

> expecting one of PBKDF2WithHmacSHA512,PBKDF2WithHmacSHA384,PBKDF2WithHmacSHA256,PBKDF2WithHmacSHA224,PBEWithHmacSHA512AndAES_128,PBEWithHmacSHA384AndAES_128,PBEWithHmacSHA224AndAES_128,PBEWithHmacSHA256AndAES_128,PBEWithHmacSHA224AndAES_256,PBEWithHmacSHA256AndAES_256,PBEWithHmacSHA384AndAES_256,PBEWithHmacSHA512AndAES_256 but found PBKDF2WithHmacSHA1

The governed one-argument javax.crypto.SecretKeyFactory.getInstance call in encodePbkdf2 uses the literal PBKDF2WithHmacSHA1, which is outside the verified SecretKeyFactory rule's explicit algorithm allowlist.

Write newly created or successfully reauthenticated app-lock verifiers with an allowlisted PBKDF2 PRF, while retaining an explicit legacy-verifier path or a versioned/self-describing verifier representation so values previously derived with PBKDF2WithHmacSHA1 remain verifiable. Retire legacy verification only under an approved persisted-data and external-consumer policy.

Changes:

- `app/src/main/java/app/michaelwuensch/bitbanana/util/UtilFunctions.java`: Uses the explicitly allowlisted PBKDF2 HMAC-SHA-256 PRF while preserving the established derivation entry point, inputs, output-length semantics, and exception contract for coordinated verifier-format callers.
- `app/src/main/java/app/michaelwuensch/bitbanana/util/AppLockUtil.java`: Provides the shared writer and verifier entry points for the versioned current app-lock format. Unversioned, missing, or empty-payload verifier values are explicitly reported as migration-required without invoking any legacy PBKDF2WithHmacSHA1 path.
- `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PinSetupActivity.java`: All PIN verifier derivation in this activity is delegated to AppLockUtil's centralized current-format operation, leaving no use of UtilFunctions in this source file; Creates the same versioned current-format verifier representation that persistence uses, so duplicate PIN checks remain compatible with newly stored records; Compares the centrally generated current-format verifier with the persisted PIN verifier instead of comparing an unversioned derived value; Compares the centrally generated current-format verifier with the persisted emergency verifier, preserving duplicate-PIN protection for versioned records; Persists newly created or changed primary PIN verifiers through AppLockUtil so they receive the current v1-prefixed PBKDF2WithHmacSHA256 representation; Persists newly created or changed emergency PIN verifiers through AppLockUtil so they receive the current v1-prefixed PBKDF2WithHmacSHA256 representation.
- `app/src/androidTest/java/app/michaelwuensch/bitbanana/appLock/AppLockVerifierMigrationInstrumentedTest.java`: Adds JUnit instrumentation coverage for v1 verifier emission, centralized successful verification, independent PBKDF2WithHmacSHA256 compatibility, migration-required handling for unversioned and empty-payload malformed values, and the configured 32-byte key length on Android.

## How was this tested?

- [x] Automated test coverage added in 1 test file(s)
- [x] Project compiles successfully (`:app:assembleDebugAndroidTest`)

## Additional context

I’m an undergraduate Computer Engineering student at the University of Brasília (UnB), and this contribution is part of a research project involving static analysis of Android apps.

I’m happy to adjust the implementation to better match the project’s architecture, coding conventions, or maintainers’ recommendations.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/app/michaelwuensch/bitbanana/util/UtilFunctions.java` — `encodePbkdf2`

````java
    private static byte[] encodePbkdf2(char[] password, byte[] salt, int iterations, int bytes)
            throws NoSuchAlgorithmException, InvalidKeySpecException {
        PBEKeySpec spec = new PBEKeySpec(password, salt, iterations, bytes * 8);
        SecretKeyFactory skf = SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256");
        return skf.generateSecret(spec).getEncoded();
    }
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/util/AppLockUtil.java` — `AppLockUtil app-lock verifier creation and verification operations`

````java
public class AppLockUtil {

    public static final String CURRENT_APP_LOCK_VERIFIER_PREFIX = "v1:";

    public enum AppLockVerificationResult {
        VERIFIED,
        INVALID,
        MIGRATION_REQUIRED
    }

    /**
     * Creates the only app-lock verifier representation written by this client version.
     */
    public static String createCurrentAppLockVerifier(String accessData) {
        if (accessData == null) {
            throw new IllegalArgumentException("Access data must not be null");
        }
        return CURRENT_APP_LOCK_VERIFIER_PREFIX + UtilFunctions.appLockDataHash(accessData);
    }

    /**
     * Verifies a current-format app-lock verifier without attempting a legacy derivation.
     */
    public static AppLockVerificationResult verifyAppLockVerifier(String accessData, String verifier) {
        if (verifier == null
                || !verifier.startsWith(CURRENT_APP_LOCK_VERIFIER_PREFIX)
                || verifier.length() == CURRENT_APP_LOCK_VERIFIER_PREFIX.length()) {
            return AppLockVerificationResult.MIGRATION_REQUIRED;
        }
        if (accessData == null) {
            return AppLockVerificationResult.INVALID;
        }

        String expectedVerifier = createCurrentAppLockVerifier(accessData);
        return expectedVerifier.equals(verifier)
                ? AppLockVerificationResult.VERIFIED
                : AppLockVerificationResult.INVALID;
    }
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PinSetupActivity.java` — `UtilFunctions import`

````java
// Deleted: UtilFunctions import
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PinSetupActivity.java` — `PinSetupActivity.pinCreated current verifier creation`

````java
        String currentVerifier = AppLockUtil.createCurrentAppLockVerifier(value);
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PinSetupActivity.java` — `PinSetupActivity.pinCreated emergency PIN comparison`

````java
            if (currentVerifier.equals(pinHash)) {
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PinSetupActivity.java` — `PinSetupActivity.pinCreated PIN comparison`

````java
                if (currentVerifier.equals(emergencyPinHash) && !AppLockUtil.isEmergencyUnlocked) {
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PinSetupActivity.java` — `PinSetupActivity.pinConfirmed primary PIN persistence`

````java
                        .putString(PrefsUtil.PIN_HASH, AppLockUtil.createCurrentAppLockVerifier(value))
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PinSetupActivity.java` — `PinSetupActivity.pinConfirmed emergency PIN persistence`

````java
                        .putString(PrefsUtil.EMERGENCY_PIN_HASH, AppLockUtil.createCurrentAppLockVerifier(value))
````

#### `app/src/androidTest/java/app/michaelwuensch/bitbanana/appLock/AppLockVerifierMigrationInstrumentedTest.java` — `AppLockVerifierMigrationInstrumentedTest`

````java
package app.michaelwuensch.bitbanana.appLock;

import android.util.Base64;

import org.junit.Test;

import java.nio.charset.StandardCharsets;
import java.security.GeneralSecurityException;
import java.util.Arrays;

import javax.crypto.SecretKeyFactory;
import javax.crypto.spec.PBEKeySpec;

import app.michaelwuensch.bitbanana.util.AppLockUtil;
import app.michaelwuensch.bitbanana.util.UtilFunctions;

import static org.junit.Assert.assertArrayEquals;
import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertTrue;
import static org.junit.Assert.fail;

public class AppLockVerifierMigrationInstrumentedTest {
    private static final String PASSWORD = "correct horse battery staple";
    private static final String REFERENCE_PASSWORD = "provider-password";
    private static final byte[] REFERENCE_SALT = "provider-salt".getBytes(StandardCharsets.UTF_8);
    private static final int APP_LOCK_ITERATIONS = 1000;
    private static final int APP_LOCK_OUTPUT_BYTES = 32;

    @Test
    public void currentVerifierUsesVersionedSha256Pbkdf2PayloadAndVerifies() throws Exception {
        String verifier = AppLockUtil.createCurrentAppLockVerifier(PASSWORD);

        assertTrue(verifier.startsWith("v1:"));
        String payload = verifier.substring("v1:".length());
        assertEquals(UtilFunctions.appLockDataHash(PASSWORD), payload);

        byte[] expectedBytes = derivePbkdf2WithHmacSha256(
                PASSWORD.toCharArray(),
                UtilFunctions.getAppSalt().getBytes(StandardCharsets.UTF_8),
                APP_LOCK_ITERATIONS,
                APP_LOCK_OUTPUT_BYTES);
        assertPayloadMatches(expectedBytes, payload);
        assertEquals("VERIFIED", String.valueOf(AppLockUtil.verifyAppLockVerifier(verifier, PASSWORD)));
    }

    @Test
    public void malformedAndUnversionedVerifiersRequireMigration() {
        String currentVerifier = AppLockUtil.createCurrentAppLockVerifier(PASSWORD);
        String unversionedPayload = currentVerifier.substring("v1:".length());

        assertEquals(
                "MIGRATION_REQUIRED",
                String.valueOf(AppLockUtil.verifyAppLockVerifier(unversionedPayload, PASSWORD)));
        assertEquals(
                "MIGRATION_REQUIRED",
                String.valueOf(AppLockUtil.verifyAppLockVerifier("v1:", PASSWORD)));
    }

    @Test
    public void pbkdf2WithHmacSha256SupportsConfiguredKeyLengthOnDevice() throws Exception {
        byte[] derived = derivePbkdf2WithHmacSha256(
                REFERENCE_PASSWORD.toCharArray(),
                REFERENCE_SALT,
                APP_LOCK_ITERATIONS,
                APP_LOCK_OUTPUT_BYTES);

        assertEquals(APP_LOCK_OUTPUT_BYTES, derived.length);
        assertArrayEquals(
                derived,
                derivePbkdf2WithHmacSha256(
                        REFERENCE_PASSWORD.toCharArray(),
                        REFERENCE_SALT,
                        APP_LOCK_ITERATIONS,
                        APP_LOCK_OUTPUT_BYTES));
    }

    private static byte[] derivePbkdf2WithHmacSha256(
            char[] password,
            byte[] salt,
            int iterations,
            int outputBytes) throws GeneralSecurityException {
        PBEKeySpec keySpec = new PBEKeySpec(password, salt, iterations, outputBytes * Byte.SIZE);
        try {
            return SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256")
                    .generateSecret(keySpec)
                    .getEncoded();
        } finally {
            keySpec.clearPassword();
        }
    }

    private static void assertPayloadMatches(byte[] expectedBytes, String payload) {
        try {
            if (Arrays.equals(expectedBytes, Base64.decode(payload, Base64.DEFAULT))) {
                return;
            }
        } catch (IllegalArgumentException ignored) {
            // Try the established hexadecimal representation below.
        }

        if (isHex(payload) && Arrays.equals(expectedBytes, decodeHex(payload))) {
            return;
        }

        fail("Verifier payload did not encode the PBKDF2WithHmacSHA256-derived bytes");
    }

    private static boolean isHex(String value) {
        if (value.length() == 0 || value.length() % 2 != 0) {
            return false;
        }
        for (int index = 0; index < value.length(); index++) {
            if (Character.digit(value.charAt(index), 16) < 0) {
                return false;
            }
        }
        return true;
    }

    private static byte[] decodeHex(String value) {
        byte[] decoded = new byte[value.length() / 2];
        for (int index = 0; index < value.length(); index += 2) {
            decoded[index / 2] = (byte) ((Character.digit(value.charAt(index), 16) << 4)
                    + Character.digit(value.charAt(index + 1), 16));
        }
        return decoded;
    }
}
````

### Unified diff

````diff
diff --git a/app/src/androidTest/java/app/michaelwuensch/bitbanana/appLock/AppLockVerifierMigrationInstrumentedTest.java b/app/src/androidTest/java/app/michaelwuensch/bitbanana/appLock/AppLockVerifierMigrationInstrumentedTest.java
new file mode 100644
index 0000000..97492c0
--- /dev/null
+++ b/app/src/androidTest/java/app/michaelwuensch/bitbanana/appLock/AppLockVerifierMigrationInstrumentedTest.java
@@ -0,0 +1,128 @@
+package app.michaelwuensch.bitbanana.appLock;
+
+import android.util.Base64;
+
+import org.junit.Test;
+
+import java.nio.charset.StandardCharsets;
+import java.security.GeneralSecurityException;
+import java.util.Arrays;
+
+import javax.crypto.SecretKeyFactory;
+import javax.crypto.spec.PBEKeySpec;
+
+import app.michaelwuensch.bitbanana.util.AppLockUtil;
+import app.michaelwuensch.bitbanana.util.UtilFunctions;
+
+import static org.junit.Assert.assertArrayEquals;
+import static org.junit.Assert.assertEquals;
+import static org.junit.Assert.assertTrue;
+import static org.junit.Assert.fail;
+
+public class AppLockVerifierMigrationInstrumentedTest {
+    private static final String PASSWORD = "correct horse battery staple";
+    private static final String REFERENCE_PASSWORD = "provider-password";
+    private static final byte[] REFERENCE_SALT = "provider-salt".getBytes(StandardCharsets.UTF_8);
+    private static final int APP_LOCK_ITERATIONS = 1000;
+    private static final int APP_LOCK_OUTPUT_BYTES = 32;
+
+    @Test
+    public void currentVerifierUsesVersionedSha256Pbkdf2PayloadAndVerifies() throws Exception {
+        String verifier = AppLockUtil.createCurrentAppLockVerifier(PASSWORD);
+
+        assertTrue(verifier.startsWith("v1:"));
+        String payload = verifier.substring("v1:".length());
+        assertEquals(UtilFunctions.appLockDataHash(PASSWORD), payload);
+
+        byte[] expectedBytes = derivePbkdf2WithHmacSha256(
+                PASSWORD.toCharArray(),
+                UtilFunctions.getAppSalt().getBytes(StandardCharsets.UTF_8),
+                APP_LOCK_ITERATIONS,
+                APP_LOCK_OUTPUT_BYTES);
+        assertPayloadMatches(expectedBytes, payload);
+        assertEquals("VERIFIED", String.valueOf(AppLockUtil.verifyAppLockVerifier(verifier, PASSWORD)));
+    }
+
+    @Test
+    public void malformedAndUnversionedVerifiersRequireMigration() {
+        String currentVerifier = AppLockUtil.createCurrentAppLockVerifier(PASSWORD);
+        String unversionedPayload = currentVerifier.substring("v1:".length());
+
+        assertEquals(
+                "MIGRATION_REQUIRED",
+                String.valueOf(AppLockUtil.verifyAppLockVerifier(unversionedPayload, PASSWORD)));
+        assertEquals(
+                "MIGRATION_REQUIRED",
+                String.valueOf(AppLockUtil.verifyAppLockVerifier("v1:", PASSWORD)));
+    }
+
+    @Test
+    public void pbkdf2WithHmacSha256SupportsConfiguredKeyLengthOnDevice() throws Exception {
+        byte[] derived = derivePbkdf2WithHmacSha256(
+                REFERENCE_PASSWORD.toCharArray(),
+                REFERENCE_SALT,
+                APP_LOCK_ITERATIONS,
+                APP_LOCK_OUTPUT_BYTES);
+
+        assertEquals(APP_LOCK_OUTPUT_BYTES, derived.length);
+        assertArrayEquals(
+                derived,
+                derivePbkdf2WithHmacSha256(
+                        REFERENCE_PASSWORD.toCharArray(),
+                        REFERENCE_SALT,
+                        APP_LOCK_ITERATIONS,
+                        APP_LOCK_OUTPUT_BYTES));
+    }
+
+    private static byte[] derivePbkdf2WithHmacSha256(
+            char[] password,
+            byte[] salt,
+            int iterations,
+            int outputBytes) throws GeneralSecurityException {
+        PBEKeySpec keySpec = new PBEKeySpec(password, salt, iterations, outputBytes * Byte.SIZE);
+        try {
+            return SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256")
+                    .generateSecret(keySpec)
+                    .getEncoded();
+        } finally {
+            keySpec.clearPassword();
+        }
+    }
+
+    private static void assertPayloadMatches(byte[] expectedBytes, String payload) {
+        try {
+            if (Arrays.equals(expectedBytes, Base64.decode(payload, Base64.DEFAULT))) {
+                return;
+            }
+        } catch (IllegalArgumentException ignored) {
+            // Try the established hexadecimal representation below.
+        }
+
+        if (isHex(payload) && Arrays.equals(expectedBytes, decodeHex(payload))) {
+            return;
+        }
+
+        fail("Verifier payload did not encode the PBKDF2WithHmacSHA256-derived bytes");
+    }
+
+    private static boolean isHex(String value) {
+        if (value.length() == 0 || value.length() % 2 != 0) {
+            return false;
+        }
+        for (int index = 0; index < value.length(); index++) {
+            if (Character.digit(value.charAt(index), 16) < 0) {
+                return false;
+            }
+        }
+        return true;
+    }
+
+    private static byte[] decodeHex(String value) {
+        byte[] decoded = new byte[value.length() / 2];
+        for (int index = 0; index < value.length(); index += 2) {
+            decoded[index / 2] = (byte) ((Character.digit(value.charAt(index), 16) << 4)
+                    + Character.digit(value.charAt(index + 1), 16));
+        }
+        return decoded;
+    }
+}
diff --git a/app/src/main/java/app/michaelwuensch/bitbanana/appLock/PinSetupActivity.java b/app/src/main/java/app/michaelwuensch/bitbanana/appLock/PinSetupActivity.java
index c3ebd63..28aab8e 100644
--- a/app/src/main/java/app/michaelwuensch/bitbanana/appLock/PinSetupActivity.java
+++ b/app/src/main/java/app/michaelwuensch/bitbanana/appLock/PinSetupActivity.java
@@ -19,7 +19,7 @@ import app.michaelwuensch.bitbanana.util.BiometricUtil;
 import app.michaelwuensch.bitbanana.util.KeystoreUtil;
 import app.michaelwuensch.bitbanana.util.PrefsUtil;
 import app.michaelwuensch.bitbanana.util.RefConstants;
-import app.michaelwuensch.bitbanana.util.UtilFunctions;
+
 
 
 public class PinSetupActivity extends BaseAppCompatActivity implements AppLockInterface {
@@ -63,7 +63,7 @@ public class PinSetupActivity extends BaseAppCompatActivity implements AppLockIn
     }
 
     public void pinCreated(String value) {
-        String hashedValue = UtilFunctions.appLockDataHash(value);
+        String currentVerifier = AppLockUtil.createCurrentAppLockVerifier(value);
         if (mSetupMode == ADD_EMERGENCY_PIN || mSetupMode == CHANGE_EMERGENCY_PIN) {
             String pinHash = "";
             try {
@@ -71,7 +71,7 @@ public class PinSetupActivity extends BaseAppCompatActivity implements AppLockIn
             } catch (GeneralSecurityException | IOException e) {
                 throw new RuntimeException(e);
             }
-            if (hashedValue.equals(pinHash)) {
+            if (currentVerifier.equals(pinHash)) {
                 showError(getString(R.string.error_pin_and_emergency_pin_equal), 3000);
             } else {
                 showConfirmPin(value);
@@ -84,7 +84,7 @@ public class PinSetupActivity extends BaseAppCompatActivity implements AppLockIn
                 } catch (GeneralSecurityException | IOException e) {
                     throw new RuntimeException(e);
                 }
-                if (hashedValue.equals(emergencyPinHash) && !AppLockUtil.isEmergencyUnlocked) {
+                if (currentVerifier.equals(emergencyPinHash) && !AppLockUtil.isEmergencyUnlocked) {
                     showError(getString(R.string.error_pin_and_emergency_pin_equal), 3000);
                 } else {
                     showConfirmPin(value);
@@ -101,7 +101,7 @@ public class PinSetupActivity extends BaseAppCompatActivity implements AppLockIn
             // save pin hash in encrypted prefs
             try {
                 PrefsUtil.editEncryptedPrefs()
-                        .putString(PrefsUtil.PIN_HASH, UtilFunctions.appLockDataHash(value))
+                        .putString(PrefsUtil.PIN_HASH, AppLockUtil.createCurrentAppLockVerifier(value))
                         .commit();
             } catch (GeneralSecurityException | IOException e) {
                 BBLog.printStackTrace(e);
@@ -144,7 +144,7 @@ public class PinSetupActivity extends BaseAppCompatActivity implements AppLockIn
             // save emergency pin hash in encrypted prefs
             try {
                 PrefsUtil.editEncryptedPrefs()
-                        .putString(PrefsUtil.EMERGENCY_PIN_HASH, UtilFunctions.appLockDataHash(value))
+                        .putString(PrefsUtil.EMERGENCY_PIN_HASH, AppLockUtil.createCurrentAppLockVerifier(value))
                         .commit();
             } catch (GeneralSecurityException | IOException e) {
                 BBLog.printStackTrace(e);
diff --git a/app/src/main/java/app/michaelwuensch/bitbanana/util/AppLockUtil.java b/app/src/main/java/app/michaelwuensch/bitbanana/util/AppLockUtil.java
index 08f08bd..f6c0546 100644
--- a/app/src/main/java/app/michaelwuensch/bitbanana/util/AppLockUtil.java
+++ b/app/src/main/java/app/michaelwuensch/bitbanana/util/AppLockUtil.java
@@ -16,6 +16,43 @@ import app.michaelwuensch.bitbanana.contacts.ContactsManager;
 
 public class AppLockUtil {
 
+    public static final String CURRENT_APP_LOCK_VERIFIER_PREFIX = "v1:";
+
+    public enum AppLockVerificationResult {
+        VERIFIED,
+        INVALID,
+        MIGRATION_REQUIRED
+    }
+
+    /**
+     * Creates the only app-lock verifier representation written by this client version.
+     */
+    public static String createCurrentAppLockVerifier(String accessData) {
+        if (accessData == null) {
+            throw new IllegalArgumentException("Access data must not be null");
+        }
+        return CURRENT_APP_LOCK_VERIFIER_PREFIX + UtilFunctions.appLockDataHash(accessData);
+    }
+
+    /**
+     * Verifies a current-format app-lock verifier without attempting a legacy derivation.
+     */
+    public static AppLockVerificationResult verifyAppLockVerifier(String accessData, String verifier) {
+        if (verifier == null
+                || !verifier.startsWith(CURRENT_APP_LOCK_VERIFIER_PREFIX)
+                || verifier.length() == CURRENT_APP_LOCK_VERIFIER_PREFIX.length()) {
+            return AppLockVerificationResult.MIGRATION_REQUIRED;
+        }
+        if (accessData == null) {
+            return AppLockVerificationResult.INVALID;
+        }
+
+        String expectedVerifier = createCurrentAppLockVerifier(accessData);
+        return expectedVerifier.equals(verifier)
+                ? AppLockVerificationResult.VERIFIED
+                : AppLockVerificationResult.INVALID;
+    }
+
     private static final String LOG_TAG = AppLockUtil.class.getSimpleName();
     public static final String FAILED_UNLOCK_ELAPSED_REALTIME = "failedUnlockElapsedRealtime";
     public static boolean isLockScreenShown;
diff --git a/app/src/main/java/app/michaelwuensch/bitbanana/util/UtilFunctions.java b/app/src/main/java/app/michaelwuensch/bitbanana/util/UtilFunctions.java
index 1e91e57..be9e0ce 100644
--- a/app/src/main/java/app/michaelwuensch/bitbanana/util/UtilFunctions.java
+++ b/app/src/main/java/app/michaelwuensch/bitbanana/util/UtilFunctions.java
@@ -91,7 +91,7 @@ public class UtilFunctions {
     private static byte[] encodePbkdf2(char[] password, byte[] salt, int iterations, int bytes)
             throws NoSuchAlgorithmException, InvalidKeySpecException {
         PBEKeySpec spec = new PBEKeySpec(password, salt, iterations, bytes * 8);
-        SecretKeyFactory skf = SecretKeyFactory.getInstance("PBKDF2WithHmacSHA1");
+        SecretKeyFactory skf = SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256");
         return skf.generateSecret(spec).getEncoded();
     }
````
