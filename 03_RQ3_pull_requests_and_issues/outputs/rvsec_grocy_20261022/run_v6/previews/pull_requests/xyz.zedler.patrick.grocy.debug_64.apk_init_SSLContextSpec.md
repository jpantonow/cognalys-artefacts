<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Remove redundant SSL context initialization

**Repository:** `patzly/grocy-android`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `71775001bd73` |
| Solution revision | `7995dbac75` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `55dd4d71e535807ca9161b163b2b0f302daa4aad` |

**An earlier run already published a pull request for this finding: https://github.com/patzly/grocy-android/pull/1012.** Publishing this revision would open a second one, so it is refused unless `--allow-duplicate-pr` is passed. Update the existing pull request instead.

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 71775001bd73
```

This flag is a publication authorization; build success alone does not approve the finding.

---

Affects `RequestQueueSingleton$TLSSocketFactory.<init>` in `app/src/main/java/xyz/zedler/patrick/grocy/web/RequestQueueSingleton.java`.

I found that `TLSSocketFactory` obtains an `SSLContext` with `"TLS"`, initializes it with default arguments, then initializes the same instance again with its client-certificate managers and `SecureRandom`. This violates the analysis tool’s `SSLContextSpec`: it allows one initialization, and `"TLS"` does not meet its protocol-string constraint.

I removed only the initial default `init(null, null, null)` call. The remaining initialization still uses `InteractiveKeyManager`, `MemorizingTrustManager`, and `SecureRandom`, so the configured socket factory setup is unchanged aside from avoiding the redundant initialization.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/xyz/zedler/patrick/grocy/web/RequestQueueSingleton.java` — `RequestQueueSingleton.TLSSocketFactory.<init>`

````java
    public TLSSocketFactory() throws KeyManagementException, NoSuchAlgorithmException {
      SSLContext sslContext = SSLContext.getInstance("TLS");

      // Client certificates
      KeyManager keyManager = new InteractiveKeyManager(context);
      TrustManager mtm = new MemorizingTrustManager(context);
      sslContext.init(new KeyManager[]{keyManager}, new TrustManager[]{mtm}, new SecureRandom());

      internalSSLSocketFactory = sslContext.getSocketFactory();
    }
````

### Unified diff

````diff
diff --git a/app/src/main/java/xyz/zedler/patrick/grocy/web/RequestQueueSingleton.java b/app/src/main/java/xyz/zedler/patrick/grocy/web/RequestQueueSingleton.java
index 36aabba..2037358 100644
--- a/app/src/main/java/xyz/zedler/patrick/grocy/web/RequestQueueSingleton.java
+++ b/app/src/main/java/xyz/zedler/patrick/grocy/web/RequestQueueSingleton.java
@@ -100,7 +100,6 @@ public class RequestQueueSingleton {
 
     public TLSSocketFactory() throws KeyManagementException, NoSuchAlgorithmException {
       SSLContext sslContext = SSLContext.getInstance("TLS");
-      sslContext.init(null, null, null);
 
       // Client certificates
       KeyManager keyManager = new InteractiveKeyManager(context);
````
