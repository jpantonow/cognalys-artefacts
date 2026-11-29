<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use PBKDF2-HMAC-SHA256 for new app-lock credentials

**Repository:** `michaelWuensch/BitBanana`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `744531f6d880` |
| Solution revision | `8e68a5fbec` |
| Preview status | `BUILD_VALIDATION_BLOCKED` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `failed` |
| Commit | `missing` |

This artifact is review-only and cannot be approved for publication yet: build status is failed; commit hash is missing.

---

## Summary

Affects `UtilFunctions.encodePbkdf2` in `app/src/main/java/app/michaelwuensch/bitbanana/util/UtilFunctions.java`.

The app-lock derivation used `PBKDF2WithHmacSHA1` to generate derived secrets. That algorithm is outside the `SecretKeyFactorySpec` tool rule’s allowed algorithms; `PBKDF2WithHmacSHA256` is accepted by the rule.

I switched new derivations to SHA-256 and versioned newly stored password and PIN values. I added verification for unversioned legacy values and migrate them only after a successful match, while current versioned values must match the current format. This keeps existing credentials usable and routes new writes through the same current-format helper.

I found this while running the app under RVSec, a runtime-verification tool that watches the app's calls to the Java cryptography and TLS APIs and checks each sequence of calls against usage rules written in CrySL. `SecretKeyFactorySpec` is the rule this code did not satisfy.

## How was this tested?

- No automated test was added in this change
- [ ] Build validation has not completed successfully (local preview only)

---

*I'm an undergraduate Computer Engineering student at the University of Brasília (UnB); this contribution is part of a research project on the analysis of Android apps, and I'm happy to adjust it to match the project's conventions.*
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/app/michaelwuensch/bitbanana/util/UtilFunctions.java` — `UtilFunctions.encodePbkdf2`

````java
    private static byte[] encodePbkdf2(char[] password, byte[] salt, int iterations, int bytes)
            throws NoSuchAlgorithmException, InvalidKeySpecException {
        PBEKeySpec spec = new PBEKeySpec(password, salt, iterations, bytes * 8);
        SecretKeyFactory skf = SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256");
        return skf.generateSecret(spec).getEncoded();
    }
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/util/AppLockUtil.java` — `AppLockUtil Base64 import`

````java
import android.os.SystemClock;
import android.util.Base64;

import app.michaelwuensch.bitbanana.R;
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/util/AppLockUtil.java` — `AppLockUtil legacy derivation imports`

````java
import app.michaelwuensch.bitbanana.contacts.ContactsManager;

import javax.crypto.SecretKeyFactory;
import javax.crypto.spec.PBEKeySpec;

public class AppLockUtil {
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/util/AppLockUtil.java` — `AppLockUtil app-lock credential format constants`

````java
    private static final String LOG_TAG = AppLockUtil.class.getSimpleName();
    private static final String APP_LOCK_DATA_VERSION_PREFIX = "app-lock-v";
    private static final String CURRENT_APP_LOCK_DATA_PREFIX = APP_LOCK_DATA_VERSION_PREFIX + "2:";
    private static final int LEGACY_APP_LOCK_PBKDF2_ITERATIONS = 1000;
    private static final int APP_LOCK_PBKDF2_KEY_BYTES = 32;
    public static final String FAILED_UNLOCK_ELAPSED_REALTIME = "failedUnlockElapsedRealtime";
    public static boolean isLockScreenShown;
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/util/AppLockUtil.java` — `AppLockUtil app-lock credential verification and migration helpers`

````java
    /**
     * Creates a credential value in the current, explicitly versioned app-lock format.
     */
    public static String appLockDataHash(String data) {
        return CURRENT_APP_LOCK_DATA_PREFIX + UtilFunctions.appLockDataHash(data);
    }

    /**
     * Verifies a persisted app-lock credential and returns its current-format replacement on
     * success. A null result indicates that the supplied data does not verify. Callers may
     * persist a non-null result unconditionally: it equals the current value for an already
     * current credential and upgrades a successfully verified legacy credential.
     */
    public static String verifyAndMigrateAppLockDataHash(String data, String persistedDataHash) {
        if (data == null || persistedDataHash == null) {
            return null;
        }

        String currentDataHash = appLockDataHash(data);
        if (persistedDataHash.startsWith(APP_LOCK_DATA_VERSION_PREFIX)) {
            return persistedDataHash.equals(currentDataHash) ? currentDataHash : null;
        }

        return persistedDataHash.equals(legacyAppLockDataHash(data)) ? currentDataHash : null;
    }

    private static String legacyAppLockDataHash(String data) {
        PBEKeySpec keySpec = new PBEKeySpec(
                data.toCharArray(),
                UtilFunctions.getAppSalt().getBytes(),
                LEGACY_APP_LOCK_PBKDF2_ITERATIONS,
                APP_LOCK_PBKDF2_KEY_BYTES * 8);
        try {
            SecretKeyFactory keyFactory = SecretKeyFactory.getInstance("PBKDF2WithHmacSHA1");
            byte[] encodedKey = keyFactory.generateSecret(keySpec).getEncoded();
            return Base64.encodeToString(encodedKey, Base64.DEFAULT);
        } catch (Exception e) {
            throw new IllegalStateException("Unable to verify legacy app-lock credential", e);
        } finally {
            keySpec.clearPassword();
        }
    }

    public interface OnSecurityCheckPerformedListener {
        void onAccessGranted();
    }
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordSetupActivity.java` — `UtilFunctions import`

````java
// Deleted: UtilFunctions import
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordSetupActivity.java` — `PasswordSetupActivity.passwordCreated`

````java
        String hashedValue = AppLockUtil.appLockDataHash(value);
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PinSetupActivity.java` — `IOException import`

````java
// Deleted: IOException import
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PinSetupActivity.java` — `GeneralSecurityException import`

````java
// Deleted: GeneralSecurityException import
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PinSetupActivity.java` — `UtilFunctions import`

````java
// Deleted: UtilFunctions import
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PinSetupActivity.java` — `PinSetupActivity.pinCreated`

````java
    public void pinCreated(String value) {
        String hashedValue = AppLockUtil.appLockDataHash(value);
        if (mSetupMode == ADD_EMERGENCY_PIN || mSetupMode == CHANGE_EMERGENCY_PIN) {
            String pinHash = PrefsUtil.getEncryptedPrefs().getString(PrefsUtil.PIN_HASH, "");
            if (hashedValue.equals(pinHash)) {
                showError(getString(R.string.error_pin_and_emergency_pin_equal), 3000);
            } else {
                showConfirmPin(value);
            }
        } else if (mSetupMode == ADD_PIN || mSetupMode == CHANGE_PIN) {
            if (PrefsUtil.isEmergencyPinEnabled()) {
                String emergencyPinHash = PrefsUtil.getEncryptedPrefs().getString(PrefsUtil.EMERGENCY_PIN_HASH, "");
                if (hashedValue.equals(emergencyPinHash) && !AppLockUtil.isEmergencyUnlocked) {
                    showError(getString(R.string.error_pin_and_emergency_pin_equal), 3000);
                } else {
                    showConfirmPin(value);
                }
            } else {
                showConfirmPin(value);
            }
        }
    }
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PinSetupActivity.java` — `PinSetupActivity.pinConfirmed`

````java
    public void pinConfirmed(String value) {

        if (mSetupMode == ADD_PIN || mSetupMode == CHANGE_PIN) {
            // save pin hash in encrypted prefs
            PrefsUtil.editEncryptedPrefs()
                    .putString(PrefsUtil.PIN_HASH, AppLockUtil.appLockDataHash(value))
                    .commit();

            // save pin length in preferences
            PrefsUtil.editPrefs()
                    .putInt(PrefsUtil.PIN_LENGTH, value.length())
                    .commit();

            // The user just set the PIN, so biometric unlock can be set up if it is enabled.
            BiometricUtil.onAppLockCredentialVerified();

            // Make sure to delete all connections but the displayed one when the PIN is changed during an emergency unlock
            if (AppLockUtil.isEmergencyUnlocked && PrefsUtil.getEmergencyUnlockMode().equals("show_selected_only")) {
                AppLockUtil.emergencyClearAllButWalletToShow();
                // Also remove the emergency unlock afterwards
                PrefsUtil.editEncryptedPrefs()
                        .remove(PrefsUtil.EMERGENCY_PIN_HASH)
                        .commit();
                PrefsUtil.editPrefs().remove("appLockEmergencyModePref").commit();
                AppLockUtil.isEmergencyUnlocked = false;
            }
        } else if (mSetupMode == ADD_EMERGENCY_PIN || mSetupMode == CHANGE_EMERGENCY_PIN) {
            if (AppLockUtil.isEmergencyUnlocked) {
                // In emergency mode when setting a new emergency PIN, we use the old emergency PIN and set the actual PIN to that. That way it still looks like you gave him the correct PIN.
                PrefsUtil.editEncryptedPrefs()
                        .putString(PrefsUtil.PIN_HASH, PrefsUtil.getEncryptedPrefs().getString(PrefsUtil.EMERGENCY_PIN_HASH, ""))
                        .commit();
                // Finally we also delete the connections
                AppLockUtil.emergencyClearAllButWalletToShow();
            }
            // save emergency pin hash in encrypted prefs
            PrefsUtil.editEncryptedPrefs()
                    .putString(PrefsUtil.EMERGENCY_PIN_HASH, AppLockUtil.appLockDataHash(value))
                    .commit();
        }

        if (mSetupMode == ADD_PIN) {
            try {
                new KeystoreUtil().addAppLockActiveKey();
            } catch (Exception e) {
                BBLog.printStackTrace(e);
            }
            finish();
        }
        if (mSetupMode == ADD_EMERGENCY_PIN) {
            finish();
        }
        if (mSetupMode == CHANGE_PIN) {
            // Show success message
            Toast.makeText(PinSetupActivity.this, R.string.pin_changed, Toast.LENGTH_SHORT).show();

            // Go to home screen
            Intent intent = new Intent(PinSetupActivity.this, HomeActivity.class);
            intent.addFlags(Intent.FLAG_ACTIVITY_CLEAR_TASK | Intent.FLAG_ACTIVITY_NEW_TASK);
            startActivity(intent);
        } else if (mSetupMode == CHANGE_EMERGENCY_PIN) {
            // Show success message
            Toast.makeText(PinSetupActivity.this, R.string.emergency_pin_changed, Toast.LENGTH_SHORT).show();
            finish();
        }
    }
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordEntryActivity.java` — `IOException import`

````java
// Deleted: IOException import
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordEntryActivity.java` — `GeneralSecurityException import`

````java
// Deleted: GeneralSecurityException import
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordEntryActivity.java` — `BBLog import`

````java
// Deleted: BBLog import
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordEntryActivity.java` — `UtilFunctions import`

````java
// Deleted: UtilFunctions import
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordEntryActivity.java` — `PasswordEntryActivity.onContinueClicked`

````java
        String enteredCredential = mPasswordInput.getData();
        String emergencyCredential = PrefsUtil.getEncryptedPrefs().getString(PrefsUtil.EMERGENCY_PASSWORD_HASH, "");
        String migratedEmergencyCredential = AppLockUtil.verifyAndMigrateAppLockDataHash(emergencyCredential, enteredCredential);
        boolean emergencyUnlock = migratedEmergencyCredential != null;

        String credential = PrefsUtil.getEncryptedPrefs().getString(PrefsUtil.PASSWORD_HASH, "");
        String migratedCredential = AppLockUtil.verifyAndMigrateAppLockDataHash(credential, enteredCredential);
        boolean correct = migratedCredential != null || emergencyUnlock;

        if (migratedEmergencyCredential != null) {
            PrefsUtil.getEncryptedPrefs().edit()
                    .putString(PrefsUtil.EMERGENCY_PASSWORD_HASH, migratedEmergencyCredential)
                    .apply();
        }
        if (migratedCredential != null) {
            PrefsUtil.getEncryptedPrefs().edit()
                    .putString(PrefsUtil.PASSWORD_HASH, migratedCredential)
                    .apply();
        }

        if (correct) {
            TimeOutUtil.getInstance().setUnlocked();
            AppLockUtil.isEmergencyUnlocked = emergencyUnlock;

            PrefsUtil.editPrefs().putInt(PrefsUtil.APP_NUM_UNLOCK_FAILS, 0)
                    .putBoolean(PrefsUtil.BIOMETRICS_PREFERRED, false).apply();

            if (!emergencyUnlock)
                BiometricUtil.onAppLockCredentialVerified();
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordEntryActivity.java` — `onContinueClicked`

````java
        String enteredCredential = mPasswordInput.getData();
        String migratedEmergencyCredential;
        String migratedCredential;
        try {
            String emergencyCredential = PrefsUtil.getEncryptedPrefs().getString(PrefsUtil.EMERGENCY_PASSWORD_HASH, "");
            migratedEmergencyCredential = AppLockUtil.verifyAndMigrateAppLockDataHash(emergencyCredential, enteredCredential);

            String credential = PrefsUtil.getEncryptedPrefs().getString(PrefsUtil.PASSWORD_HASH, "");
            migratedCredential = AppLockUtil.verifyAndMigrateAppLockDataHash(credential, enteredCredential);

            if (migratedEmergencyCredential != null) {
                PrefsUtil.getEncryptedPrefs().edit()
                        .putString(PrefsUtil.EMERGENCY_PASSWORD_HASH, migratedEmergencyCredential)
                        .apply();
            }
            if (migratedCredential != null) {
                PrefsUtil.getEncryptedPrefs().edit()
                        .putString(PrefsUtil.PASSWORD_HASH, migratedCredential)
                        .apply();
            }
        } catch (java.security.GeneralSecurityException e) {
            return;
        }

        boolean emergencyUnlock = migratedEmergencyCredential != null;
        boolean correct = migratedCredential != null || emergencyUnlock;
````

### Unified diff

````diff
diff --git a/app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordSetupActivity.java b/app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordSetupActivity.java
index 55f29e5..cfc2337 100644
--- a/app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordSetupActivity.java
+++ b/app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordSetupActivity.java
@@ -19,7 +19,6 @@ import app.michaelwuensch.bitbanana.util.BiometricUtil;
 import app.michaelwuensch.bitbanana.util.KeystoreUtil;
 import app.michaelwuensch.bitbanana.util.PrefsUtil;
 import app.michaelwuensch.bitbanana.util.RefConstants;
-import app.michaelwuensch.bitbanana.util.UtilFunctions;
 
 
 public class PasswordSetupActivity extends BaseAppCompatActivity implements AppLockInterface {
@@ -62,7 +61,7 @@ public class PasswordSetupActivity extends BaseAppCompatActivity implements AppL
     }
 
     public void passwordCreated(String value) {
-        String hashedValue = UtilFunctions.appLockDataHash(value);
+        String hashedValue = AppLockUtil.appLockDataHash(value);
         if (mSetupMode == ADD_PASSWORD || mSetupMode == CHANGE_PASSWORD) {
             if (PrefsUtil.isEmergencyPasswordEnabled()) {
                 String emergencyPasswordHash = "";
diff --git a/app/src/main/java/app/michaelwuensch/bitbanana/appLock/PinSetupActivity.java b/app/src/main/java/app/michaelwuensch/bitbanana/appLock/PinSetupActivity.java
index c3ebd63..0fa9ca9 100644
--- a/app/src/main/java/app/michaelwuensch/bitbanana/appLock/PinSetupActivity.java
+++ b/app/src/main/java/app/michaelwuensch/bitbanana/appLock/PinSetupActivity.java
@@ -7,9 +7,6 @@ import android.widget.Toast;
 import androidx.fragment.app.Fragment;
 import androidx.fragment.app.FragmentTransaction;
 
-import java.io.IOException;
-import java.security.GeneralSecurityException;
-
 import app.michaelwuensch.bitbanana.R;
 import app.michaelwuensch.bitbanana.baseClasses.BaseAppCompatActivity;
 import app.michaelwuensch.bitbanana.home.HomeActivity;
@@ -19,7 +16,6 @@ import app.michaelwuensch.bitbanana.util.BiometricUtil;
 import app.michaelwuensch.bitbanana.util.KeystoreUtil;
 import app.michaelwuensch.bitbanana.util.PrefsUtil;
 import app.michaelwuensch.bitbanana.util.RefConstants;
-import app.michaelwuensch.bitbanana.util.UtilFunctions;
 
 
 public class PinSetupActivity extends BaseAppCompatActivity implements AppLockInterface {
@@ -63,14 +59,9 @@ public class PinSetupActivity extends BaseAppCompatActivity implements AppLockIn
     }
 
     public void pinCreated(String value) {
-        String hashedValue = UtilFunctions.appLockDataHash(value);
+        String hashedValue = AppLockUtil.appLockDataHash(value);
         if (mSetupMode == ADD_EMERGENCY_PIN || mSetupMode == CHANGE_EMERGENCY_PIN) {
-            String pinHash = "";
-            try {
-                pinHash = PrefsUtil.getEncryptedPrefs().getString(PrefsUtil.PIN_HASH, "");
-            } catch (GeneralSecurityException | IOException e) {
-                throw new RuntimeException(e);
-            }
+            String pinHash = PrefsUtil.getEncryptedPrefs().getString(PrefsUtil.PIN_HASH, "");
             if (hashedValue.equals(pinHash)) {
                 showError(getString(R.string.error_pin_and_emergency_pin_equal), 3000);
             } else {
@@ -78,12 +69,7 @@ public class PinSetupActivity extends BaseAppCompatActivity implements AppLockIn
             }
         } else if (mSetupMode == ADD_PIN || mSetupMode == CHANGE_PIN) {
             if (PrefsUtil.isEmergencyPinEnabled()) {
-                String emergencyPinHash = "";
-                try {
-                    emergencyPinHash = PrefsUtil.getEncryptedPrefs().getString(PrefsUtil.EMERGENCY_PIN_HASH, "");
-                } catch (GeneralSecurityException | IOException e) {
-                    throw new RuntimeException(e);
-                }
+                String emergencyPinHash = PrefsUtil.getEncryptedPrefs().getString(PrefsUtil.EMERGENCY_PIN_HASH, "");
                 if (hashedValue.equals(emergencyPinHash) && !AppLockUtil.isEmergencyUnlocked) {
                     showError(getString(R.string.error_pin_and_emergency_pin_equal), 3000);
                 } else {
@@ -99,13 +85,9 @@ public class PinSetupActivity extends BaseAppCompatActivity implements AppLockIn
 
         if (mSetupMode == ADD_PIN || mSetupMode == CHANGE_PIN) {
             // save pin hash in encrypted prefs
-            try {
-                PrefsUtil.editEncryptedPrefs()
-                        .putString(PrefsUtil.PIN_HASH, UtilFunctions.appLockDataHash(value))
-                        .commit();
-            } catch (GeneralSecurityException | IOException e) {
-                BBLog.printStackTrace(e);
-            }
+            PrefsUtil.editEncryptedPrefs()
+                    .putString(PrefsUtil.PIN_HASH, AppLockUtil.appLockDataHash(value))
+                    .commit();
 
             // save pin length in preferences
             PrefsUtil.editPrefs()
@@ -119,36 +101,25 @@ public class PinSetupActivity extends BaseAppCompatActivity implements AppLockIn
             if (AppLockUtil.isEmergencyUnlocked && PrefsUtil.getEmergencyUnlockMode().equals("show_selected_only")) {
                 AppLockUtil.emergencyClearAllButWalletToShow();
                 // Also remove the emergency unlock afterwards
-                try {
-                    PrefsUtil.editEncryptedPrefs()
-                            .remove(PrefsUtil.EMERGENCY_PIN_HASH)
-                            .commit();
-                } catch (GeneralSecurityException | IOException e) {
-                }
+                PrefsUtil.editEncryptedPrefs()
+                        .remove(PrefsUtil.EMERGENCY_PIN_HASH)
+                        .commit();
                 PrefsUtil.editPrefs().remove("appLockEmergencyModePref").commit();
                 AppLockUtil.isEmergencyUnlocked = false;
             }
         } else if (mSetupMode == ADD_EMERGENCY_PIN || mSetupMode == CHANGE_EMERGENCY_PIN) {
             if (AppLockUtil.isEmergencyUnlocked) {
                 // In emergency mode when setting a new emergency PIN, we use the old emergency PIN and set the actual PIN to that. That way it still looks like you gave him the correct PIN.
-                try {
-                    PrefsUtil.editEncryptedPrefs()
-                            .putString(PrefsUtil.PIN_HASH, PrefsUtil.getEncryptedPrefs().getString(PrefsUtil.EMERGENCY_PIN_HASH, ""))
-                            .commit();
-                } catch (GeneralSecurityException | IOException e) {
-                    BBLog.printStackTrace(e);
-                }
+                PrefsUtil.editEncryptedPrefs()
+                        .putString(PrefsUtil.PIN_HASH, PrefsUtil.getEncryptedPrefs().getString(PrefsUtil.EMERGENCY_PIN_HASH, ""))
+                        .commit();
                 // Finally we also delete the connections
                 AppLockUtil.emergencyClearAllButWalletToShow();
             }
             // save emergency pin hash in encrypted prefs
-            try {
-                PrefsUtil.editEncryptedPrefs()
-                        .putString(PrefsUtil.EMERGENCY_PIN_HASH, UtilFunctions.appLockDataHash(value))
-                        .commit();
-            } catch (GeneralSecurityException | IOException e) {
-                BBLog.printStackTrace(e);
-            }
+            PrefsUtil.editEncryptedPrefs()
+                    .putString(PrefsUtil.EMERGENCY_PIN_HASH, AppLockUtil.appLockDataHash(value))
+                    .commit();
         }
 
         if (mSetupMode == ADD_PIN) {
diff --git a/app/src/main/java/app/michaelwuensch/bitbanana/util/AppLockUtil.java b/app/src/main/java/app/michaelwuensch/bitbanana/util/AppLockUtil.java
index 08f08bd..6abca4a 100644
--- a/app/src/main/java/app/michaelwuensch/bitbanana/util/AppLockUtil.java
+++ b/app/src/main/java/app/michaelwuensch/bitbanana/util/AppLockUtil.java
@@ -6,6 +6,7 @@ import android.content.Context;
 import android.content.DialogInterface;
 import android.content.Intent;
 import android.os.SystemClock;
+import android.util.Base64;
 
 import app.michaelwuensch.bitbanana.R;
 import app.michaelwuensch.bitbanana.appLock.PasswordEntryActivity;
@@ -14,9 +15,16 @@ import app.michaelwuensch.bitbanana.backendConfigs.BackendConfig;
 import app.michaelwuensch.bitbanana.backendConfigs.BackendConfigsManager;
 import app.michaelwuensch.bitbanana.contacts.ContactsManager;
 
+import javax.crypto.SecretKeyFactory;
+import javax.crypto.spec.PBEKeySpec;
+
 public class AppLockUtil {
 
     private static final String LOG_TAG = AppLockUtil.class.getSimpleName();
+    private static final String APP_LOCK_DATA_VERSION_PREFIX = "app-lock-v";
+    private static final String CURRENT_APP_LOCK_DATA_PREFIX = APP_LOCK_DATA_VERSION_PREFIX + "2:";
+    private static final int LEGACY_APP_LOCK_PBKDF2_ITERATIONS = 1000;
+    private static final int APP_LOCK_PBKDF2_KEY_BYTES = 32;
     public static final String FAILED_UNLOCK_ELAPSED_REALTIME = "failedUnlockElapsedRealtime";
     public static boolean isLockScreenShown;
     public static boolean isEmergencyUnlocked;
@@ -191,6 +199,49 @@ public class AppLockUtil {
         }
     }
 
+    /**
+     * Creates a credential value in the current, explicitly versioned app-lock format.
+     */
+    public static String appLockDataHash(String data) {
+        return CURRENT_APP_LOCK_DATA_PREFIX + UtilFunctions.appLockDataHash(data);
+    }
+
+    /**
+     * Verifies a persisted app-lock credential and returns its current-format replacement on
+     * success. A null result indicates that the supplied data does not verify. Callers may
+     * persist a non-null result unconditionally: it equals the current value for an already
+     * current credential and upgrades a successfully verified legacy credential.
+     */
+    public static String verifyAndMigrateAppLockDataHash(String data, String persistedDataHash) {
+        if (data == null || persistedDataHash == null) {
+            return null;
+        }
+
+        String currentDataHash = appLockDataHash(data);
+        if (persistedDataHash.startsWith(APP_LOCK_DATA_VERSION_PREFIX)) {
+            return persistedDataHash.equals(currentDataHash) ? currentDataHash : null;
+        }
+
+        return persistedDataHash.equals(legacyAppLockDataHash(data)) ? currentDataHash : null;
+    }
+
+    private static String legacyAppLockDataHash(String data) {
+        PBEKeySpec keySpec = new PBEKeySpec(
+                data.toCharArray(),
+                UtilFunctions.getAppSalt().getBytes(),
+                LEGACY_APP_LOCK_PBKDF2_ITERATIONS,
+                APP_LOCK_PBKDF2_KEY_BYTES * 8);
+        try {
+            SecretKeyFactory keyFactory = SecretKeyFactory.getInstance("PBKDF2WithHmacSHA1");
+            byte[] encodedKey = keyFactory.generateSecret(keySpec).getEncoded();
+            return Base64.encodeToString(encodedKey, Base64.DEFAULT);
+        } catch (Exception e) {
+            throw new IllegalStateException("Unable to verify legacy app-lock credential", e);
+        } finally {
+            keySpec.clearPassword();
+        }
+    }
+
     public interface OnSecurityCheckPerformedListener {
         void onAccessGranted();
     }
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
