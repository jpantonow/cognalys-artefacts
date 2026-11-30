<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use PBKDF2WithHmacSHA256 for weather token keys

**Repository:** `thuryn/your-local-weather`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `e2654a54d12a` |
| Solution revision | `421dc66ab7` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `658bcd3fbc409739ebfcfaa44a733f0cbdb8a011` |

**Notes before approving** (for you; not part of the pull request):

- Maintainer decision: Confirm every reader or external contract for KEY_PREF_WEATHER_INITIAL_TOKEN accepts values newly derived with PBKDF2WithHmacSHA256 and 100000 iterations, or approve and define a reader-supported compatibility/migration strategy before publishing this direct writer replacement.
- Maintainer decision: SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256") is available in Android's platform providers only from API 26, but this module's minSdk is 23 and the app bundles no provider: on API 23-25 the call throws NoSuchAlgorithmException. Keep the new algorithm behind `Build.VERSION.SDK_INT >= 26` and the existing behaviour below that level (data written by the old path must keep reading there), or keep the change as it is and say that it needs minSdk 26, a decision for the maintainer.
- `ALGORITHM_ABOVE_MIN_SDK`: SecretKeyFactory PBKDF2WithHmacSHA256: API 26+; minSdk 23
- compatibility_contract: A reviewer must confirm that the patched value remains usable by every established local reader and any external consumer, or approve a versioned migration that preserves legacy records. Gradle build, unit tests, androidTest compilation, and source-level predicate recheck cannot establish an unexamined persisted-data or external-service contract.
- compatibility_contract: A compliant replacement changes the value written under KEY_PREF_WEATHER_INITIAL_TOKEN. The supplied scope does not establish whether existing persisted values must remain readable or whether a server, protocol, or other application computes or expects the SHA-1-derived value. Consequently, the pipeline cannot safely select between an app-local versioned migration and preserving an external contract.
- Before publication, establish every reader of Constants.KEY_PREF_WEATHER_INITIAL_TOKEN and determine whether the hexadecimal value is only app-local or is consumed by a server, protocol, restore/import path, or another application (C-006, C-007, C-008).
- Before publication, confirm that replacing the derivation used for newly written values does not make existing values unusable. If existing PBKDF2WithHmacSHA1 values must remain verifiable, do not publish this replacement alone; implement and validate a reader-side versioned verify-then-migrate path in the established consumer (C-001, C-002, C-006, C-007, C-008).
- If review establishes app-local verifier or key usage, validate the case-policy migration scenarios in the consumer: correct legacy input verifies and migrates, correct compliant-form input verifies, and wrong input fails for both forms (C-006, C-007, C-008).

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding e2654a54d12a
```

This flag is a publication authorization; build success alone does not approve the finding.

What keeps it review-only after validation:

- compatibility_contract: A reviewer must confirm that the patched value remains usable by every established local reader and any external consumer, or approve a versioned migration that preserves legacy records. Gradle build, unit tests, androidTest compilation, and source-level predicate recheck cannot establish an unexamined persisted-data or external-service contract.
- compatibility_contract: A compliant replacement changes the value written under KEY_PREF_WEATHER_INITIAL_TOKEN. The supplied scope does not establish whether existing persisted values must remain readable or whether a server, protocol, or other application computes or expects the SHA-1-derived value. Consequently, the pipeline cannot safely select between an app-local versioned migration and preserving an external contract.

---

I found `GeneralPreferenceFragment.encryptKey` deriving keys with `PBKDF2WithHmacSHA1`. RVSec reported that this `javax.crypto.SecretKeyFactory.getInstance` call uses an algorithm it does not accept.

I added named PBKDF2 algorithm and iteration constants in `Constants`, then changed `encryptKey` to use `PBKDF2WithHmacSHA256` and 100000 iterations. The method entry point and stored hexadecimal representation remain unchanged, limiting the edit to the derivation settings.

This change makes the choice to confirm every reader or external contract for `KEY_PREF_WEATHER_INITIAL_TOKEN` accepts values newly derived with PBKDF2WithHmacSHA256 and 100000 iterations, rather than define a reader-supported compatibility/migration strategy.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/org/thosp/yourlocalweather/utils/Constants.java` — `Constants`

````java
    public static final String PBKDF2_WITH_HMAC_SHA256_ALGORITHM = "PBKDF2WithHmacSHA256";
    public static final int PBKDF2_NEW_VALUE_ITERATIONS = 100000;

    public static final int PARSE_RESULT_SUCCESS = 0;
    public static final int TASK_RESULT_ERROR = -1;
    public static final int PARSE_RESULT_ERROR = -2;
    public static final int TOO_EARLY_UPDATE_ERROR = -3;
````

#### `app/src/main/java/org/thosp/yourlocalweather/settings/fragments/GeneralPreferenceFragment.java` — `encryptKey`

````java
    private String encryptKey(String key) {
        try {
            SecureRandom random = new SecureRandom();
            byte[] salt = new byte[16];
            random.nextBytes(salt);

            KeySpec spec = new PBEKeySpec(key.toCharArray(), salt, Constants.PBKDF2_NEW_VALUE_ITERATIONS, 128);
            SecretKeyFactory factory = SecretKeyFactory.getInstance(Constants.PBKDF2_WITH_HMAC_SHA256_ALGORITHM);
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
index 4c47f0b..7786326 100644
--- a/app/src/main/java/org/thosp/yourlocalweather/settings/fragments/GeneralPreferenceFragment.java
+++ b/app/src/main/java/org/thosp/yourlocalweather/settings/fragments/GeneralPreferenceFragment.java
@@ -157,8 +157,8 @@ public class GeneralPreferenceFragment extends PreferenceFragmentCompat implemen
             byte[] salt = new byte[16];
             random.nextBytes(salt);
 
-            KeySpec spec = new PBEKeySpec(key.toCharArray(), salt, 65536, 128);
-            SecretKeyFactory factory = SecretKeyFactory.getInstance("PBKDF2WithHmacSHA1");
+            KeySpec spec = new PBEKeySpec(key.toCharArray(), salt, Constants.PBKDF2_NEW_VALUE_ITERATIONS, 128);
+            SecretKeyFactory factory = SecretKeyFactory.getInstance(Constants.PBKDF2_WITH_HMAC_SHA256_ALGORITHM);
             byte[] hash = factory.generateSecret(spec).getEncoded();
 
             StringBuffer hexString = new StringBuffer();
diff --git a/app/src/main/java/org/thosp/yourlocalweather/utils/Constants.java b/app/src/main/java/org/thosp/yourlocalweather/utils/Constants.java
index f40450d..16f7363 100644
--- a/app/src/main/java/org/thosp/yourlocalweather/utils/Constants.java
+++ b/app/src/main/java/org/thosp/yourlocalweather/utils/Constants.java
@@ -141,6 +141,9 @@ public class Constants {
     public static final String F_DROID_WEB_URI = "https://f-droid.org/repository/browse/?fdid=%s";
     public static final String WEATHER_ENDPOINT = "https://api.open-meteo.com/v1/forecast?latitude={0}&longitude={1}&current=temperature_2m,relative_humidity_2m,apparent_temperature,is_day,precipitation,rain,showers,snowfall,weather_code,cloud_cover,pressure_msl,surface_pressure,wind_speed_10m,wind_direction_10m,wind_gusts_10m&hourly=temperature_2m,relative_humidity_2m,rain,snowfall,weather_code,pressure_msl,cloud_cover,wind_speed_10m,wind_direction_10m&daily=sunrise,sunset&timezone=auto&forecast_days=16";
 
+    public static final String PBKDF2_WITH_HMAC_SHA256_ALGORITHM = "PBKDF2WithHmacSHA256";
+    public static final int PBKDF2_NEW_VALUE_ITERATIONS = 100000;
+
     public static final int PARSE_RESULT_SUCCESS = 0;
     public static final int TASK_RESULT_ERROR = -1;
     public static final int PARSE_RESULT_ERROR = -2;
````
