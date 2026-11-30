<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use TLSv1.2 for Utils SSLContext initialization

**Repository:** `Exclude0122/xivpn`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `505d3a766276` |
| Solution revision | `91f303dd01` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `7897f87140510a415b1e77fdcb279013be55b64f` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 505d3a766276
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## Summary

Affects `Utils.<clinit>` in `app/src/main/java/cn/gov/xivpn2/Utils.java`.

Today, `Utils` initializes its shared `SSLContext` with the generic `"SSL"` selector. That does not meet the required explicit TLS selector rule, which allows `TLSv1.2`, `TLSv1.3`, or `TLS` instead of `SSL`.

I changed the static initializer to request `TLSv1.2` while keeping its structure and existing consumers unchanged. I also added a regression test that observes JCA selection during `Utils` initialization, confirming that `TLSv1.2` is requested and `SSL` is not. This selector change does not by itself set enabled or negotiated protocol policy.

`SSLContextSpec` is the name of the specific usage rule that was checked.

## How was this tested?

- [x] Automated test coverage added in 1 test file(s)
- [x] Project compiles successfully (`:app:testArm64_v8aDebugUnitTest`)

---

*I'm an undergraduate Computer Engineering student at the University of Brasília (UnB); this contribution is part of a research project on static analysis of Android apps, and I'm happy to adjust it to match the project's conventions.*
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/cn/gov/xivpn2/Utils.java` — `cn.gov.xivpn2.Utils::<clinit>`

````java
    static {
        try {
            trustAllSslContext = SSLContext.getInstance("TLSv1.2");
            trustAllSslContext.init(null, trustAllCerts, new java.security.SecureRandom());
        } catch (NoSuchAlgorithmException | KeyManagementException e) {
            throw new RuntimeException(e);
        }
    }
````

#### `app/src/test/java/cn/gov/xivpn2/UtilsTlsProtocolSourceTest.java` — `cn.gov.xivpn2.UtilsTlsProtocolSourceTest`

````java
package cn.gov.xivpn2;

import static org.junit.Assert.assertFalse;
import static org.junit.Assert.assertNotNull;
import static org.junit.Assert.assertTrue;

import java.security.KeyManagementException;
import java.security.Provider;
import java.security.SecureRandom;
import java.security.Security;

import javax.net.ssl.KeyManager;
import javax.net.ssl.SSLContext;
import javax.net.ssl.SSLContextSpi;
import javax.net.ssl.SSLEngine;
import javax.net.ssl.SSLServerSocketFactory;
import javax.net.ssl.SSLSessionContext;
import javax.net.ssl.SSLSocketFactory;
import javax.net.ssl.TrustManager;

import org.junit.Test;

public class UtilsTlsProtocolSourceTest {

    private static SSLContext delegateContext;
    private static boolean tlsV12Requested;
    private static boolean sslRequested;

    @Test
    public void utilsInitializesTlsV12ContextRatherThanSslContext() throws Exception {
        delegateContext = SSLContext.getInstance("TLSv1.2");
        tlsV12Requested = false;
        sslRequested = false;

        Provider provider = new RecordingProvider();
        int providerPosition = Security.insertProviderAt(provider, 1);
        assertTrue("The recording provider must be installed", providerPosition > 0);
        try {
            assertNotNull(Utils.trustAllSslSocketFactory);
            assertTrue("Utils must request a TLSv1.2 SSLContext", tlsV12Requested);
            assertFalse("Utils must not request an SSL SSLContext", sslRequested);
        } finally {
            Security.removeProvider(provider.getName());
        }
    }

    public static final class RecordingProvider extends Provider {
        public RecordingProvider() {
            super("UtilsTlsProtocolRecordingProvider", 1.0,
                    "Records SSLContext algorithms requested by Utils");
            put("SSLContext.TLSv1.2", TlsV12RecordingSslContextSpi.class.getName());
            put("SSLContext.SSL", SslRecordingSslContextSpi.class.getName());
        }
    }

    public static final class TlsV12RecordingSslContextSpi extends RecordingSslContextSpi {
        public TlsV12RecordingSslContextSpi() {
            super(true);
        }
    }

    public static final class SslRecordingSslContextSpi extends RecordingSslContextSpi {
        public SslRecordingSslContextSpi() {
            super(false);
        }
    }

    private abstract static class RecordingSslContextSpi extends SSLContextSpi {
        private final SSLContext delegate;

        RecordingSslContextSpi(boolean tlsV12) {
            delegate = delegateContext;
            if (tlsV12) {
                tlsV12Requested = true;
            } else {
                sslRequested = true;
            }
        }

        @Override
        protected void engineInit(KeyManager[] keyManagers, TrustManager[] trustManagers,
                                  SecureRandom secureRandom) throws KeyManagementException {
            delegate.init(keyManagers, trustManagers, secureRandom);
        }

        @Override
        protected SSLSocketFactory engineGetSocketFactory() {
            return delegate.getSocketFactory();
        }

        @Override
        protected SSLServerSocketFactory engineGetServerSocketFactory() {
            return delegate.getServerSocketFactory();
        }

        @Override
        protected SSLEngine engineCreateSSLEngine() {
            return delegate.createSSLEngine();
        }

        @Override
        protected SSLEngine engineCreateSSLEngine(String host, int port) {
            return delegate.createSSLEngine(host, port);
        }

        @Override
        protected SSLSessionContext engineGetServerSessionContext() {
            return delegate.getServerSessionContext();
        }

        @Override
        protected SSLSessionContext engineGetClientSessionContext() {
            return delegate.getClientSessionContext();
        }
    }
}
````

### Unified diff

````diff
diff --git a/app/src/main/java/cn/gov/xivpn2/Utils.java b/app/src/main/java/cn/gov/xivpn2/Utils.java
index ef22fe5..70e035a 100644
--- a/app/src/main/java/cn/gov/xivpn2/Utils.java
+++ b/app/src/main/java/cn/gov/xivpn2/Utils.java
@@ -88,7 +88,7 @@ public class Utils {
 
     static {
         try {
-            trustAllSslContext = SSLContext.getInstance("SSL");
+            trustAllSslContext = SSLContext.getInstance("TLSv1.2");
             trustAllSslContext.init(null, trustAllCerts, new java.security.SecureRandom());
         } catch (NoSuchAlgorithmException | KeyManagementException e) {
             throw new RuntimeException(e);
diff --git a/app/src/test/java/cn/gov/xivpn2/UtilsTlsProtocolSourceTest.java b/app/src/test/java/cn/gov/xivpn2/UtilsTlsProtocolSourceTest.java
new file mode 100644
index 0000000..752ac22
--- /dev/null
+++ b/app/src/test/java/cn/gov/xivpn2/UtilsTlsProtocolSourceTest.java
@@ -0,0 +1,116 @@
+package cn.gov.xivpn2;
+
+import static org.junit.Assert.assertFalse;
+import static org.junit.Assert.assertNotNull;
+import static org.junit.Assert.assertTrue;
+
+import java.security.KeyManagementException;
+import java.security.Provider;
+import java.security.SecureRandom;
+import java.security.Security;
+
+import javax.net.ssl.KeyManager;
+import javax.net.ssl.SSLContext;
+import javax.net.ssl.SSLContextSpi;
+import javax.net.ssl.SSLEngine;
+import javax.net.ssl.SSLServerSocketFactory;
+import javax.net.ssl.SSLSessionContext;
+import javax.net.ssl.SSLSocketFactory;
+import javax.net.ssl.TrustManager;
+
+import org.junit.Test;
+
+public class UtilsTlsProtocolSourceTest {
+
+    private static SSLContext delegateContext;
+    private static boolean tlsV12Requested;
+    private static boolean sslRequested;
+
+    @Test
+    public void utilsInitializesTlsV12ContextRatherThanSslContext() throws Exception {
+        delegateContext = SSLContext.getInstance("TLSv1.2");
+        tlsV12Requested = false;
+        sslRequested = false;
+
+        Provider provider = new RecordingProvider();
+        int providerPosition = Security.insertProviderAt(provider, 1);
+        assertTrue("The recording provider must be installed", providerPosition > 0);
+        try {
+            assertNotNull(Utils.trustAllSslSocketFactory);
+            assertTrue("Utils must request a TLSv1.2 SSLContext", tlsV12Requested);
+            assertFalse("Utils must not request an SSL SSLContext", sslRequested);
+        } finally {
+            Security.removeProvider(provider.getName());
+        }
+    }
+
+    public static final class RecordingProvider extends Provider {
+        public RecordingProvider() {
+            super("UtilsTlsProtocolRecordingProvider", 1.0,
+                    "Records SSLContext algorithms requested by Utils");
+            put("SSLContext.TLSv1.2", TlsV12RecordingSslContextSpi.class.getName());
+            put("SSLContext.SSL", SslRecordingSslContextSpi.class.getName());
+        }
+    }
+
+    public static final class TlsV12RecordingSslContextSpi extends RecordingSslContextSpi {
+        public TlsV12RecordingSslContextSpi() {
+            super(true);
+        }
+    }
+
+    public static final class SslRecordingSslContextSpi extends RecordingSslContextSpi {
+        public SslRecordingSslContextSpi() {
+            super(false);
+        }
+    }
+
+    private abstract static class RecordingSslContextSpi extends SSLContextSpi {
+        private final SSLContext delegate;
+
+        RecordingSslContextSpi(boolean tlsV12) {
+            delegate = delegateContext;
+            if (tlsV12) {
+                tlsV12Requested = true;
+            } else {
+                sslRequested = true;
+            }
+        }
+
+        @Override
+        protected void engineInit(KeyManager[] keyManagers, TrustManager[] trustManagers,
+                                  SecureRandom secureRandom) throws KeyManagementException {
+            delegate.init(keyManagers, trustManagers, secureRandom);
+        }
+
+        @Override
+        protected SSLSocketFactory engineGetSocketFactory() {
+            return delegate.getSocketFactory();
+        }
+
+        @Override
+        protected SSLServerSocketFactory engineGetServerSocketFactory() {
+            return delegate.getServerSocketFactory();
+        }
+
+        @Override
+        protected SSLEngine engineCreateSSLEngine() {
+            return delegate.createSSLEngine();
+        }
+
+        @Override
+        protected SSLEngine engineCreateSSLEngine(String host, int port) {
+            return delegate.createSSLEngine(host, port);
+        }
+
+        @Override
+        protected SSLSessionContext engineGetServerSessionContext() {
+            return delegate.getServerSessionContext();
+        }
+
+        @Override
+        protected SSLSessionContext engineGetClientSessionContext() {
+            return delegate.getClientSessionContext();
+        }
+    }
+}
````
