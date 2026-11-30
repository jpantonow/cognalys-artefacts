<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Select key derivation by Android API level

**Repository:** `thuryn/your-local-weather`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `e2654a54d12a` |
| Solution revision | `ba080eac3f` |
| Preview status | `READY_FOR_PUBLICATION_WITH_NOTES` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `ac323db5924999870792a7972b257f319a8b5fa0` |

**Notes before approving** (for you; not part of the pull request):

- runtime_behavior: Verify that the selected allowlisted algorithm is available and derives a nonempty value on supported Android versions and providers. The existing exception path writes an empty string if acquisition or derivation fails; the pipeline does not run device tests.
- Verify on supported Android versions and providers, including the oldest supported deployment, that PBKDF2WithHmacSHA256 is available and derives a nonempty value. The existing failure path writes an empty string.

This draft was generated for review and passed every check after validation; it is recommended for publication with the notes below. Read the diff, then authorize this exact finding with:

```bash
--approve-reviewed-finding e2654a54d12a
```

Notes from the verdict after validation:

- runtime_behavior: Verify that the selected allowlisted algorithm is available and derives a nonempty value on supported Android versions and providers. The existing exception path writes an empty string if acquisition or derivation fails; the pipeline does not run device tests.
- Verify on supported Android versions and providers, including the oldest supported deployment, that PBKDF2WithHmacSHA256 is available and derives a nonempty value. The existing failure path writes an empty string.

---

In `GeneralPreferenceFragment.encryptKey`, the app derives a 128-bit value from the input key and a random salt, then returns it as hex. RVSec reports that `SecretKeyFactory.getInstance` uses `PBKDF2WithHmacSHA1`, which is not among its accepted algorithms.

I use `PBKDF2WithHmacSHA256` with 100,000 iterations on API 26 and later. Older devices retain `PBKDF2WithHmacSHA1` and 65,536 iterations for platform compatibility. The salt generation, output length and hex encoding remain unchanged.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/org/thosp/yourlocalweather/settings/fragments/GeneralPreferenceFragment.java` — `Build`

````java
import android.os.Build;
import android.os.Bundle;
````

#### `app/src/main/java/org/thosp/yourlocalweather/settings/fragments/GeneralPreferenceFragment.java` — `CURRENT_ITERATIONS`

````java
    private static final String TAG = "GeneralPreferenceFragment";
    private static final int CURRENT_ITERATIONS = 100000;
````

#### `app/src/main/java/org/thosp/yourlocalweather/settings/fragments/GeneralPreferenceFragment.java` — `encryptKey`

````java
    private String encryptKey(String key) {
        try {
            SecureRandom random = new SecureRandom();
            byte[] salt = new byte[16];
            random.nextBytes(salt);

            KeySpec spec = new PBEKeySpec(key.toCharArray(), salt,
                    Build.VERSION.SDK_INT >= Build.VERSION_CODES.O ? CURRENT_ITERATIONS : 65536, 128);
            SecretKeyFactory factory = SecretKeyFactory.getInstance(
                    Build.VERSION.SDK_INT >= Build.VERSION_CODES.O ? "PBKDF2WithHmacSHA256" : "PBKDF2WithHmacSHA1");
            byte[] hash = factory.generateSecret(spec).getEncoded();

            StringBuffer hexString = new StringBuffer();
            for (int i = 0; i < hash.length; i++) {
                String h = Integer.toHexString(0xFF & hash[i]);
                while (h.length() < 2)
                    h = "0" + h;
                hexString.append(h);
            }
            return hexString.toString();
        } catch (NoSuchAlgorithmException | InvalidKeySpecException e) {
            e.printStackTrace();
        }
        return "";
    }
````

### Unified diff

````diff
diff --git a/app/src/main/java/org/thosp/yourlocalweather/settings/fragments/GeneralPreferenceFragment.java b/app/src/main/java/org/thosp/yourlocalweather/settings/fragments/GeneralPreferenceFragment.java
index 4c47f0b..12f0d8b 100644
--- a/app/src/main/java/org/thosp/yourlocalweather/settings/fragments/GeneralPreferenceFragment.java
+++ b/app/src/main/java/org/thosp/yourlocalweather/settings/fragments/GeneralPreferenceFragment.java
@@ -6,6 +6,7 @@ import android.content.Context;
 import android.content.Intent;
 import android.content.SharedPreferences;
 import android.content.res.Resources;
+import android.os.Build;
 import android.os.Bundle;
 import android.preference.PreferenceManager;
 import android.util.TypedValue;
@@ -44,6 +45,7 @@ public class GeneralPreferenceFragment extends PreferenceFragmentCompat implemen
         SharedPreferences.OnSharedPreferenceChangeListener {
 
     private static final String TAG = "GeneralPreferenceFragment";
+    private static final int CURRENT_ITERATIONS = 100000;
 
     private final String[] SUMMARIES_TO_UPDATE = {
             Constants.KEY_PREF_HIDE_DESCRIPTION,
@@ -157,8 +159,10 @@ public class GeneralPreferenceFragment extends PreferenceFragmentCompat implemen
             byte[] salt = new byte[16];
             random.nextBytes(salt);
 
-            KeySpec spec = new PBEKeySpec(key.toCharArray(), salt, 65536, 128);
-            SecretKeyFactory factory = SecretKeyFactory.getInstance("PBKDF2WithHmacSHA1");
+            KeySpec spec = new PBEKeySpec(key.toCharArray(), salt,
+                    Build.VERSION.SDK_INT >= Build.VERSION_CODES.O ? CURRENT_ITERATIONS : 65536, 128);
+            SecretKeyFactory factory = SecretKeyFactory.getInstance(
+                    Build.VERSION.SDK_INT >= Build.VERSION_CODES.O ? "PBKDF2WithHmacSHA256" : "PBKDF2WithHmacSHA1");
             byte[] hash = factory.generateSecret(spec).getEncoded();
 
             StringBuffer hexString = new StringBuffer();
````
