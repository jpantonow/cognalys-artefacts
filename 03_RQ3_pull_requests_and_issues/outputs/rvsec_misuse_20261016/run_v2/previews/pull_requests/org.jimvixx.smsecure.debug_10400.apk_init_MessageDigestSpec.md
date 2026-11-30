<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use SHA-256 for ConversationListAdapter digests

**Repository:** `jimvixx/ShortMessageSecure`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `bb98bd300a0c` |
| Solution revision | `bc45a2016f` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `eb1d9a341402056cddff27d16ead82e202efcc9d` |

**Notes before approving** (for you; not part of the pull request):

- compatibility_contract: A reviewer must verify that the long returned by getItemId is only an in-process discriminator and is neither persisted, transmitted, exported, nor compared with a value from another program or release. Changing SHA-1 to SHA-256 changes the digest material feeding that returned value.
- Reviewer must verify that the long returned by ConversationListAdapter.getItemId is only an in-process discriminator and is not persisted, transmitted, exported, or compared with a value created by another program or release, because SHA-256 changes the digest material supplied to the existing byte-to-long conversion. [CLM-006, CLM-007, CLM-008]

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding bb98bd300a0c
```

This flag is a publication authorization; build success alone does not approve the finding.

---

Affects `ConversationListAdapter.<init>` in `app/src/main/java/org/jimvixx/smsecure/ConversationListAdapter.java`.

I found that `ConversationListAdapter` initializes its `MessageDigest` with `SHA1`. The MessageDigestSpec rule accepts `SHA-256`, `SHA-384`, `SHA-512`, `SHA256`, `SHA384`, and `SHA512`, so `SHA1` does not meet that rule.

I changed the constructor to use canonical `SHA-256` and updated the matching assertion message. The existing digest field, constructor signature, and `getItemId` derivation shape remain unchanged, keeping the change limited to the digest algorithm selection.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/org/jimvixx/smsecure/ConversationListAdapter.java` — `ConversationListAdapter.<init>`

````java
  public ConversationListAdapter(@NonNull Context context,
                                 @NonNull MasterSecret masterSecret,
                                 @Nullable Cursor cursor,
                                 @Nullable ItemClickListener clickListener) {
    super(context, cursor);
    try {
      this.masterSecret = masterSecret;
      this.masterCipher = new MasterCipher(masterSecret);
      this.threadDatabase = DatabaseFactory.getThreadDatabase(context);
      this.inflater = LayoutInflater.from(context);
      this.clickListener = clickListener;
      this.digest = MessageDigest.getInstance("SHA-256");
      setHasStableIds(true);
    } catch (NoSuchAlgorithmException nsae) {
      throw new AssertionError("SHA-256 missing");
    }
  }
````

### Unified diff

````diff
diff --git a/app/src/main/java/org/jimvixx/smsecure/ConversationListAdapter.java b/app/src/main/java/org/jimvixx/smsecure/ConversationListAdapter.java
index 7b56f33..e7be648 100644
--- a/app/src/main/java/org/jimvixx/smsecure/ConversationListAdapter.java
+++ b/app/src/main/java/org/jimvixx/smsecure/ConversationListAdapter.java
@@ -77,10 +77,10 @@ public class ConversationListAdapter extends CursorRecyclerViewAdapter<Conversat
       this.threadDatabase = DatabaseFactory.getThreadDatabase(context);
       this.inflater = LayoutInflater.from(context);
       this.clickListener = clickListener;
-      this.digest = MessageDigest.getInstance("SHA1");
+      this.digest = MessageDigest.getInstance("SHA-256");
       setHasStableIds(true);
     } catch (NoSuchAlgorithmException nsae) {
-      throw new AssertionError("SHA-1 missing");
+      throw new AssertionError("SHA-256 missing");
     }
   }
 
````
