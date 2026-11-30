<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Fix clearAll

**Repository:** `john-tornblom/TVHGuide`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `d25c731cc07a` |
| Solution revision | `67252f1e9a` |
| Preview status | `BUILD_VALIDATION_BLOCKED` |
| Manual review required | `no` |
| Auto-apply allowed | `yes` |
| Publication allowed by analysis | `no` |
| Build validation | `skipped` |
| Commit | `missing` |

This artifact is review-only and cannot be approved for publication yet: build status is skipped; commit hash is missing.

---

## What does this implement/fix?

| Property | Value |
|---|---|
| Method | `clearAll` |
| Class | `org.tvheadend.tvhguide.TVHGuideApplication` |
| File | `src/org/tvheadend/tvhguide/TVHGuideApplication.java` |
| Specification | `Collections_SynchronizedCollection` |
| Analysis tool | `ares` |

## Summary

Lock each synchronized-list wrapper for the complete enhanced-for traversal while preserving all existing operations and ordering.

## How was this tested?

- No automated test was added in this change
- [ ] Build validation has not completed successfully (local preview only)
- [ ] Confirmed by a project maintainer

## Additional context

I’m an undergraduate Computer Engineering student at the University of Brasília (UnB), and this contribution is part of a research project involving static analysis of Android apps.

I’m happy to adjust the implementation to better match the project’s architecture, coding conventions, or maintainers’ recommendations.
---

## Code change preview

<details>
<summary>Original method</summary>

````java
    public void clearAll() {
        tags.clear();
        recordings.clear();

        for (Channel ch : channels) {
            ch.epg.clear();
            ch.recordings.clear();
        }
        channels.clear();

        for (Subscription s : subscriptions) {
            s.streams.clear();
        }
        subscriptions.clear();

        ChannelTag tag = new ChannelTag();
        tag.id = 0;
        tag.name = getString(R.string.pr_all_channels);
        tags.add(tag);
    }
````

</details>

### Corrected method

````java
public void clearAll() {
    tags.clear();
    recordings.clear();

    synchronized (channels) {
        for (Channel ch : channels) {
            ch.epg.clear();
            ch.recordings.clear();
        }
    }
    channels.clear();

    synchronized (subscriptions) {
        for (Subscription s : subscriptions) {
            s.streams.clear();
        }
    }
    subscriptions.clear();

    ChannelTag tag = new ChannelTag();
    tag.id = 0;
    tag.name = getString(R.string.pr_all_channels);
    tags.add(tag);
}
````

### Unified diff

````diff
diff --git a/src/org/tvheadend/tvhguide/TVHGuideApplication.java b/src/org/tvheadend/tvhguide/TVHGuideApplication.java
index fcb9a0d..076f01e 100644
--- a/src/org/tvheadend/tvhguide/TVHGuideApplication.java
+++ b/src/org/tvheadend/tvhguide/TVHGuideApplication.java
@@ -273,14 +273,18 @@ public class TVHGuideApplication extends Application {
         tags.clear();
         recordings.clear();
 
-        for (Channel ch : channels) {
-            ch.epg.clear();
-            ch.recordings.clear();
+        synchronized (channels) {
+            for (Channel ch : channels) {
+                ch.epg.clear();
+                ch.recordings.clear();
+            }
         }
         channels.clear();
 
-        for (Subscription s : subscriptions) {
-            s.streams.clear();
+        synchronized (subscriptions) {
+            for (Subscription s : subscriptions) {
+                s.streams.clear();
+            }
         }
         subscriptions.clear();
````
