<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Generate a random salt when no web access user exists

**Repository:** `ThHSzR/winterhold`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `f637c4b8467e` |
| Solution revision | `3ed689a7b2` |
| Preview status | `READY_FOR_PUBLICATION_WITH_NOTES` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `ab3b6c57ef6a7ec251ee82aab630b47a26c8cd6d` |
| Draft rounds | `2 redrafts after a refusal` |

**Read this draft first:** it stood only after 2 redrafts after a refusal; the checks that refused this unit before passed it now, so read the diff closely before approving.

This draft was generated for review and passed every check after validation; it is recommended for publication with the notes below. Read the diff, then authorize this exact finding with:

```bash
--approve-reviewed-finding f637c4b8467e
```

Notes from the verdict after validation:

- test coverage: RUNTIME_DISCRIMINATOR_BEHAVIOR_NOT_TESTED

---

The web access code derives a value from the supplied password using a stored salt, or a fixed 48-character zero fallback when no user exists. RVSec reported that the salt passed to the four-argument `PBEKeySpec` constructor in `WebAccessUsers.derive` was not observed to come from a randomized source; its rule requires a randomized salt.

I changed the missing-user fallback to use the existing `SecureRandom`-backed generator. Existing stored salts and the persisted format are unchanged.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `android/app/src/main/java/br/eng/thsouza/winterhold/WebAccessUsers.kt` — `login`

````kotlin
        val derived = derive(password, user?.salt ?: random())
````

### Unified diff

````diff
diff --git a/android/app/src/main/java/br/eng/thsouza/winterhold/WebAccessUsers.kt b/android/app/src/main/java/br/eng/thsouza/winterhold/WebAccessUsers.kt
index c4dfff0..c958eb0 100644
--- a/android/app/src/main/java/br/eng/thsouza/winterhold/WebAccessUsers.kt
+++ b/android/app/src/main/java/br/eng/thsouza/winterhold/WebAccessUsers.kt
@@ -100,7 +100,7 @@ internal class WebAccessUsers(context: Context) {
         }
         if (password.length !in 1..256 || login.length > 40) return 401 to null
         val user = users.firstOrNull { it.username == login.trim().lowercase(java.util.Locale.ROOT) }
-        val derived = derive(password, user?.salt ?: "0".repeat(48))
+        val derived = derive(password, user?.salt ?: random())
         if (user == null || !user.active || user.legacyUntil != 0L && now > user.legacyUntil ||
             !MessageDigest.isEqual(derived.toByteArray(), user.hash.toByteArray())) return 401 to null
         sessions.entries.removeAll { it.value.expires <= now }
````
