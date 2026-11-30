<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Initialize the TLS SSLContext only once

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
| Commit | `4e473a1eb21ed75496242670e0a070f5147b801c` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 71775001bd73
```

This flag is a publication authorization; build success alone does not approve the finding.

---

Affects `RequestQueueSingleton$TLSSocketFactory.<init>` in `app/src/main/java/xyz/zedler/patrick/grocy/web/RequestQueueSingleton.java`.

I found that the TLS socket factory obtains an `SSLContext` and initializes it twice: once with null values, then again with the client-certificate key manager, memorizing trust manager, and secure random source. That breaks the `SSLContextSpec` tool rule’s expected call order.

I removed the preliminary null initialization so the context is initialized once with the existing TLS configuration before its socket factory is created. This is safe because the existing key manager, trust manager, secure random source, and `"TLS"` context selection remain unchanged.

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
