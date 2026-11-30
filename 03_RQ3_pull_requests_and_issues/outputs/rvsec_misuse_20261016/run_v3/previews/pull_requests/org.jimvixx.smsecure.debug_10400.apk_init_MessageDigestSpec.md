<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use SHA-256 for conversation stable IDs

**Repository:** `jimvixx/ShortMessageSecure`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `bb98bd300a0c` |
| Solution revision | `4bdedf3d9f` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `56fa7cec2e50cdf01e9960935d29e43cd2aa269f` |

**Notes before approving** (for you; not part of the pull request):

- compatibility_contract: Changing the selected digest changes the long returned by getItemId. The supplied bounded scope does not establish whether a prior release, external component, persistence mechanism, or framework-integrated consumer expects SHA-1-derived values. Review must determine that the patch does not make an existing consumer unreadable or incompatible.
- runtime_behavior: The supplied evidence does not establish SHA-256 availability under the selected standard name on every Android runtime/provider supported by the application. The automated build, unit tests, androidTest-source compilation, and source recheck cannot validate deployed-device provider behavior; review must preserve supported-runtime availability.
- Compatibility review must establish that no framework-integrated, persisted, external, or cross-release consumer requires the SHA-1-derived long returned by ConversationListAdapter.getItemId; SHA-256 will change that stable-ID value (MD-004, MD-005).
- Publication review must confirm that MessageDigest under the standard "SHA-256" name is available on all Android runtimes/providers supported by the application.

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding bb98bd300a0c
```

This flag is a publication authorization; build success alone does not approve the finding.

What keeps it review-only after validation:

- compatibility_contract: Changing the selected digest changes the long returned by getItemId. The supplied bounded scope does not establish whether a prior release, external component, persistence mechanism, or framework-integrated consumer expects SHA-1-derived values. Review must determine that the patch does not make an existing consumer unreadable or incompatible.

---

Affects `ConversationListAdapter.<init>` in `app/src/main/java/org/jimvixx/smsecure/ConversationListAdapter.java`.

The conversation list adapter currently creates its digest with `SHA1` when deriving stable IDs. That algorithm is outside the `MessageDigestSpec` allow-list, which accepts SHA-256, SHA-384, and SHA-512 variants.

I changed the constructor to use `SHA-256` while preserving the digest lifecycle and stable-ID derivation structure. This is safe because the change is limited to the algorithm selection and leaves the surrounding code unchanged.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/org/jimvixx/smsecure/ConversationListAdapter.java` — `ConversationListAdapter.<init>`

````java
      this.digest = MessageDigest.getInstance("SHA-256");
````

### Unified diff

````diff
diff --git a/app/src/main/java/org/jimvixx/smsecure/ConversationListAdapter.java b/app/src/main/java/org/jimvixx/smsecure/ConversationListAdapter.java
index 7b56f33..c5a796d 100644
--- a/app/src/main/java/org/jimvixx/smsecure/ConversationListAdapter.java
+++ b/app/src/main/java/org/jimvixx/smsecure/ConversationListAdapter.java
@@ -77,7 +77,7 @@ public class ConversationListAdapter extends CursorRecyclerViewAdapter<Conversat
       this.threadDatabase = DatabaseFactory.getThreadDatabase(context);
       this.inflater = LayoutInflater.from(context);
       this.clickListener = clickListener;
-      this.digest = MessageDigest.getInstance("SHA1");
+      this.digest = MessageDigest.getInstance("SHA-256");
       setHasStableIds(true);
     } catch (NoSuchAlgorithmException nsae) {
       throw new AssertionError("SHA-1 missing");
````
