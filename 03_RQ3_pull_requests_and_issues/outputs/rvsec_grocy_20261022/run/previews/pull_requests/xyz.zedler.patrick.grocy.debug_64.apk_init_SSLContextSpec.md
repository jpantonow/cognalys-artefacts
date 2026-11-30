<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Initialize the TLS context once and drop TLSv1.1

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
| Commit | `ba974e800fd49c248e8f09febb3896c156c0ca66` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 71775001bd73
```

This flag is a publication authorization; build success alone does not approve the finding.

---

Affects `RequestQueueSingleton$TLSSocketFactory.<init>` in `app/src/main/java/xyz/zedler/patrick/grocy/web/RequestQueueSingleton.java`.

I found that `TLSSocketFactory` creates a TLS `SSLContext`, initializes it with null values, and then initializes it again with the client key manager, trust manager, and `SecureRandom`. That sequence violates the `SSLContextSpec` tool rule because the context is initialized twice.

I removed the preliminary initialization, leaving the existing explicit initialization intact. I also removed TLSv1.1 from the socket protocols while retaining TLSv1.2 and TLSv1.3. This is safe because the context still uses the same managers and random source, and the TLS context selector remains unchanged.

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

#### `app/src/main/java/xyz/zedler/patrick/grocy/web/RequestQueueSingleton.java` — `RequestQueueSingleton.TLSSocketFactory.enableTLSOnSocket`

````java
    private Socket enableTLSOnSocket(Socket socket) {
      if((socket instanceof SSLSocket)) {
        ((SSLSocket)socket).setEnabledProtocols(new String[] {"TLSv1.2", "TLSv1.3"});
      }
      return socket;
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
