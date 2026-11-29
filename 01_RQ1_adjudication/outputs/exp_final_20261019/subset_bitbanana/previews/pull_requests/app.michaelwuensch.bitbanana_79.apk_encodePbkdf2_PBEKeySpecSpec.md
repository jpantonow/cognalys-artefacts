<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Store new app-lock verifiers with 10,000 PBKDF2 iterations

**Repository:** `michaelWuensch/BitBanana`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `53c35a191a23` |
| Solution revision | `946fbd8223` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `d1ef1c272bfef632197f692ccdcf20bc9218ed6e` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 53c35a191a23
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## Summary

Affects `UtilFunctions.encodePbkdf2` in `app/src/main/java/app/michaelwuensch/bitbanana/util/UtilFunctions.java`.

App-lock verifier paths currently derive unmarked PBKDF2WithHmacSHA1 values with 5,000 iterations. I found this violates the PBEKeySpecSpec usage rule, which requires an iteration count of at least 10,000.

I added a versioned SHA-256 verifier format with fixed 10,000-iteration parameters for new PINs and passwords, and updated setup, comparison, and entry flows to use it. Existing unmarked verifiers remain available for verification and are replaced after a successful match, while failed checks do not rewrite them. I also clear `PBEKeySpec` passwords after use. This preserves existing stored verifiers while moving newly created and successfully verified legacy values to the current format.

I found this while running the app under RVSec, a runtime-verification tool that watches the app's calls to the Java cryptography and TLS APIs and checks each sequence of calls against usage rules written in CrySL. `PBEKeySpecSpec` is the rule this code did not satisfy.

## How was this tested?

- No automated test was added in this change
- [x] Project compiles successfully (`assembleDebug`)

---

*I'm an undergraduate Computer Engineering student at the University of Brasília (UnB); this contribution is part of a research project on the analysis of Android apps, and I'm happy to adjust it to match the project's conventions.*
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/app/michaelwuensch/bitbanana/util/UtilFunctions.java` — `current app-lock verifier constants`

````java
    private static final String LOG_TAG = UtilFunctions.class.getSimpleName();    private static final String CURRENT_APP_LOCK_VERIFIER_PREFIX = "pbkdf2-sha256-v1:";
    private static final String CURRENT_APP_LOCK_PBKDF2_ALGORITHM = "PBKDF2WithHmacSHA256";
    private static final int CURRENT_APP_LOCK_PBKDF2_ITERATIONS = 10000;
    private static final int CURRENT_APP_LOCK_PBKDF2_BYTES = 32;
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/util/UtilFunctions.java` — `encodePbkdf2; current verifier creation and verification`

````java
    /**
     * Derives the unmarked verifier format used by existing installations.
     * New verifiers must be created through createCurrentAppLockVerifier instead.
     */
    private static byte[] encodePbkdf2(char[] password, byte[] salt, int iterations, int bytes)
            throws NoSuchAlgorithmException, InvalidKeySpecException {
        PBEKeySpec spec = new PBEKeySpec(password, salt, iterations, bytes * 8);
        try {
            SecretKeyFactory skf = SecretKeyFactory.getInstance("PBKDF2WithHmacSHA1");
            return skf.generateSecret(spec).getEncoded();
        } finally {
            spec.clearPassword();
        }
    }
    private static byte[] encodeCurrentAppLockVerifier(char[] password, byte[] salt)
            throws NoSuchAlgorithmException, InvalidKeySpecException {
        PBEKeySpec spec = new PBEKeySpec(password, salt, CURRENT_APP_LOCK_PBKDF2_ITERATIONS,
                CURRENT_APP_LOCK_PBKDF2_BYTES * 8);
        try {
            SecretKeyFactory skf = SecretKeyFactory.getInstance(CURRENT_APP_LOCK_PBKDF2_ALGORITHM);
            return skf.generateSecret(spec).getEncoded();
        } finally {
            spec.clearPassword();
        }
    }

    /**
     * Creates the marked verifier representation for a newly configured app-lock secret.
     */
    public static String createCurrentAppLockVerifier(String data) {
        try {
            byte[] hash = encodeCurrentAppLockVerifier(data.toCharArray(),
                    getAppSalt().getBytes(StandardCharsets.UTF_8));
            return CURRENT_APP_LOCK_VERIFIER_PREFIX + HexUtil.bytesToHex(hash);
        } catch (NoSuchAlgorithmException | InvalidKeySpecException e) {
            throw new RuntimeException("Couldn't encode app lock data with PBKDF2", e);
        }
    }

    /**
     * Verifies either a marked current verifier or an unmarked legacy verifier. A successful
     * legacy verification supplies the marked replacement that must be persisted atomically with
     * the existing verifier value; a successful marked verification and every failed verification
     * supply no replacement.
     */
    public static AppLockVerifierVerificationResult verifyAndMigrateAppLockVerifier(
            String data, String storedVerifier) {
        if (storedVerifier == null) {
            return AppLockVerifierVerificationResult.failed();
        }

        if (storedVerifier.startsWith(CURRENT_APP_LOCK_VERIFIER_PREFIX)) {
            String currentVerifier = createCurrentAppLockVerifier(data);
            return constantTimeEquals(currentVerifier, storedVerifier)
                    ? AppLockVerifierVerificationResult.verifiedWithoutReplacement()
                    : AppLockVerifierVerificationResult.failed();
        }

        if (!constantTimeEquals(appLockDataHash(data), storedVerifier)) {
            return AppLockVerifierVerificationResult.failed();
        }

        return AppLockVerifierVerificationResult.verifiedWithReplacement(
                createCurrentAppLockVerifier(data));
    }

    private static boolean constantTimeEquals(String expected, String actual) {
        return MessageDigest.isEqual(expected.getBytes(StandardCharsets.UTF_8),
                actual.getBytes(StandardCharsets.UTF_8));
    }

    public static final class AppLockVerifierVerificationResult {
        private final boolean verified;
        private final String replacementVerifier;

        private AppLockVerifierVerificationResult(boolean verified, String replacementVerifier) {
            this.verified = verified;
            this.replacementVerifier = replacementVerifier;
        }

        private static AppLockVerifierVerificationResult failed() {
            return new AppLockVerifierVerificationResult(false, null);
        }

        private static AppLockVerifierVerificationResult verifiedWithoutReplacement() {
            return new AppLockVerifierVerificationResult(true, null);
        }

        private static AppLockVerifierVerificationResult verifiedWithReplacement(
                String replacementVerifier) {
            return new AppLockVerifierVerificationResult(true, replacementVerifier);
        }

        public boolean isVerified() {
            return verified;
        }

        public String getReplacementVerifier() {
            return replacementVerifier;
        }
    }
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PinSetupActivity.java` — `pinCreated(String)`

````java
    public void pinCreated(String value) {
        if (mSetupMode == ADD_EMERGENCY_PIN || mSetupMode == CHANGE_EMERGENCY_PIN) {
            String pinHash = "";
            try {
                pinHash = PrefsUtil.getEncryptedPrefs().getString(PrefsUtil.PIN_HASH, "");
            } catch (GeneralSecurityException | IOException e) {
                throw new RuntimeException(e);
            }
            if (UtilFunctions.verifyAndMigrateAppLockVerifier(value, pinHash).isVerified()) {
                showError(getString(R.string.error_pin_and_emergency_pin_equal), 3000);
            } else {
                showConfirmPin(value);
            }
        } else if (mSetupMode == ADD_PIN || mSetupMode == CHANGE_PIN) {
            if (PrefsUtil.isEmergencyPinEnabled()) {
                String emergencyPinHash = "";
                try {
                    emergencyPinHash = PrefsUtil.getEncryptedPrefs().getString(PrefsUtil.EMERGENCY_PIN_HASH, "");
                } catch (GeneralSecurityException | IOException e) {
                    throw new RuntimeException(e);
                }
                if (UtilFunctions.verifyAndMigrateAppLockVerifier(value, emergencyPinHash).isVerified() && !AppLockUtil.isEmergencyUnlocked) {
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

#### `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PinSetupActivity.java` — `pinConfirmed(String) primary PIN persistence`

````java
                        .putString(PrefsUtil.PIN_HASH, UtilFunctions.createCurrentAppLockVerifier(value))
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PinSetupActivity.java` — `pinConfirmed(String) emergency PIN persistence`

````java
                        .putString(PrefsUtil.EMERGENCY_PIN_HASH, UtilFunctions.createCurrentAppLockVerifier(value))
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordSetupActivity.java` — `passwordCreated(String) verifier creation`

````java
        String currentVerifier = UtilFunctions.createCurrentAppLockVerifier(value);
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordSetupActivity.java` — `passwordCreated(String) primary-password equality check`

````java
                UtilFunctions.AppLockVerifierVerificationResult emergencyPasswordVerification =
                        UtilFunctions.verifyAndMigrateAppLockVerifier(value, emergencyPasswordHash);
                if (emergencyPasswordVerification.isVerified() && !AppLockUtil.isEmergencyUnlocked) {
                    if (emergencyPasswordVerification.getReplacementVerifier() != null) {
                        try {
                            PrefsUtil.editEncryptedPrefs()
                                    .putString(PrefsUtil.EMERGENCY_PASSWORD_HASH, emergencyPasswordVerification.getReplacementVerifier())
                                    .commit();
                        } catch (GeneralSecurityException | IOException e) {
                            BBLog.printStackTrace(e);
                        }
                    }
                    showError(getString(R.string.error_password_and_emergency_password_equal), 3000);
                    return;
                }
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordSetupActivity.java` — `passwordCreated(String) primary-password persistence`

````java
                        .putString(PrefsUtil.PASSWORD_HASH, currentVerifier)
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordSetupActivity.java` — `passwordCreated(String) emergency-password equality and persistence`

````java
            UtilFunctions.AppLockVerifierVerificationResult passwordVerification =
                    UtilFunctions.verifyAndMigrateAppLockVerifier(value, passwordHash);
            if (passwordVerification.isVerified()) {
                if (passwordVerification.getReplacementVerifier() != null) {
                    try {
                        PrefsUtil.editEncryptedPrefs()
                                .putString(PrefsUtil.PASSWORD_HASH, passwordVerification.getReplacementVerifier())
                                .commit();
                    } catch (GeneralSecurityException | IOException e) {
                        BBLog.printStackTrace(e);
                    }
                }
                showError(getString(R.string.error_password_and_emergency_password_equal), 3000);
                return;
            } else {
                // save emergency password hash in encrypted prefs
                try {
                    PrefsUtil.editEncryptedPrefs()
                            .putString(PrefsUtil.EMERGENCY_PASSWORD_HASH, currentVerifier)
                            .commit();
                } catch (GeneralSecurityException | IOException e) {
                    BBLog.printStackTrace(e);
                }
            }
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordSetupFragment.java` — `continuePressed() credential verification`

````java
            boolean correct = false;
            String userEnteredPin = mPasswordInput.getData();
            boolean emergencyUnlock = false;
            try {
                UtilFunctions.AppLockVerifierVerificationResult emergencyResult =
                        UtilFunctions.verifyAndMigrateAppLockVerifier(
                                userEnteredPin,
                                PrefsUtil.getEncryptedPrefs().getString(PrefsUtil.EMERGENCY_PASSWORD_HASH, ""));
                UtilFunctions.AppLockVerifierVerificationResult passwordResult =
                        UtilFunctions.verifyAndMigrateAppLockVerifier(
                                userEnteredPin,
                                PrefsUtil.getEncryptedPrefs().getString(PrefsUtil.PASSWORD_HASH, ""));
                emergencyUnlock = emergencyResult.isVerified();
                correct = passwordResult.isVerified() || emergencyUnlock;
                if (correct) {
                    String emergencyReplacement = emergencyResult.getReplacementVerifier();
                    String passwordReplacement = passwordResult.getReplacementVerifier();
                    if (emergencyReplacement != null || passwordReplacement != null) {
                        android.content.SharedPreferences.Editor editor = PrefsUtil.editEncryptedPrefs();
                        if (emergencyReplacement != null) {
                            editor.putString(PrefsUtil.EMERGENCY_PASSWORD_HASH, emergencyReplacement);
                        }
                        if (passwordReplacement != null) {
                            editor.putString(PrefsUtil.PASSWORD_HASH, passwordReplacement);
                        }
                        editor.commit();
                    }

                    PrefsUtil.editPrefs().putInt(PrefsUtil.APP_NUM_UNLOCK_FAILS, 0).apply();
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordEntryActivity.java` — `onContinueClicked() credential verification`

````java
        // Check if password was correct
        String emergencyStoredVerifier = "";
        String passwordStoredVerifier = "";
        try {
            emergencyStoredVerifier = PrefsUtil.getEncryptedPrefs().getString(
                    PrefsUtil.EMERGENCY_PASSWORD_HASH, "");
            passwordStoredVerifier = PrefsUtil.getEncryptedPrefs().getString(
                    PrefsUtil.PASSWORD_HASH, "");
        } catch (GeneralSecurityException | IOException e) {
            BBLog.printStackTrace(e);
        }
        UtilFunctions.AppLockVerifierVerificationResult emergencyVerifierResult =
                UtilFunctions.verifyAndMigrateAppLockVerifier(
                        mPasswordInput.getData(), emergencyStoredVerifier);
        UtilFunctions.AppLockVerifierVerificationResult passwordVerifierResult =
                UtilFunctions.verifyAndMigrateAppLockVerifier(
                        mPasswordInput.getData(), passwordStoredVerifier);
        boolean emergencyUnlock = emergencyVerifierResult.isVerified();
        boolean correct = passwordVerifierResult.isVerified() || emergencyUnlock;
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordEntryActivity.java` — `onContinueClicked() successful legacy migration`

````java
        if (correct) {
            if (passwordVerifierResult.getReplacementVerifier() != null
                    || emergencyVerifierResult.getReplacementVerifier() != null) {
                try {
                    android.content.SharedPreferences.Editor encryptedPrefsEditor =
                            PrefsUtil.editEncryptedPrefs();
                    if (passwordVerifierResult.getReplacementVerifier() != null) {
                        encryptedPrefsEditor.putString(PrefsUtil.PASSWORD_HASH,
                                passwordVerifierResult.getReplacementVerifier());
                    }
                    if (emergencyVerifierResult.getReplacementVerifier() != null) {
                        encryptedPrefsEditor.putString(PrefsUtil.EMERGENCY_PASSWORD_HASH,
                                emergencyVerifierResult.getReplacementVerifier());
                    }
                    encryptedPrefsEditor.commit();
                } catch (GeneralSecurityException | IOException e) {
                    BBLog.printStackTrace(e);
                }
            }

            TimeOutUtil.getInstance().setUnlocked();
````

### Unified diff

````diff
diff --git a/app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordEntryActivity.java b/app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordEntryActivity.java
index f420ea7..ca01cc8 100755
--- a/app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordEntryActivity.java
+++ b/app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordEntryActivity.java
@@ -222,16 +222,44 @@ public class PasswordEntryActivity extends BaseAppCompatActivity {
             return;
         }
         // Check if password was correct
-        String hashedInput = UtilFunctions.appLockDataHash(mPasswordInput.getData());
-        boolean correct = false;
-        boolean emergencyUnlock = false;
+        String emergencyStoredVerifier = "";
+        String passwordStoredVerifier = "";
         try {
-            emergencyUnlock = PrefsUtil.getEncryptedPrefs().getString(PrefsUtil.EMERGENCY_PASSWORD_HASH, "").equals(hashedInput);
-            correct = PrefsUtil.getEncryptedPrefs().getString(PrefsUtil.PASSWORD_HASH, "").equals(hashedInput) || emergencyUnlock;
+            emergencyStoredVerifier = PrefsUtil.getEncryptedPrefs().getString(
+                    PrefsUtil.EMERGENCY_PASSWORD_HASH, "");
+            passwordStoredVerifier = PrefsUtil.getEncryptedPrefs().getString(
+                    PrefsUtil.PASSWORD_HASH, "");
         } catch (GeneralSecurityException | IOException e) {
             BBLog.printStackTrace(e);
         }
+        UtilFunctions.AppLockVerifierVerificationResult emergencyVerifierResult =
+                UtilFunctions.verifyAndMigrateAppLockVerifier(
+                        mPasswordInput.getData(), emergencyStoredVerifier);
+        UtilFunctions.AppLockVerifierVerificationResult passwordVerifierResult =
+                UtilFunctions.verifyAndMigrateAppLockVerifier(
+                        mPasswordInput.getData(), passwordStoredVerifier);
+        boolean emergencyUnlock = emergencyVerifierResult.isVerified();
+        boolean correct = passwordVerifierResult.isVerified() || emergencyUnlock;
         if (correct) {
+            if (passwordVerifierResult.getReplacementVerifier() != null
+                    || emergencyVerifierResult.getReplacementVerifier() != null) {
+                try {
+                    android.content.SharedPreferences.Editor encryptedPrefsEditor =
+                            PrefsUtil.editEncryptedPrefs();
+                    if (passwordVerifierResult.getReplacementVerifier() != null) {
+                        encryptedPrefsEditor.putString(PrefsUtil.PASSWORD_HASH,
+                                passwordVerifierResult.getReplacementVerifier());
+                    }
+                    if (emergencyVerifierResult.getReplacementVerifier() != null) {
+                        encryptedPrefsEditor.putString(PrefsUtil.EMERGENCY_PASSWORD_HASH,
+                                emergencyVerifierResult.getReplacementVerifier());
+                    }
+                    encryptedPrefsEditor.commit();
+                } catch (GeneralSecurityException | IOException e) {
+                    BBLog.printStackTrace(e);
+                }
+            }
+
             TimeOutUtil.getInstance().setUnlocked();
             AppLockUtil.isEmergencyUnlocked = emergencyUnlock;
 
diff --git a/app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordSetupActivity.java b/app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordSetupActivity.java
index 55f29e5..04349da 100644
--- a/app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordSetupActivity.java
+++ b/app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordSetupActivity.java
@@ -62,7 +62,7 @@ public class PasswordSetupActivity extends BaseAppCompatActivity implements AppL
     }
 
     public void passwordCreated(String value) {
-        String hashedValue = UtilFunctions.appLockDataHash(value);
+        String currentVerifier = UtilFunctions.createCurrentAppLockVerifier(value);
         if (mSetupMode == ADD_PASSWORD || mSetupMode == CHANGE_PASSWORD) {
             if (PrefsUtil.isEmergencyPasswordEnabled()) {
                 String emergencyPasswordHash = "";
@@ -71,7 +71,18 @@ public class PasswordSetupActivity extends BaseAppCompatActivity implements AppL
                 } catch (GeneralSecurityException | IOException e) {
                     throw new RuntimeException(e);
                 }
-                if (hashedValue.equals(emergencyPasswordHash) && !AppLockUtil.isEmergencyUnlocked) {
+                UtilFunctions.AppLockVerifierVerificationResult emergencyPasswordVerification =
+                        UtilFunctions.verifyAndMigrateAppLockVerifier(value, emergencyPasswordHash);
+                if (emergencyPasswordVerification.isVerified() && !AppLockUtil.isEmergencyUnlocked) {
+                    if (emergencyPasswordVerification.getReplacementVerifier() != null) {
+                        try {
+                            PrefsUtil.editEncryptedPrefs()
+                                    .putString(PrefsUtil.EMERGENCY_PASSWORD_HASH, emergencyPasswordVerification.getReplacementVerifier())
+                                    .commit();
+                        } catch (GeneralSecurityException | IOException e) {
+                            BBLog.printStackTrace(e);
+                        }
+                    }
                     showError(getString(R.string.error_password_and_emergency_password_equal), 3000);
                     return;
                 }
@@ -93,7 +104,7 @@ public class PasswordSetupActivity extends BaseAppCompatActivity implements AppL
             // save password hash in encrypted prefs
             try {
                 PrefsUtil.editEncryptedPrefs()
-                        .putString(PrefsUtil.PASSWORD_HASH, hashedValue)
+                        .putString(PrefsUtil.PASSWORD_HASH, currentVerifier)
                         .commit();
             } catch (GeneralSecurityException | IOException e) {
                 BBLog.printStackTrace(e);
@@ -138,14 +149,25 @@ public class PasswordSetupActivity extends BaseAppCompatActivity implements AppL
             } catch (GeneralSecurityException | IOException e) {
                 throw new RuntimeException(e);
             }
-            if (hashedValue.equals(passwordHash)) {
+            UtilFunctions.AppLockVerifierVerificationResult passwordVerification =
+                    UtilFunctions.verifyAndMigrateAppLockVerifier(value, passwordHash);
+            if (passwordVerification.isVerified()) {
+                if (passwordVerification.getReplacementVerifier() != null) {
+                    try {
+                        PrefsUtil.editEncryptedPrefs()
+                                .putString(PrefsUtil.PASSWORD_HASH, passwordVerification.getReplacementVerifier())
+                                .commit();
+                    } catch (GeneralSecurityException | IOException e) {
+                        BBLog.printStackTrace(e);
+                    }
+                }
                 showError(getString(R.string.error_password_and_emergency_password_equal), 3000);
                 return;
             } else {
                 // save emergency password hash in encrypted prefs
                 try {
                     PrefsUtil.editEncryptedPrefs()
-                            .putString(PrefsUtil.EMERGENCY_PASSWORD_HASH, hashedValue)
+                            .putString(PrefsUtil.EMERGENCY_PASSWORD_HASH, currentVerifier)
                             .commit();
                 } catch (GeneralSecurityException | IOException e) {
                     BBLog.printStackTrace(e);
diff --git a/app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordSetupFragment.java b/app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordSetupFragment.java
index 9cc759d..28eeef4 100755
--- a/app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordSetupFragment.java
+++ b/app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordSetupFragment.java
@@ -292,12 +292,32 @@ public class PasswordSetupFragment extends Fragment {
             // Check if password was correct
             boolean correct = false;
             String userEnteredPin = mPasswordInput.getData();
-            String hashedInput = UtilFunctions.appLockDataHash(userEnteredPin);
             boolean emergencyUnlock = false;
             try {
-                emergencyUnlock = PrefsUtil.getEncryptedPrefs().getString(PrefsUtil.EMERGENCY_PASSWORD_HASH, "").equals(hashedInput);
-                correct = PrefsUtil.getEncryptedPrefs().getString(PrefsUtil.PASSWORD_HASH, "").equals(hashedInput) || emergencyUnlock;
+                UtilFunctions.AppLockVerifierVerificationResult emergencyResult =
+                        UtilFunctions.verifyAndMigrateAppLockVerifier(
+                                userEnteredPin,
+                                PrefsUtil.getEncryptedPrefs().getString(PrefsUtil.EMERGENCY_PASSWORD_HASH, ""));
+                UtilFunctions.AppLockVerifierVerificationResult passwordResult =
+                        UtilFunctions.verifyAndMigrateAppLockVerifier(
+                                userEnteredPin,
+                                PrefsUtil.getEncryptedPrefs().getString(PrefsUtil.PASSWORD_HASH, ""));
+                emergencyUnlock = emergencyResult.isVerified();
+                correct = passwordResult.isVerified() || emergencyUnlock;
                 if (correct) {
+                    String emergencyReplacement = emergencyResult.getReplacementVerifier();
+                    String passwordReplacement = passwordResult.getReplacementVerifier();
+                    if (emergencyReplacement != null || passwordReplacement != null) {
+                        android.content.SharedPreferences.Editor editor = PrefsUtil.editEncryptedPrefs();
+                        if (emergencyReplacement != null) {
+                            editor.putString(PrefsUtil.EMERGENCY_PASSWORD_HASH, emergencyReplacement);
+                        }
+                        if (passwordReplacement != null) {
+                            editor.putString(PrefsUtil.PASSWORD_HASH, passwordReplacement);
+                        }
+                        editor.commit();
+                    }
+
                     PrefsUtil.editPrefs().putInt(PrefsUtil.APP_NUM_UNLOCK_FAILS, 0).apply();
 
                     ((AppLockInterface) getActivity()).correctAccessDataEntered();
diff --git a/app/src/main/java/app/michaelwuensch/bitbanana/appLock/PinSetupActivity.java b/app/src/main/java/app/michaelwuensch/bitbanana/appLock/PinSetupActivity.java
index c3ebd63..64151b6 100644
--- a/app/src/main/java/app/michaelwuensch/bitbanana/appLock/PinSetupActivity.java
+++ b/app/src/main/java/app/michaelwuensch/bitbanana/appLock/PinSetupActivity.java
@@ -63,7 +63,6 @@ public class PinSetupActivity extends BaseAppCompatActivity implements AppLockIn
     }
 
     public void pinCreated(String value) {
-        String hashedValue = UtilFunctions.appLockDataHash(value);
         if (mSetupMode == ADD_EMERGENCY_PIN || mSetupMode == CHANGE_EMERGENCY_PIN) {
             String pinHash = "";
             try {
@@ -71,7 +70,7 @@ public class PinSetupActivity extends BaseAppCompatActivity implements AppLockIn
             } catch (GeneralSecurityException | IOException e) {
                 throw new RuntimeException(e);
             }
-            if (hashedValue.equals(pinHash)) {
+            if (UtilFunctions.verifyAndMigrateAppLockVerifier(value, pinHash).isVerified()) {
                 showError(getString(R.string.error_pin_and_emergency_pin_equal), 3000);
             } else {
                 showConfirmPin(value);
@@ -84,7 +83,7 @@ public class PinSetupActivity extends BaseAppCompatActivity implements AppLockIn
                 } catch (GeneralSecurityException | IOException e) {
                     throw new RuntimeException(e);
                 }
-                if (hashedValue.equals(emergencyPinHash) && !AppLockUtil.isEmergencyUnlocked) {
+                if (UtilFunctions.verifyAndMigrateAppLockVerifier(value, emergencyPinHash).isVerified() && !AppLockUtil.isEmergencyUnlocked) {
                     showError(getString(R.string.error_pin_and_emergency_pin_equal), 3000);
                 } else {
                     showConfirmPin(value);
@@ -101,7 +100,7 @@ public class PinSetupActivity extends BaseAppCompatActivity implements AppLockIn
             // save pin hash in encrypted prefs
             try {
                 PrefsUtil.editEncryptedPrefs()
-                        .putString(PrefsUtil.PIN_HASH, UtilFunctions.appLockDataHash(value))
+                        .putString(PrefsUtil.PIN_HASH, UtilFunctions.createCurrentAppLockVerifier(value))
                         .commit();
             } catch (GeneralSecurityException | IOException e) {
                 BBLog.printStackTrace(e);
@@ -144,7 +143,7 @@ public class PinSetupActivity extends BaseAppCompatActivity implements AppLockIn
             // save emergency pin hash in encrypted prefs
             try {
                 PrefsUtil.editEncryptedPrefs()
-                        .putString(PrefsUtil.EMERGENCY_PIN_HASH, UtilFunctions.appLockDataHash(value))
+                        .putString(PrefsUtil.EMERGENCY_PIN_HASH, UtilFunctions.createCurrentAppLockVerifier(value))
                         .commit();
             } catch (GeneralSecurityException | IOException e) {
                 BBLog.printStackTrace(e);
diff --git a/app/src/main/java/app/michaelwuensch/bitbanana/util/UtilFunctions.java b/app/src/main/java/app/michaelwuensch/bitbanana/util/UtilFunctions.java
index 1e91e57..8652723 100644
--- a/app/src/main/java/app/michaelwuensch/bitbanana/util/UtilFunctions.java
+++ b/app/src/main/java/app/michaelwuensch/bitbanana/util/UtilFunctions.java
@@ -18,7 +18,10 @@ import javax.crypto.spec.PBEKeySpec;
 import javax.crypto.spec.SecretKeySpec;
 
 public class UtilFunctions {
-    private static final String LOG_TAG = UtilFunctions.class.getSimpleName();
+    private static final String LOG_TAG = UtilFunctions.class.getSimpleName();    private static final String CURRENT_APP_LOCK_VERIFIER_PREFIX = "pbkdf2-sha256-v1:";
+    private static final String CURRENT_APP_LOCK_PBKDF2_ALGORITHM = "PBKDF2WithHmacSHA256";
+    private static final int CURRENT_APP_LOCK_PBKDF2_ITERATIONS = 10000;
+    private static final int CURRENT_APP_LOCK_PBKDF2_BYTES = 32;
 
     public static String sha256Hash(String data) {
         try {
@@ -88,11 +91,106 @@ public class UtilFunctions {
         }
     }
 
+    /**
+     * Derives the unmarked verifier format used by existing installations.
+     * New verifiers must be created through createCurrentAppLockVerifier instead.
+     */
     private static byte[] encodePbkdf2(char[] password, byte[] salt, int iterations, int bytes)
             throws NoSuchAlgorithmException, InvalidKeySpecException {
         PBEKeySpec spec = new PBEKeySpec(password, salt, iterations, bytes * 8);
-        SecretKeyFactory skf = SecretKeyFactory.getInstance("PBKDF2WithHmacSHA1");
-        return skf.generateSecret(spec).getEncoded();
+        try {
+            SecretKeyFactory skf = SecretKeyFactory.getInstance("PBKDF2WithHmacSHA1");
+            return skf.generateSecret(spec).getEncoded();
+        } finally {
+            spec.clearPassword();
+        }
+    }
+    private static byte[] encodeCurrentAppLockVerifier(char[] password, byte[] salt)
+            throws NoSuchAlgorithmException, InvalidKeySpecException {
+        PBEKeySpec spec = new PBEKeySpec(password, salt, CURRENT_APP_LOCK_PBKDF2_ITERATIONS,
+                CURRENT_APP_LOCK_PBKDF2_BYTES * 8);
+        try {
+            SecretKeyFactory skf = SecretKeyFactory.getInstance(CURRENT_APP_LOCK_PBKDF2_ALGORITHM);
+            return skf.generateSecret(spec).getEncoded();
+        } finally {
+            spec.clearPassword();
+        }
+    }
+
+    /**
+     * Creates the marked verifier representation for a newly configured app-lock secret.
+     */
+    public static String createCurrentAppLockVerifier(String data) {
+        try {
+            byte[] hash = encodeCurrentAppLockVerifier(data.toCharArray(),
+                    getAppSalt().getBytes(StandardCharsets.UTF_8));
+            return CURRENT_APP_LOCK_VERIFIER_PREFIX + HexUtil.bytesToHex(hash);
+        } catch (NoSuchAlgorithmException | InvalidKeySpecException e) {
+            throw new RuntimeException("Couldn't encode app lock data with PBKDF2", e);
+        }
+    }
+
+    /**
+     * Verifies either a marked current verifier or an unmarked legacy verifier. A successful
+     * legacy verification supplies the marked replacement that must be persisted atomically with
+     * the existing verifier value; a successful marked verification and every failed verification
+     * supply no replacement.
+     */
+    public static AppLockVerifierVerificationResult verifyAndMigrateAppLockVerifier(
+            String data, String storedVerifier) {
+        if (storedVerifier == null) {
+            return AppLockVerifierVerificationResult.failed();
+        }
+
+        if (storedVerifier.startsWith(CURRENT_APP_LOCK_VERIFIER_PREFIX)) {
+            String currentVerifier = createCurrentAppLockVerifier(data);
+            return constantTimeEquals(currentVerifier, storedVerifier)
+                    ? AppLockVerifierVerificationResult.verifiedWithoutReplacement()
+                    : AppLockVerifierVerificationResult.failed();
+        }
+
+        if (!constantTimeEquals(appLockDataHash(data), storedVerifier)) {
+            return AppLockVerifierVerificationResult.failed();
+        }
+
+        return AppLockVerifierVerificationResult.verifiedWithReplacement(
+                createCurrentAppLockVerifier(data));
+    }
+
+    private static boolean constantTimeEquals(String expected, String actual) {
+        return MessageDigest.isEqual(expected.getBytes(StandardCharsets.UTF_8),
+                actual.getBytes(StandardCharsets.UTF_8));
+    }
+
+    public static final class AppLockVerifierVerificationResult {
+        private final boolean verified;
+        private final String replacementVerifier;
+
+        private AppLockVerifierVerificationResult(boolean verified, String replacementVerifier) {
+            this.verified = verified;
+            this.replacementVerifier = replacementVerifier;
+        }
+
+        private static AppLockVerifierVerificationResult failed() {
+            return new AppLockVerifierVerificationResult(false, null);
+        }
+
+        private static AppLockVerifierVerificationResult verifiedWithoutReplacement() {
+            return new AppLockVerifierVerificationResult(true, null);
+        }
+
+        private static AppLockVerifierVerificationResult verifiedWithReplacement(
+                String replacementVerifier) {
+            return new AppLockVerifierVerificationResult(true, replacementVerifier);
+        }
+
+        public boolean isVerified() {
+            return verified;
+        }
+
+        public String getReplacementVerifier() {
+            return replacementVerifier;
+        }
     }
 
     public static String getQueryParam(URL url, String parameter) {
````
