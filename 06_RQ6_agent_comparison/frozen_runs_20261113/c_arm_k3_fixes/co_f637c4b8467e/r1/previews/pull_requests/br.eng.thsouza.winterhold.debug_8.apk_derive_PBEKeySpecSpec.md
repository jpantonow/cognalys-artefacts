<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Randomize the salt for unknown-user password derivation

**Repository:** `ThHSzR/winterhold`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `f637c4b8467e` |
| Solution revision | `720dc571d2` |
| Preview status | `READY_FOR_PUBLICATION_WITH_NOTES` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `d397c6d8e2d3030ec66116adac1bc00eb0dd2ca2` |
| Draft rounds | `2 redrafts after a refusal` |

**Read this draft first:** it stood only after 2 redrafts after a refusal; the checks that refused this unit before passed it now, so read the diff closely before approving.

This draft was generated for review and passed every check after validation; it is recommended for publication with the notes below. Read the diff, then authorize this exact finding with:

```bash
--approve-reviewed-finding f637c4b8467e
```

Notes from the verdict after validation:

- test coverage: RUNTIME_DISCRIMINATOR_BEHAVIOR_NOT_TESTED

---

`WebAccessUsers.derive` passes a salt to `PBEKeySpec` when deriving a password value. For unknown users, that salt currently comes from a fixed string. RVSec reported that the call’s salt was not observed to come from a randomized source, as its rule requires.

I changed the unknown-user path to pass 48 freshly generated random bytes directly. Existing accounts still use their stored salts with the same string-to-byte conversion, preserving account verification.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `android/app/src/main/java/br/eng/thsouza/winterhold/WebAccessUsers.kt` — `login`

````kotlin
        val derived = if (user == null) {
            derive(password, ByteArray(48).also(SecureRandom()::nextBytes))
        } else {
            derive(password, user.salt)
        }
````

#### `android/app/src/main/java/br/eng/thsouza/winterhold/WebAccessUsers.kt` — `derive`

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
index c4dfff0..d68ebb2 100644
--- a/android/app/src/main/java/br/eng/thsouza/winterhold/WebAccessUsers.kt
+++ b/android/app/src/main/java/br/eng/thsouza/winterhold/WebAccessUsers.kt
@@ -100,7 +100,11 @@ internal class WebAccessUsers(context: Context) {
         }
         if (password.length !in 1..256 || login.length > 40) return 401 to null
         val user = users.firstOrNull { it.username == login.trim().lowercase(java.util.Locale.ROOT) }
-        val derived = derive(password, user?.salt ?: "0".repeat(48))
+        val derived = if (user == null) {
+            derive(password, ByteArray(48).also(SecureRandom()::nextBytes))
+        } else {
+            derive(password, user.salt)
+        }
         if (user == null || !user.active || user.legacyUntil != 0L && now > user.legacyUntil ||
             !MessageDigest.isEqual(derived.toByteArray(), user.hash.toByteArray())) return 401 to null
         sessions.entries.removeAll { it.value.expires <= now }
@@ -117,8 +121,9 @@ internal class WebAccessUsers(context: Context) {
     @Synchronized fun logout(token: String) { sessions.remove(token) }
     companion object {
         private fun random() = ByteArray(24).also(SecureRandom()::nextBytes).joinToString("") { "%02x".format(it) }
-        private fun derive(password: String, salt: String): String {
-            val spec = PBEKeySpec(password.toCharArray(), salt.toByteArray(), 210_000, 256)
+        private fun derive(password: String, salt: String): String = derive(password, salt.toByteArray())
+        private fun derive(password: String, salt: ByteArray): String {
+            val spec = PBEKeySpec(password.toCharArray(), salt, 210_000, 256)
             return try { SecretKeyFactory.getInstance("PBKDF2WithHmacSHA256").generateSecret(spec).encoded
                 .joinToString("") { "%02x".format(it) } } finally { spec.clearPassword() }
         }
````
