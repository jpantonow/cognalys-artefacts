<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Generate random salts for unmatched login attempts

**Repository:** `ThHSzR/winterhold`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `f637c4b8467e` |
| Solution revision | `701de7f4d5` |
| Preview status | `READY_FOR_PUBLICATION_WITH_NOTES` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `c188b2ef4d931450f583fc17162a666725858ce9` |

This draft was generated for review and passed every check after validation; it is recommended for publication with the notes below. Read the diff, then authorize this exact finding with:

```bash
--approve-reviewed-finding f637c4b8467e
```

Notes from the verdict after validation:

- test coverage: RUNTIME_DISCRIMINATOR_BEHAVIOR_NOT_TESTED

---

In `WebAccessUsers.derive`, the app derives a value from the login password and a salt. For unmatched logins, it currently converts a fixed string of 48 zeros to salt bytes.

RVSec reported that it could not observe a randomized source for the second argument to `PBEKeySpec` in `WebAccessUsers.derive`; its rule expects a randomized salt. The reported salt origins remain unresolved, and neither report came from the fixed-salt path.

I changed unmatched logins to use a fresh 48-byte random salt. Matched accounts still use their stored salts, with the same derivation and password cleanup.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `android/app/src/main/java/br/eng/thsouza/winterhold/WebAccessUsers.kt` — `WebAccessUsers.login`

````kotlin
        val derived = if (user != null) derive(password, user.salt)
            else derive(password, ByteArray(48).also(SecureRandom()::nextBytes))
````

#### `android/app/src/main/java/br/eng/thsouza/winterhold/WebAccessUsers.kt` — `WebAccessUsers.Companion.derive`

````kotlin
        private fun derive(password: String, salt: String): String = derive(password, salt.toByteArray())

        private fun derive(password: String, salt: ByteArray): String {
            val spec = PBEKeySpec(password.toCharArray(), salt, 210_000, 256)
            return try { SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256").generateSecret(spec).encoded
                .joinToString("") { "%02x".format(it) } } finally { spec.clearPassword() }
        }
````

### Unified diff

````diff
diff --git a/android/app/src/main/java/br/eng/thsouza/winterhold/WebAccessUsers.kt b/android/app/src/main/java/br/eng/thsouza/winterhold/WebAccessUsers.kt
index c4dfff0..3432e0e 100644
--- a/android/app/src/main/java/br/eng/thsouza/winterhold/WebAccessUsers.kt
+++ b/android/app/src/main/java/br/eng/thsouza/winterhold/WebAccessUsers.kt
@@ -100,7 +100,8 @@ internal class WebAccessUsers(context: Context) {
         }
         if (password.length !in 1..256 || login.length > 40) return 401 to null
         val user = users.firstOrNull { it.username == login.trim().lowercase(java.util.Locale.ROOT) }
-        val derived = derive(password, user?.salt ?: "0".repeat(48))
+        val derived = if (user != null) derive(password, user.salt)
+            else derive(password, ByteArray(48).also(SecureRandom()::nextBytes))
         if (user == null || !user.active || user.legacyUntil != 0L && now > user.legacyUntil ||
             !MessageDigest.isEqual(derived.toByteArray(), user.hash.toByteArray())) return 401 to null
         sessions.entries.removeAll { it.value.expires <= now }
@@ -117,8 +118,10 @@ internal class WebAccessUsers(context: Context) {
     @Synchronized fun logout(token: String) { sessions.remove(token) }
     companion object {
         private fun random() = ByteArray(24).also(SecureRandom()::nextBytes).joinToString("") { "%02x".format(it) }
-        private fun derive(password: String, salt: String): String {
-            val spec = PBEKeySpec(password.toCharArray(), salt.toByteArray(), 210_000, 256)
+        private fun derive(password: String, salt: String): String = derive(password, salt.toByteArray())
+
+        private fun derive(password: String, salt: ByteArray): String {
+            val spec = PBEKeySpec(password.toCharArray(), salt, 210_000, 256)
             return try { SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256").generateSecret(spec).encoded
                 .joinToString("") { "%02x".format(it) } } finally { spec.clearPassword() }
         }
````
