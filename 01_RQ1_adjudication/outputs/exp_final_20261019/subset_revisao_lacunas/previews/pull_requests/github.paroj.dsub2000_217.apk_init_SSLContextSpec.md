<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use platform trust managers for HTTPS connections

**Repository:** `paroj/DSub2000`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `f167efd80107` |
| Solution revision | `bdb9da953d` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `c917397867c4e8142629a286add83f5f914d6d32` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding f167efd80107
```

This flag is a publication authorization; build success alone does not approve the finding.

---

Affects `RESTMusicService.<init>` in `app/src/main/java/github/paroj/dsub2000/service/RESTMusicService.java`.

I found that `RESTMusicService` built an anonymous trust manager with empty certificate checks and passed it to `SSLContext.init`. It also installed a hostname verifier that accepted every hostname, which does not meet the `SSLContextSpec` usage rule requiring trust managers from a `TrustManagerFactory`.

I replaced those components with trust managers initialized from the platform default trust store and the default hostname verifier. The existing HTTPS configuration path and public getters remain, but now return platform-validating components. If TLS-context initialization fails, the service retains the platform default socket factory and logs a warning.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`:app:assembleFlossDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/github/paroj/dsub2000/service/RESTMusicService.java` — `TLS imports`

````java
import javax.net.ssl.HostnameVerifier;
import javax.net.ssl.HttpsURLConnection;
import javax.net.ssl.SSLContext;
import javax.net.ssl.SSLException;
import javax.net.ssl.SSLSocketFactory;
import javax.net.ssl.TrustManager;
import javax.net.ssl.TrustManagerFactory;
````

#### `app/src/main/java/github/paroj/dsub2000/service/RESTMusicService.java` — `RESTMusicService TLS fields`

````java
	private SSLSocketFactory platformSslSocketFactory = createLegacyTlsFilteringSocketFactory((SSLSocketFactory) SSLSocketFactory.getDefault());
	private HostnameVerifier platformHostnameVerifier = HttpsURLConnection.getDefaultHostnameVerifier();
````

#### `app/src/main/java/github/paroj/dsub2000/service/RESTMusicService.java` — `RESTMusicService.<init>`

````java
    public RESTMusicService() {
        try {
            TrustManagerFactory trustManagerFactory = TrustManagerFactory.getInstance(TrustManagerFactory.getDefaultAlgorithm());
            trustManagerFactory.init(null);
            TrustManager[] platformTrustManagers = trustManagerFactory.getTrustManagers();

            SSLContext platformSslContext = SSLContext.getInstance("TLS");
            platformSslContext.init(null, platformTrustManagers, null);
            platformSslSocketFactory = createLegacyTlsFilteringSocketFactory(platformSslContext.getSocketFactory());
        } catch (Exception e) {
            Log.w(TAG, "Failed to initialize platform TLS context; using the platform default socket factory", e);
        }

        platformHostnameVerifier = HttpsURLConnection.getDefaultHostnameVerifier();
    }
````

#### `app/src/main/java/github/paroj/dsub2000/service/RESTMusicService.java` — `RESTMusicService.getConnectionDirect`

````java
		if(connection instanceof HttpsURLConnection) {
			// The preference still permits HTTP URLs, but HTTPS always uses platform certificate and hostname validation.
			HttpsURLConnection sslConnection = (HttpsURLConnection) connection;
			sslConnection.setSSLSocketFactory(platformSslSocketFactory);
			sslConnection.setHostnameVerifier(platformHostnameVerifier);
		}
````

#### `app/src/main/java/github/paroj/dsub2000/service/RESTMusicService.java` — `RESTMusicService TLS accessors`

````java
	public SSLSocketFactory getInsecureSSLSocketFactory() {
		return platformSslSocketFactory;
	}
	public HostnameVerifier getInsecureHostNameVerifier() {
		return platformHostnameVerifier;
	}
````

#### `app/src/main/java/github/paroj/dsub2000/service/RESTMusicService.java` — `RESTMusicService.RESTMusicService`

````java
            trustManagerFactory.init((java.security.KeyStore) null);
````

### Unified diff

````diff
diff --git a/app/src/main/java/github/paroj/dsub2000/service/RESTMusicService.java b/app/src/main/java/github/paroj/dsub2000/service/RESTMusicService.java
index b8abc3f..837d09a 100644
--- a/app/src/main/java/github/paroj/dsub2000/service/RESTMusicService.java
+++ b/app/src/main/java/github/paroj/dsub2000/service/RESTMusicService.java
@@ -92,10 +92,9 @@ import javax.net.ssl.HostnameVerifier;
 import javax.net.ssl.HttpsURLConnection;
 import javax.net.ssl.SSLContext;
 import javax.net.ssl.SSLException;
-import javax.net.ssl.SSLSession;
 import javax.net.ssl.SSLSocketFactory;
 import javax.net.ssl.TrustManager;
-import javax.net.ssl.X509TrustManager;
+import javax.net.ssl.TrustManagerFactory;
 
 public class RESTMusicService implements MusicService {
 
@@ -111,8 +110,8 @@ public class RESTMusicService implements MusicService {
     private static final int HTTP_REQUEST_MAX_ATTEMPTS = 5;
     private static final long REDIRECTION_CHECK_INTERVAL_MILLIS = 60L * 60L * 1000L;
 
-	private SSLSocketFactory insecureSslSocketFactory;
-	private HostnameVerifier selfSignedHostnameVerifier;
+	private SSLSocketFactory platformSslSocketFactory = createLegacyTlsFilteringSocketFactory((SSLSocketFactory) SSLSocketFactory.getDefault());
+	private HostnameVerifier platformHostnameVerifier = HttpsURLConnection.getDefaultHostnameVerifier();
     private long redirectionLastChecked;
     private int redirectionNetworkType = -1;
     private String redirectFrom;
@@ -121,31 +120,19 @@ public class RESTMusicService implements MusicService {
 	private boolean hasInstalledGoogleSSL = false;
 
     public RESTMusicService() {
-        TrustManager[] trustAllCerts = new TrustManager[] {
-            new X509TrustManager() {
-                public java.security.cert.X509Certificate[] getAcceptedIssuers() {
-                    return new java.security.cert.X509Certificate[0];
-                }
-                public void checkClientTrusted(
-                        java.security.cert.X509Certificate[] certs, String authType) {
-                }
-                public void checkServerTrusted(
-                        java.security.cert.X509Certificate[] certs, String authType) {
-                }
-            }
-        };
         try {
-            SSLContext insecureSslContext = SSLContext.getInstance("TLS");
-            insecureSslContext.init(null, trustAllCerts, new java.security.SecureRandom());
-            insecureSslSocketFactory = createLegacyTlsFilteringSocketFactory(insecureSslContext.getSocketFactory());
+            TrustManagerFactory trustManagerFactory = TrustManagerFactory.getInstance(TrustManagerFactory.getDefaultAlgorithm());
+            trustManagerFactory.init((java.security.KeyStore) null);
+            TrustManager[] platformTrustManagers = trustManagerFactory.getTrustManagers();
+
+            SSLContext platformSslContext = SSLContext.getInstance("TLS");
+            platformSslContext.init(null, platformTrustManagers, null);
+            platformSslSocketFactory = createLegacyTlsFilteringSocketFactory(platformSslContext.getSocketFactory());
         } catch (Exception e) {
+            Log.w(TAG, "Failed to initialize platform TLS context; using the platform default socket factory", e);
         }
 
-        selfSignedHostnameVerifier = new HostnameVerifier() {
-            public boolean verify(String hostname, SSLSession session) {
-                return true;
-            }
-        };
+        platformHostnameVerifier = HttpsURLConnection.getDefaultHostnameVerifier();
     }
 
     public static String[] filterLegacyTlsProtocols(String[] enabledProtocols) {
@@ -2076,14 +2063,10 @@ public class RESTMusicService implements MusicService {
 		}
 
 		if(connection instanceof HttpsURLConnection) {
+			// The preference still permits HTTP URLs, but HTTPS always uses platform certificate and hostname validation.
 			HttpsURLConnection sslConnection = (HttpsURLConnection) connection;
-			if(Util.isAllowInsecureEnabled(context, getInstance(context))) {
-				// if we allow insecure connections, disable ssl checks
-				sslConnection.setSSLSocketFactory(insecureSslSocketFactory);
-				sslConnection.setHostnameVerifier(selfSignedHostnameVerifier);
-			} else {
-				sslConnection.setSSLSocketFactory(createLegacyTlsFilteringSocketFactory(HttpsURLConnection.getDefaultSSLSocketFactory()));
-			}
+			sslConnection.setSSLSocketFactory(platformSslSocketFactory);
+			sslConnection.setHostnameVerifier(platformHostnameVerifier);
 		}
 
 		SharedPreferences prefs = Util.getPreferences(context);
@@ -2197,9 +2180,9 @@ public class RESTMusicService implements MusicService {
 	}
 
 	public SSLSocketFactory getInsecureSSLSocketFactory() {
-		return insecureSslSocketFactory;
+		return platformSslSocketFactory;
 	}
 	public HostnameVerifier getInsecureHostNameVerifier() {
-		return selfSignedHostnameVerifier;
+		return platformHostnameVerifier;
 	}
 }
````
