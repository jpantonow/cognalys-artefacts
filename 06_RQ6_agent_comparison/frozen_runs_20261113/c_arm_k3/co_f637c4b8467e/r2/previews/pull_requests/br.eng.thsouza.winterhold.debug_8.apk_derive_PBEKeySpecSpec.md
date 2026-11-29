<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Randomize the salt used for unknown web access users

**Repository:** `ThHSzR/winterhold`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `f637c4b8467e` |
| Solution revision | `c5d9c9ebf5` |
| Preview status | `READY_FOR_PUBLICATION_WITH_NOTES` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `c73987950142e258dd378988ddc9e247144be803` |

This draft was generated for review and passed every check after validation; it is recommended for publication with the notes below. Read the diff, then authorize this exact finding with:

```bash
--approve-reviewed-finding f637c4b8467e
```

Notes from the verdict after validation:

- test coverage: RUNTIME_DISCRIMINATOR_BEHAVIOR_NOT_TESTED

---

`WebAccessUsers.derive` derives a password verifier using a salt. RVSec reported that the salt passed to its four-argument `PBEKeySpec` constructor was not observed to come from a randomized source, as its rule requires. The unknown-user path passes a constant salt, though the observed runtime reports cannot be attributed to that path.

I changed the unknown-user path to generate a random salt instead. Existing account salts and verifier derivation remain unchanged, so existing accounts remain readable.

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
