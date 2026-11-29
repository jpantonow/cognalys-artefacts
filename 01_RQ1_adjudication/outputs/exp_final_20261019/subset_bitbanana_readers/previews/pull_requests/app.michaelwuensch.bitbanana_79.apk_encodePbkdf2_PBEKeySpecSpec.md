<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use 10,000 PBKDF2 iterations for app-lock verifiers

**Repository:** `michaelWuensch/BitBanana`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `53c35a191a23` |
| Solution revision | `b4fd0690ee` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `e6cf9fbf98bda6b1777ba5757873445a49967f96` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 53c35a191a23
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## Summary

Affects `UtilFunctions.encodePbkdf2` in `app/src/main/java/app/michaelwuensch/bitbanana/util/UtilFunctions.java`.

I found that app-lock verifier creation uses 5,000 iterations in `PBEKeySpec`. This is below the analysis tool’s `PBEKeySpecSpec` rule, which requires an iteration count of at least 10,000.

I changed new verifiers to use marked `PBKDF2WithHmacSHA256` data with fixed 10,000-iteration parameters. I retained exact legacy verification for unmarked 5,000-iteration verifiers and replace them only after successful verification, including normal and emergency entries. Marked verifiers are checked through the new path, failed checks leave stored data unchanged, and `PBEKeySpec` passwords are cleared after use.

I found this while running the app under RVSec, a runtime-verification tool that watches the app's calls to the Java cryptography and TLS APIs and checks each sequence of calls against usage rules written in CrySL. `PBEKeySpecSpec` is the rule this code did not satisfy.

## How was this tested?

- No automated test was added in this change
- [x] Project compiles successfully (`assembleDebug`)

---

*I'm an undergraduate Computer Engineering student at the University of Brasília (UnB); this contribution is part of a research project on the analysis of Android apps, and I'm happy to adjust it to match the project's conventions.*
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/app/michaelwuensch/bitbanana/util/UtilFunctions.java` — `app-lock verifier derivation constants`

````java
    private static final String LOG_TAG = UtilFunctions.class.getSimpleName();
    private static final String APP_LOCK_VERIFIER_MARKER = "pbkdf2$";
    private static final String CURRENT_APP_LOCK_VERIFIER_PREFIX = "pbkdf2$sha256$10000$";
    private static final String LEGACY_PBKDF2_ALGORITHM = "PBKDF2WithHmacSHA1";
    private static final int LEGACY_PBKDF2_ITERATIONS = 5000;
    private static final String CURRENT_PBKDF2_ALGORITHM = "PBKDF2WithHmacSHA256";
    private static final int CURRENT_PBKDF2_ITERATIONS = 10000;
    private static final int APP_LOCK_VERIFIER_BYTES = 32;
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/util/UtilFunctions.java` — `appLockDataHash, app-lock verifier verification/migration helpers, and derivePbkdf2`

````java
    // Used for password and PIN
    public static String appLockDataHash(String data) {
        try {
            return createCurrentAppLockVerifier(data);
        } catch (NoSuchAlgorithmException | InvalidKeySpecException e) {
            throw new RuntimeException("Couldn't encode app lock data with PBKDF2", e);
        }
    }

    /**
     * Verifies a stored app-lock verifier and returns a replacement only after a successful
     * legacy verification. Callers must persist a non-null replacement in the same preference
     * entry after accepting the unlock.
     */
    public static AppLockVerifierResult verifyAndMigrateAppLockVerifier(String data,
                                                                         String storedVerifier) {
        if (data == null || storedVerifier == null) {
            return AppLockVerifierResult.failed();
        }

        try {
            if (isMarkedAppLockVerifier(storedVerifier)) {
                byte[] storedHash = parseCurrentAppLockVerifier(storedVerifier);
                if (storedHash == null) {
                    return AppLockVerifierResult.failed();
                }
                byte[] calculatedHash = derivePbkdf2(data.toCharArray(),
                        getAppSalt().getBytes(), CURRENT_PBKDF2_ALGORITHM,
                        CURRENT_PBKDF2_ITERATIONS, APP_LOCK_VERIFIER_BYTES);
                return MessageDigest.isEqual(storedHash, calculatedHash)
                        ? AppLockVerifierResult.verified(null)
                        : AppLockVerifierResult.failed();
            }

            byte[] storedHash = parseHex(storedVerifier);
            if (storedHash == null || storedHash.length != APP_LOCK_VERIFIER_BYTES) {
                return AppLockVerifierResult.failed();
            }
            byte[] calculatedHash = derivePbkdf2(data.toCharArray(), getAppSalt().getBytes(),
                    LEGACY_PBKDF2_ALGORITHM, LEGACY_PBKDF2_ITERATIONS,
                    APP_LOCK_VERIFIER_BYTES);
            if (!MessageDigest.isEqual(storedHash, calculatedHash)) {
                return AppLockVerifierResult.failed();
            }
            return AppLockVerifierResult.verified(createCurrentAppLockVerifier(data));
        } catch (NoSuchAlgorithmException | InvalidKeySpecException e) {
            throw new IllegalStateException("Couldn't verify app lock data with PBKDF2", e);
        }
    }

    /** Returns whether a value carries an app-lock verifier version marker. */
    public static boolean isMarkedAppLockVerifier(String storedVerifier) {
        return storedVerifier != null && storedVerifier.startsWith(APP_LOCK_VERIFIER_MARKER);
    }

    static String legacyAppLockDataHashForTesting(String data) {
        try {
            byte[] hash = derivePbkdf2(data.toCharArray(), getAppSalt().getBytes(),
                    LEGACY_PBKDF2_ALGORITHM, LEGACY_PBKDF2_ITERATIONS,
                    APP_LOCK_VERIFIER_BYTES);
            return HexUtil.bytesToHex(hash);
        } catch (NoSuchAlgorithmException | InvalidKeySpecException e) {
            throw new RuntimeException("Couldn't encode legacy app lock data with PBKDF2", e);
        }
    }

    private static String createCurrentAppLockVerifier(String data)
            throws NoSuchAlgorithmException, InvalidKeySpecException {
        byte[] hash = derivePbkdf2(data.toCharArray(), getAppSalt().getBytes(),
                CURRENT_PBKDF2_ALGORITHM, CURRENT_PBKDF2_ITERATIONS,
                APP_LOCK_VERIFIER_BYTES);
        return CURRENT_APP_LOCK_VERIFIER_PREFIX + HexUtil.bytesToHex(hash);
    }

    private static byte[] parseCurrentAppLockVerifier(String storedVerifier) {
        if (!storedVerifier.startsWith(CURRENT_APP_LOCK_VERIFIER_PREFIX)) {
            return null;
        }
        byte[] hash = parseHex(storedVerifier.substring(CURRENT_APP_LOCK_VERIFIER_PREFIX.length()));
        return hash != null && hash.length == APP_LOCK_VERIFIER_BYTES ? hash : null;
    }

    private static byte[] parseHex(String value) {
        if (value == null || (value.length() & 1) != 0) {
            return null;
        }
        byte[] result = new byte[value.length() / 2];
        for (int i = 0; i < value.length(); i += 2) {
            int high = Character.digit(value.charAt(i), 16);
            int low = Character.digit(value.charAt(i + 1), 16);
            if (high < 0 || low < 0) {
                return null;
            }
            result[i / 2] = (byte) ((high << 4) | low);
        }
        return result;
    }

    public static final class AppLockVerifierResult {
        private final boolean verified;
        private final String migratedVerifier;

        private AppLockVerifierResult(boolean verified, String migratedVerifier) {
            this.verified = verified;
            this.migratedVerifier = migratedVerifier;
        }

        private static AppLockVerifierResult failed() {
            return new AppLockVerifierResult(false, null);
        }

        private static AppLockVerifierResult verified(String migratedVerifier) {
            return new AppLockVerifierResult(true, migratedVerifier);
        }

        public boolean isVerified() {
            return verified;
        }

        /**
         * Returns the marked current verifier to persist after a successful legacy check, or
         * null when verification failed or the stored verifier was already current.
         */
        public String getMigratedVerifier() {
            return migratedVerifier;
        }
    }

    public static String getAppSalt() {

        try {
            if (!PrefsUtil.getEncryptedPrefs().contains(PrefsUtil.RANDOM_SOURCE)) {
                createRandomSource();
            }
        } catch (GeneralSecurityException | IOException e) {
            BBLog.printStackTrace(e);
        }
        String salt = "";
        try {
            String decrypted = PrefsUtil.getEncryptedPrefs().getString(PrefsUtil.RANDOM_SOURCE, "");
            salt = "BitBanana" + decrypted;
        } catch (Exception e) {
            BBLog.printStackTrace(e);
        }

        return salt;
    }

    public static void createRandomSource() {
        try {
            SecureRandom random = new SecureRandom();
            int randomNumber = random.nextInt();
            PrefsUtil.editEncryptedPrefs().putString(PrefsUtil.RANDOM_SOURCE, String.valueOf(randomNumber)).commit();
        } catch (Exception e) {
            BBLog.printStackTrace(e);
        }
    }

    private static byte[] derivePbkdf2(char[] password, byte[] salt, String algorithm,
                                       int iterations, int bytes)
            throws NoSuchAlgorithmException, InvalidKeySpecException {
        PBEKeySpec spec = new PBEKeySpec(password, salt, iterations, bytes * 8);
        try {
            SecretKeyFactory skf = SecretKeyFactory.getInstance(algorithm);
            return skf.generateSecret(spec).getEncoded();
        } finally {
            spec.clearPassword();
        }
    }
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordEntryActivity.java` — `onContinueClicked`

````java
    public void onContinueClicked() {
        // Ensure app lock delay is enforced even if Android Software Keyboard is used to get here...
        long remainingDelay = AppLockUtil.getRemainingUnlockDelayMillis(mNumFails);
        if (remainingDelay > 0) {
            Toast.makeText(this, AppLockUtil.getUnlockDelayMessage(this, remainingDelay), Toast.LENGTH_LONG).show();
            return;
        }

        String enteredPassword = mPasswordInput.getData();
        if (enteredPassword == null || enteredPassword.isEmpty()) {
            Toast.makeText(this, getString(R.string.backup_data_password_empty), Toast.LENGTH_SHORT).show();
            return;
        }

        UtilFunctions.AppLockVerifierResult emergencyVerification = null;
        UtilFunctions.AppLockVerifierResult passwordVerification = null;
        try {
            emergencyVerification = UtilFunctions.verifyAndMigrateAppLockVerifier(
                    enteredPassword,
                    PrefsUtil.getEncryptedPrefs().getString(PrefsUtil.EMERGENCY_PASSWORD_HASH, ""));
            passwordVerification = UtilFunctions.verifyAndMigrateAppLockVerifier(
                    enteredPassword,
                    PrefsUtil.getEncryptedPrefs().getString(PrefsUtil.PASSWORD_HASH, ""));
        } catch (GeneralSecurityException | IOException e) {
            BBLog.printStackTrace(e);
        }
        boolean emergencyUnlock = emergencyVerification != null && emergencyVerification.isVerified();
        boolean correct = (passwordVerification != null && passwordVerification.isVerified()) || emergencyUnlock;

        if (correct) {
            if (emergencyVerification != null) {
                String migratedEmergencyVerifier = emergencyVerification.getMigratedVerifier();
                if (migratedEmergencyVerifier != null) {
                    PrefsUtil.editEncryptedPrefs().putString(PrefsUtil.EMERGENCY_PASSWORD_HASH, migratedEmergencyVerifier).apply();
                }
            }
            if (passwordVerification != null) {
                String migratedPasswordVerifier = passwordVerification.getMigratedVerifier();
                if (migratedPasswordVerifier != null) {
                    PrefsUtil.editEncryptedPrefs().putString(PrefsUtil.PASSWORD_HASH, migratedPasswordVerifier).apply();
                }
            }

            TimeOutUtil.getInstance().setUnlocked();
            AppLockUtil.isEmergencyUnlocked = emergencyUnlock;

            PrefsUtil.editPrefs().putInt(PrefsUtil.APP_NUM_UNLOCK_FAILS, 0)
                    .putBoolean(PrefsUtil.BIOMETRICS_PREFERRED, false).apply();

            if (!emergencyUnlock)
                BiometricUtil.onAppLockCredentialVerified();

            if (emergencyUnlock && PrefsUtil.getEmergencyUnlockMode().equals("erase"))
                AppLockUtil.emergencyClearAll();

            if (mClearHistory || emergencyUnlock || (BackendManager.getCurrentBackendConfig() != null && !PrefsUtil.getCurrentBackendConfig().equals(BackendManager.getCurrentBackendConfig().getId()))) {
                Intent intent = new Intent(PasswordEntryActivity.this, HomeActivity.class);
                intent.addFlags(Intent.FLAG_ACTIVITY_CLEAR_TASK | Intent.FLAG_ACTIVITY_NEW_TASK);
                startActivity(intent);
                AppLockUtil.isLockScreenShown = false;
            } else {
                AppLockUtil.isLockScreenShown = false;
                finish();
            }
        } else {
            mNumFails++;

            PrefsUtil.editPrefs().putInt(PrefsUtil.APP_NUM_UNLOCK_FAILS, mNumFails).apply();

            final Animation animShake = AnimationUtils.loadAnimation(this, R.anim.shake);
            View view = findViewById(R.id.rootPasswordInputLayout);
            view.startAnimation(animShake);
            mVibrator.vibrate(RefConstants.VIBRATE_LONG);

            // Start the input delay if required. It is persisted, this way the delay is also enforced upon app restart.
            long delay = AppLockUtil.registerFailedUnlockAttempt(mNumFails);
            if (delay > 0) {
                Toast.makeText(this, AppLockUtil.getUnlockDelayMessage(this, delay), Toast.LENGTH_LONG).show();
                disableContinueButtonFor(delay);
            } else {
                Toast.makeText(this, R.string.error_wrong_password, Toast.LENGTH_SHORT).show();
            }
        }
    }
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordEntryActivity.java` — `onContinueClicked`

````java
                if (migratedEmergencyVerifier != null) {
                    try {
                        PrefsUtil.editEncryptedPrefs().putString(PrefsUtil.EMERGENCY_PASSWORD_HASH, migratedEmergencyVerifier).apply();
                    } catch (GeneralSecurityException | IOException e) {
                        BBLog.printStackTrace(e);
                    }
                }
````

#### `app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordEntryActivity.java` — `onContinueClicked`

````java
                if (migratedPasswordVerifier != null) {
                    try {
                        PrefsUtil.editEncryptedPrefs().putString(PrefsUtil.PASSWORD_HASH, migratedPasswordVerifier).apply();
                    } catch (GeneralSecurityException | IOException e) {
                        BBLog.printStackTrace(e);
                    }
                }
````

### Unified diff

````diff
diff --git a/app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordEntryActivity.java b/app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordEntryActivity.java
index f420ea7..cdcdef3 100755
--- a/app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordEntryActivity.java
+++ b/app/src/main/java/app/michaelwuensch/bitbanana/appLock/PasswordEntryActivity.java
@@ -217,21 +217,49 @@ public class PasswordEntryActivity extends BaseAppCompatActivity {
             return;
         }
 
-        if (mPasswordInput.getData() == null || mPasswordInput.getData().isEmpty()) {
+        String enteredPassword = mPasswordInput.getData();
+        if (enteredPassword == null || enteredPassword.isEmpty()) {
             Toast.makeText(this, getString(R.string.backup_data_password_empty), Toast.LENGTH_SHORT).show();
             return;
         }
-        // Check if password was correct
-        String hashedInput = UtilFunctions.appLockDataHash(mPasswordInput.getData());
-        boolean correct = false;
-        boolean emergencyUnlock = false;
+
+        UtilFunctions.AppLockVerifierResult emergencyVerification = null;
+        UtilFunctions.AppLockVerifierResult passwordVerification = null;
         try {
-            emergencyUnlock = PrefsUtil.getEncryptedPrefs().getString(PrefsUtil.EMERGENCY_PASSWORD_HASH, "").equals(hashedInput);
-            correct = PrefsUtil.getEncryptedPrefs().getString(PrefsUtil.PASSWORD_HASH, "").equals(hashedInput) || emergencyUnlock;
+            emergencyVerification = UtilFunctions.verifyAndMigrateAppLockVerifier(
+                    enteredPassword,
+                    PrefsUtil.getEncryptedPrefs().getString(PrefsUtil.EMERGENCY_PASSWORD_HASH, ""));
+            passwordVerification = UtilFunctions.verifyAndMigrateAppLockVerifier(
+                    enteredPassword,
+                    PrefsUtil.getEncryptedPrefs().getString(PrefsUtil.PASSWORD_HASH, ""));
         } catch (GeneralSecurityException | IOException e) {
             BBLog.printStackTrace(e);
         }
+        boolean emergencyUnlock = emergencyVerification != null && emergencyVerification.isVerified();
+        boolean correct = (passwordVerification != null && passwordVerification.isVerified()) || emergencyUnlock;
+
         if (correct) {
+            if (emergencyVerification != null) {
+                String migratedEmergencyVerifier = emergencyVerification.getMigratedVerifier();
+                if (migratedEmergencyVerifier != null) {
+                    try {
+                        PrefsUtil.editEncryptedPrefs().putString(PrefsUtil.EMERGENCY_PASSWORD_HASH, migratedEmergencyVerifier).apply();
+                    } catch (GeneralSecurityException | IOException e) {
+                        BBLog.printStackTrace(e);
+                    }
+                }
+            }
+            if (passwordVerification != null) {
+                String migratedPasswordVerifier = passwordVerification.getMigratedVerifier();
+                if (migratedPasswordVerifier != null) {
+                    try {
+                        PrefsUtil.editEncryptedPrefs().putString(PrefsUtil.PASSWORD_HASH, migratedPasswordVerifier).apply();
+                    } catch (GeneralSecurityException | IOException e) {
+                        BBLog.printStackTrace(e);
+                    }
+                }
+            }
+
             TimeOutUtil.getInstance().setUnlocked();
             AppLockUtil.isEmergencyUnlocked = emergencyUnlock;
 
diff --git a/app/src/main/java/app/michaelwuensch/bitbanana/util/UtilFunctions.java b/app/src/main/java/app/michaelwuensch/bitbanana/util/UtilFunctions.java
index 1e91e57..f86f549 100644
--- a/app/src/main/java/app/michaelwuensch/bitbanana/util/UtilFunctions.java
+++ b/app/src/main/java/app/michaelwuensch/bitbanana/util/UtilFunctions.java
@@ -19,6 +19,13 @@ import javax.crypto.spec.SecretKeySpec;
 
 public class UtilFunctions {
     private static final String LOG_TAG = UtilFunctions.class.getSimpleName();
+    private static final String APP_LOCK_VERIFIER_MARKER = "pbkdf2$";
+    private static final String CURRENT_APP_LOCK_VERIFIER_PREFIX = "pbkdf2$sha256$10000$";
+    private static final String LEGACY_PBKDF2_ALGORITHM = "PBKDF2WithHmacSHA1";
+    private static final int LEGACY_PBKDF2_ITERATIONS = 5000;
+    private static final String CURRENT_PBKDF2_ALGORITHM = "PBKDF2WithHmacSHA256";
+    private static final int CURRENT_PBKDF2_ITERATIONS = 10000;
+    private static final int APP_LOCK_VERIFIER_BYTES = 32;
 
     public static String sha256Hash(String data) {
         try {
@@ -47,15 +54,130 @@ public class UtilFunctions {
 
     // Used for password and PIN
     public static String appLockDataHash(String data) {
-        //HmacSHA1 with PBKDF2 and AppSalt
-        byte[] hash = new byte[0];
         try {
-            hash = encodePbkdf2(data.toCharArray(), getAppSalt().getBytes(), RefConstants.NUM_HASH_ITERATIONS, 32);
+            return createCurrentAppLockVerifier(data);
         } catch (NoSuchAlgorithmException | InvalidKeySpecException e) {
             throw new RuntimeException("Couldn't encode app lock data with PBKDF2", e);
         }
+    }
+
+    /**
+     * Verifies a stored app-lock verifier and returns a replacement only after a successful
+     * legacy verification. Callers must persist a non-null replacement in the same preference
+     * entry after accepting the unlock.
+     */
+    public static AppLockVerifierResult verifyAndMigrateAppLockVerifier(String data,
+                                                                         String storedVerifier) {
+        if (data == null || storedVerifier == null) {
+            return AppLockVerifierResult.failed();
+        }
+
+        try {
+            if (isMarkedAppLockVerifier(storedVerifier)) {
+                byte[] storedHash = parseCurrentAppLockVerifier(storedVerifier);
+                if (storedHash == null) {
+                    return AppLockVerifierResult.failed();
+                }
+                byte[] calculatedHash = derivePbkdf2(data.toCharArray(),
+                        getAppSalt().getBytes(), CURRENT_PBKDF2_ALGORITHM,
+                        CURRENT_PBKDF2_ITERATIONS, APP_LOCK_VERIFIER_BYTES);
+                return MessageDigest.isEqual(storedHash, calculatedHash)
+                        ? AppLockVerifierResult.verified(null)
+                        : AppLockVerifierResult.failed();
+            }
 
-        return HexUtil.bytesToHex(hash);
+            byte[] storedHash = parseHex(storedVerifier);
+            if (storedHash == null || storedHash.length != APP_LOCK_VERIFIER_BYTES) {
+                return AppLockVerifierResult.failed();
+            }
+            byte[] calculatedHash = derivePbkdf2(data.toCharArray(), getAppSalt().getBytes(),
+                    LEGACY_PBKDF2_ALGORITHM, LEGACY_PBKDF2_ITERATIONS,
+                    APP_LOCK_VERIFIER_BYTES);
+            if (!MessageDigest.isEqual(storedHash, calculatedHash)) {
+                return AppLockVerifierResult.failed();
+            }
+            return AppLockVerifierResult.verified(createCurrentAppLockVerifier(data));
+        } catch (NoSuchAlgorithmException | InvalidKeySpecException e) {
+            throw new IllegalStateException("Couldn't verify app lock data with PBKDF2", e);
+        }
+    }
+
+    /** Returns whether a value carries an app-lock verifier version marker. */
+    public static boolean isMarkedAppLockVerifier(String storedVerifier) {
+        return storedVerifier != null && storedVerifier.startsWith(APP_LOCK_VERIFIER_MARKER);
+    }
+
+    static String legacyAppLockDataHashForTesting(String data) {
+        try {
+            byte[] hash = derivePbkdf2(data.toCharArray(), getAppSalt().getBytes(),
+                    LEGACY_PBKDF2_ALGORITHM, LEGACY_PBKDF2_ITERATIONS,
+                    APP_LOCK_VERIFIER_BYTES);
+            return HexUtil.bytesToHex(hash);
+        } catch (NoSuchAlgorithmException | InvalidKeySpecException e) {
+            throw new RuntimeException("Couldn't encode legacy app lock data with PBKDF2", e);
+        }
+    }
+
+    private static String createCurrentAppLockVerifier(String data)
+            throws NoSuchAlgorithmException, InvalidKeySpecException {
+        byte[] hash = derivePbkdf2(data.toCharArray(), getAppSalt().getBytes(),
+                CURRENT_PBKDF2_ALGORITHM, CURRENT_PBKDF2_ITERATIONS,
+                APP_LOCK_VERIFIER_BYTES);
+        return CURRENT_APP_LOCK_VERIFIER_PREFIX + HexUtil.bytesToHex(hash);
+    }
+
+    private static byte[] parseCurrentAppLockVerifier(String storedVerifier) {
+        if (!storedVerifier.startsWith(CURRENT_APP_LOCK_VERIFIER_PREFIX)) {
+            return null;
+        }
+        byte[] hash = parseHex(storedVerifier.substring(CURRENT_APP_LOCK_VERIFIER_PREFIX.length()));
+        return hash != null && hash.length == APP_LOCK_VERIFIER_BYTES ? hash : null;
+    }
+
+    private static byte[] parseHex(String value) {
+        if (value == null || (value.length() & 1) != 0) {
+            return null;
+        }
+        byte[] result = new byte[value.length() / 2];
+        for (int i = 0; i < value.length(); i += 2) {
+            int high = Character.digit(value.charAt(i), 16);
+            int low = Character.digit(value.charAt(i + 1), 16);
+            if (high < 0 || low < 0) {
+                return null;
+            }
+            result[i / 2] = (byte) ((high << 4) | low);
+        }
+        return result;
+    }
+
+    public static final class AppLockVerifierResult {
+        private final boolean verified;
+        private final String migratedVerifier;
+
+        private AppLockVerifierResult(boolean verified, String migratedVerifier) {
+            this.verified = verified;
+            this.migratedVerifier = migratedVerifier;
+        }
+
+        private static AppLockVerifierResult failed() {
+            return new AppLockVerifierResult(false, null);
+        }
+
+        private static AppLockVerifierResult verified(String migratedVerifier) {
+            return new AppLockVerifierResult(true, migratedVerifier);
+        }
+
+        public boolean isVerified() {
+            return verified;
+        }
+
+        /**
+         * Returns the marked current verifier to persist after a successful legacy check, or
+         * null when verification failed or the stored verifier was already current.
+         */
+        public String getMigratedVerifier() {
+            return migratedVerifier;
+        }
     }
 
     public static String getAppSalt() {
@@ -88,11 +210,16 @@ public class UtilFunctions {
         }
     }
 
-    private static byte[] encodePbkdf2(char[] password, byte[] salt, int iterations, int bytes)
+    private static byte[] derivePbkdf2(char[] password, byte[] salt, String algorithm,
+                                       int iterations, int bytes)
             throws NoSuchAlgorithmException, InvalidKeySpecException {
         PBEKeySpec spec = new PBEKeySpec(password, salt, iterations, bytes * 8);
-        SecretKeyFactory skf = SecretKeyFactory.getInstance("PBKDF2WithHmacSHA1");
-        return skf.generateSecret(spec).getEncoded();
+        try {
+            SecretKeyFactory skf = SecretKeyFactory.getInstance(algorithm);
+            return skf.generateSecret(spec).getEncoded();
+        } finally {
+            spec.clearPassword();
+        }
     }
 
     public static String getQueryParam(URL url, String parameter) {
````
