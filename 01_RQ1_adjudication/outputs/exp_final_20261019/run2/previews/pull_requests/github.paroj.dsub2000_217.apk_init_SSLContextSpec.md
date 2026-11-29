<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use platform trust managers for REST TLS

**Repository:** `paroj/DSub2000`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `f167efd80107` |
| Solution revision | `6514d2f4ef` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `bd82955d90fbffe48850ca0547a4a82d22b81947` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding f167efd80107
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## Summary

Affects `RESTMusicService.<init>` in `app/src/main/java/github/paroj/dsub2000/service/RESTMusicService.java`.

I found that `RESTMusicService` locally created an accept-all `X509TrustManager` with empty trust checks and passed it to `SSLContext.init`; it also installed a hostname verifier that always returned true. This violates the SSLContextSpec tool rule because the trust manager did not come from `TrustManagerFactory`.

I replaced it with platform-default trust managers from `TrustManagerFactory` and removed the accept-all hostname-verifier override. The existing `TLS` context selector, conditional HTTPS configuration, and public accessors remain, while connections now use platform trust validation and normal hostname verification.

I found this while running the app under RVSec, a runtime-verification tool that watches the app's calls to the Java cryptography and TLS APIs and checks each sequence of calls against usage rules written in CrySL. `SSLContextSpec` is the rule this code did not satisfy.

## How was this tested?

- No automated test was added in this change
- [x] Project compiles successfully (`:app:assembleFlossDebug`)

---

*I'm an undergraduate Computer Engineering student at the University of Brasília (UnB); this contribution is part of a research project on the analysis of Android apps, and I'm happy to adjust it to match the project's conventions.*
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
import javax.net.ssl.TrustManagerFactory;
````

#### `app/src/main/java/github/paroj/dsub2000/service/RESTMusicService.java` — `RESTMusicService TLS configuration state`

````java
	private SSLSocketFactory sslSocketFactory;
````

#### `app/src/main/java/github/paroj/dsub2000/service/RESTMusicService.java` — `RESTMusicService.<init>`

````java
    public RESTMusicService() {
        try {
            TrustManagerFactory trustManagerFactory = TrustManagerFactory.getInstance(TrustManagerFactory.getDefaultAlgorithm());
            trustManagerFactory.init((java.security.KeyStore) null);
            SSLContext sslContext = SSLContext.getInstance("TLS");
            sslContext.init(null, trustManagerFactory.getTrustManagers(), new java.security.SecureRandom());
            sslSocketFactory = createLegacyTlsFilteringSocketFactory(sslContext.getSocketFactory());
        } catch (Exception e) {
        }
    }
````

#### `app/src/main/java/github/paroj/dsub2000/service/RESTMusicService.java` — `RESTMusicService.getConnectionDirect(Context, String, Map<String, String>, int)`

````java
		if(connection instanceof HttpsURLConnection) {
			HttpsURLConnection sslConnection = (HttpsURLConnection) connection;
			if(Util.isAllowInsecureEnabled(context, getInstance(context))) {
				sslConnection.setSSLSocketFactory(sslSocketFactory);
			} else {
				sslConnection.setSSLSocketFactory(createLegacyTlsFilteringSocketFactory(HttpsURLConnection.getDefaultSSLSocketFactory()));
			}
		}
````

#### `app/src/main/java/github/paroj/dsub2000/service/RESTMusicService.java` — `RESTMusicService.getInsecureSSLSocketFactory and getInsecureHostNameVerifier`

````java
	public SSLSocketFactory getInsecureSSLSocketFactory() {
		return sslSocketFactory;
	}
	public HostnameVerifier getInsecureHostNameVerifier() {
		return HttpsURLConnection.getDefaultHostnameVerifier();
	}
````

### Unified diff

````diff
diff --git a/app/src/main/java/github/paroj/dsub2000/service/RESTMusicService.java b/app/src/main/java/github/paroj/dsub2000/service/RESTMusicService.java
index b8abc3f..c639194 100644
--- a/app/src/main/java/github/paroj/dsub2000/service/RESTMusicService.java
+++ b/app/src/main/java/github/paroj/dsub2000/service/RESTMusicService.java
@@ -92,10 +92,8 @@ import javax.net.ssl.HostnameVerifier;
 import javax.net.ssl.HttpsURLConnection;
 import javax.net.ssl.SSLContext;
 import javax.net.ssl.SSLException;
-import javax.net.ssl.SSLSession;
 import javax.net.ssl.SSLSocketFactory;
-import javax.net.ssl.TrustManager;
-import javax.net.ssl.X509TrustManager;
+import javax.net.ssl.TrustManagerFactory;
 
 public class RESTMusicService implements MusicService {
 
@@ -111,8 +109,7 @@ public class RESTMusicService implements MusicService {
     private static final int HTTP_REQUEST_MAX_ATTEMPTS = 5;
     private static final long REDIRECTION_CHECK_INTERVAL_MILLIS = 60L * 60L * 1000L;
 
-	private SSLSocketFactory insecureSslSocketFactory;
-	private HostnameVerifier selfSignedHostnameVerifier;
+	private SSLSocketFactory sslSocketFactory;
     private long redirectionLastChecked;
     private int redirectionNetworkType = -1;
     private String redirectFrom;
@@ -121,31 +118,14 @@ public class RESTMusicService implements MusicService {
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
+            SSLContext sslContext = SSLContext.getInstance("TLS");
+            sslContext.init(null, trustManagerFactory.getTrustManagers(), new java.security.SecureRandom());
+            sslSocketFactory = createLegacyTlsFilteringSocketFactory(sslContext.getSocketFactory());
         } catch (Exception e) {
         }
-
-        selfSignedHostnameVerifier = new HostnameVerifier() {
-            public boolean verify(String hostname, SSLSession session) {
-                return true;
-            }
-        };
     }
 
     public static String[] filterLegacyTlsProtocols(String[] enabledProtocols) {
@@ -2078,9 +2058,7 @@ public class RESTMusicService implements MusicService {
 		if(connection instanceof HttpsURLConnection) {
 			HttpsURLConnection sslConnection = (HttpsURLConnection) connection;
 			if(Util.isAllowInsecureEnabled(context, getInstance(context))) {
-				// if we allow insecure connections, disable ssl checks
-				sslConnection.setSSLSocketFactory(insecureSslSocketFactory);
-				sslConnection.setHostnameVerifier(selfSignedHostnameVerifier);
+				sslConnection.setSSLSocketFactory(sslSocketFactory);
 			} else {
 				sslConnection.setSSLSocketFactory(createLegacyTlsFilteringSocketFactory(HttpsURLConnection.getDefaultSSLSocketFactory()));
 			}
@@ -2197,9 +2175,9 @@ public class RESTMusicService implements MusicService {
 	}
 
 	public SSLSocketFactory getInsecureSSLSocketFactory() {
-		return insecureSslSocketFactory;
+		return sslSocketFactory;
 	}
 	public HostnameVerifier getInsecureHostNameVerifier() {
-		return selfSignedHostnameVerifier;
+		return HttpsURLConnection.getDefaultHostnameVerifier();
 	}
 }
````
