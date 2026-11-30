<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Fix <init>

**Repository:** `paroj/DSub2000`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `42e63cf76e71` |
| Solution revision | `f480a9f320` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `db75a54703c23fa6086335635b2f06782da71c4b` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 42e63cf76e71
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## What does this implement/fix?

| Property | Value |
|---|---|
| Method | `<init>` |
| Class | `github.paroj.dsub2000.service.RESTMusicService` |
| File | `app/src/main/java/github/paroj/dsub2000/service/RESTMusicService.java` |
| Specification | `SSLContextSpec` |
| Analysis tool | `ape` |

## Summary

### Observed dynamic-analysis failure

The dynamic-analysis run by `ape` reported (`SSLContextSpec`) while exercising `github.paroj.dsub2000.service.RESTMusicService.<init>`:

> expecting one of {TLSv1.2, TLSv1.3} but found TLS.

### Root cause

The application passes the generic literal "TLS" to SSLContext.getInstance, while the reported SSLContextSpec predicate accepts only TLSv1.2 or TLSv1.3. The literal mismatch is confirmed; the effective negotiated protocol remains unproven.

### Correction strategy

Preserve the provider-selected generic TLS context so later protocol versions remain negotiable. Enforce the security property at the connection/socket layer by removing only explicit legacy protocol names (SSL variants, TLSv1, and TLSv1.0/TLSv1.1) from the provider-enabled protocols. Start from the provider's enabled protocols rather than constructing a closed TLSv1.2/TLSv1.3 allowlist, retain unknown future TLS versions, and fail closed if filtering leaves no protocol.

### Coordinated changes

- `app/src/main/java/github/paroj/dsub2000/service/RESTMusicService.java`: Preserves the generic provider-selected TLS context and all existing trust-manager and hostname-verifier behavior, while enforcing removal of SSL-family protocols and TLSv1/TLSv1.0/TLSv1.1 on each created TLS socket. The filtering starts from provider-enabled protocols, retains TLSv1.2, TLSv1.3, and unknown future TLS names, and throws after closing the created socket if no acceptable protocol remains. The package-private filter method is an evidence-backed non-reflective test seam for the coordinated Android test edit.
- `app/src/androidTest/java/github/paroj/dsub2000/ApplicationTest.java`: Uses the coordinated package-private RESTMusicService.filterLegacyTlsProtocols(String[]) seam directly. It proves explicit SSL and TLSv1/TLSv1.0/TLSv1.1 removal, preserves TLSv1.2, TLSv1.3, and a future TLSv1.4 name, and asserts IllegalStateException when filtering would leave no acceptable protocol.

### Verification included

- Legacy SSL, TLSv1, TLSv1.0, and TLSv1.1 names are removed.
- TLSv1.2 and TLSv1.3 remain when originally enabled.
- An unknown future TLS protocol name remains enabled.
- Filtering fails closed with IllegalStateException when no acceptable protocol remains.
- Filtering fails closed when no acceptable protocol remains.

### Residual review requirements

The patch remains review-only until these assumptions are confirmed:

- HttpsURLConnection.getDefaultSSLSocketFactory() reflects the application’s currently configured secure TLS factory; wrapping it preserves its existing certificate-validation behavior while applying the protocol filter.
- GoogleCompat provider installation does not replace an explicitly configured HttpsURLConnection default socket factory after RESTMusicService construction; endpoint validation should verify the intended provider capabilities remain available.
- The coordinated Android test source is in the RESTMusicService package, or its package declaration will be adjusted only if the supplied test source proves that is required for the package-private seam.
- Analyzer acceptance remains uncertain because a literal-only rule may still report SSLContext.getInstance("TLS") despite the effective socket-level protocol filtering.
- The Android instrumentation source set includes JUnit 3's junit.framework.TestCase, allowing conventional public test-prefixed methods without JUnit 4 runner configuration.
- Java compilation permits this source file's package declaration to differ from its directory path; moving the declared package is required to access the package-private production test seam.
- The coordinated RESTMusicService edit provides the static package-private filterLegacyTlsProtocols(String[]) contract described in previous_file_contracts.
- Runtime endpoint validation and analyzer acceptance remain review items under the requested review-only decision.

## How was this tested?

- [x] Automated test coverage added in 1 test file(s)
- [x] Project compiles successfully (`:app:assembleFlossDebugAndroidTest`)
- [ ] Confirmed by a project maintainer

## Reviewer notes

Do not merge until these assumptions and blockers are resolved:

- HttpsURLConnection.getDefaultSSLSocketFactory() reflects the application’s currently configured secure TLS factory; wrapping it preserves its existing certificate-validation behavior while applying the protocol filter.
- GoogleCompat provider installation does not replace an explicitly configured HttpsURLConnection default socket factory after RESTMusicService construction; endpoint validation should verify the intended provider capabilities remain available.
- The coordinated Android test source is in the RESTMusicService package, or its package declaration will be adjusted only if the supplied test source proves that is required for the package-private seam.
- Analyzer acceptance remains uncertain because a literal-only rule may still report SSLContext.getInstance("TLS") despite the effective socket-level protocol filtering.
- The Android instrumentation source set includes JUnit 3's junit.framework.TestCase, allowing conventional public test-prefixed methods without JUnit 4 runner configuration.
- Java compilation permits this source file's package declaration to differ from its directory path; moving the declared package is required to access the package-private production test seam.
- The coordinated RESTMusicService edit provides the static package-private filterLegacyTlsProtocols(String[]) contract described in previous_file_contracts.
- Runtime endpoint validation and analyzer acceptance remain review items under the requested review-only decision.

## Additional context

I’m an undergraduate Computer Engineering student at the University of Brasília (UnB), and this contribution is part of a research project involving software security analysis.

I’m happy to adjust the implementation to better match the project’s architecture, coding conventions, or maintainers’ recommendations.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/github/paroj/dsub2000/service/RESTMusicService.java` — `<init>`

````java
        public RESTMusicService() {
    		HttpsURLConnection.setDefaultSSLSocketFactory(new LegacyTlsFilteringSocketFactory(HttpsURLConnection.getDefaultSSLSocketFactory()));

    		TrustManager[] trustAllCerts = new TrustManager[]{
    			new X509TrustManager() {
    				public java.security.cert.X509Certificate[] getAcceptedIssuers() {
    					return null;
    				}
    				public void checkClientTrusted(
    						java.security.cert.X509Certificate[] certs, String authType) {
    				}
    				public void checkServerTrusted(
    						java.security.cert.X509Certificate[] certs, String authType) {
    				}
    			}
    		};
    		try {
    			SSLContext insecureSslContext = SSLContext.getInstance("TLS");
    			insecureSslContext.init(null, trustAllCerts, new java.security.SecureRandom());
    			insecureSslSocketFactory = new LegacyTlsFilteringSocketFactory(insecureSslContext.getSocketFactory());
    		} catch (Exception e) {
    		}

    		selfSignedHostnameVerifier = new HostnameVerifier() {
    			public boolean verify(String hostname, SSLSession session) {
    				return true;
    			}
    		};
        }

    	static String[] filterLegacyTlsProtocols(String[] enabledProtocols) {
    		if (enabledProtocols == null) {
    			throw new IllegalStateException("No TLS protocols are enabled");
    		}

    		List<String> filteredProtocols = new ArrayList<String>(enabledProtocols.length);
    		for (String protocol : enabledProtocols) {
    			if (!isLegacyTlsProtocol(protocol)) {
    				filteredProtocols.add(protocol);
    			}
    		}

    		if (filteredProtocols.isEmpty()) {
    			throw new IllegalStateException("No acceptable TLS protocols remain enabled");
    		}
    		return filteredProtocols.toArray(new String[filteredProtocols.size()]);
    	}

    	private static boolean isLegacyTlsProtocol(String protocol) {
    		return protocol != null && (protocol.startsWith("SSL")
    				|| "TLSv1".equals(protocol)
    				|| "TLSv1.0".equals(protocol)
    				|| "TLSv1.1".equals(protocol));
    	}

    	private static class LegacyTlsFilteringSocketFactory extends SSLSocketFactory {
    		private final SSLSocketFactory delegate;

    		LegacyTlsFilteringSocketFactory(SSLSocketFactory delegate) {
    			this.delegate = delegate;
    		}

    		@Override
    		public String[] getDefaultCipherSuites() {
    			return delegate.getDefaultCipherSuites();
    		}

    		@Override
    		public String[] getSupportedCipherSuites() {
    			return delegate.getSupportedCipherSuites();
    		}

    		@Override
    		public java.net.Socket createSocket() throws IOException {
    			return configureSocket(delegate.createSocket());
    		}

    		@Override
    		public java.net.Socket createSocket(String host, int port) throws IOException {
    			return configureSocket(delegate.createSocket(host, port));
    		}

    		@Override
    		public java.net.Socket createSocket(String host, int port, java.net.InetAddress localHost, int localPort) throws IOException {
    			return configureSocket(delegate.createSocket(host, port, localHost, localPort));
    		}

    		@Override
    		public java.net.Socket createSocket(java.net.InetAddress host, int port) throws IOException {
    			return configureSocket(delegate.createSocket(host, port));
    		}

    		@Override
    		public java.net.Socket createSocket(java.net.InetAddress address, int port, java.net.InetAddress localAddress, int localPort) throws IOException {
    			return configureSocket(delegate.createSocket(address, port, localAddress, localPort));
    		}

    		@Override
    		public java.net.Socket createSocket(java.net.Socket socket, String host, int port, boolean autoClose) throws IOException {
    			return configureSocket(delegate.createSocket(socket, host, port, autoClose));
    		}

    		private java.net.Socket configureSocket(java.net.Socket socket) throws IOException {
    			if (!(socket instanceof javax.net.ssl.SSLSocket)) {
    				socket.close();
    				throw new SSLException("TLS socket factory returned a non-SSL socket");
    			}

    			try {
    				javax.net.ssl.SSLSocket sslSocket = (javax.net.ssl.SSLSocket) socket;
    				sslSocket.setEnabledProtocols(filterLegacyTlsProtocols(sslSocket.getEnabledProtocols()));
    				return sslSocket;
    			} catch (RuntimeException e) {
    				try {
    					socket.close();
    				} catch (IOException ignored) {
    				}
    				throw e;
    			}
    		}
    	}
````

#### `app/src/androidTest/java/github/paroj/dsub2000/ApplicationTest.java` — `ApplicationTest`

````java
package github.paroj.dsub2000.service;

import junit.framework.TestCase;

/**
 * <a href="http://d.android.com/tools/testing/testing_android.html">Testing Fundamentals</a>
 */
public class ApplicationTest extends TestCase {
	public ApplicationTest() {
	}

	public void testFilterLegacyTlsProtocolsRemovesOnlyLegacyProtocols() {
		String[] filteredProtocols = RESTMusicService.filterLegacyTlsProtocols(new String[] {
				"SSL",
				"SSLv3",
				"TLSv1",
				"TLSv1.0",
				"TLSv1.1",
				"TLSv1.2",
				"TLSv1.3",
				"TLSv1.4"
		});

		assertDoesNotContain(filteredProtocols, "SSL");
		assertDoesNotContain(filteredProtocols, "SSLv3");
		assertDoesNotContain(filteredProtocols, "TLSv1");
		assertDoesNotContain(filteredProtocols, "TLSv1.0");
		assertDoesNotContain(filteredProtocols, "TLSv1.1");
		assertContains(filteredProtocols, "TLSv1.2");
		assertContains(filteredProtocols, "TLSv1.3");
		assertContains(filteredProtocols, "TLSv1.4");
	}

	public void testFilterLegacyTlsProtocolsFailsClosedWithoutAcceptableProtocol() {
		try {
			RESTMusicService.filterLegacyTlsProtocols(new String[] {
					"SSLv3",
					"TLSv1",
					"TLSv1.0",
					"TLSv1.1"
			});
			fail("Expected filtering an all-legacy protocol set to fail closed");
		} catch (IllegalStateException expected) {
			// Expected: no provider-enabled protocol remains safe to use.
		}
	}

	private void assertContains(String[] protocols, String expectedProtocol) {
		for (String protocol : protocols) {
			if (expectedProtocol.equals(protocol)) {
				return;
			}
		}
		fail("Expected protocol to remain enabled: " + expectedProtocol);
	}

	private void assertDoesNotContain(String[] protocols, String unwantedProtocol) {
		for (String protocol : protocols) {
			assertFalse("Legacy protocol must be removed: " + unwantedProtocol,
					unwantedProtocol.equals(protocol));
		}
	}
}
````

### Unified diff

````diff
diff --git a/app/src/androidTest/java/github/paroj/dsub2000/ApplicationTest.java b/app/src/androidTest/java/github/paroj/dsub2000/ApplicationTest.java
index 37a89f8..7832d6c 100644
--- a/app/src/androidTest/java/github/paroj/dsub2000/ApplicationTest.java
+++ b/app/src/androidTest/java/github/paroj/dsub2000/ApplicationTest.java
@@ -1,9 +1,63 @@
-package github.paroj.dsub2000;
+package github.paroj.dsub2000.service;
+
+import junit.framework.TestCase;
 
 /**
  * <a href="http://d.android.com/tools/testing/testing_android.html">Testing Fundamentals</a>
  */
-public class ApplicationTest {
+public class ApplicationTest extends TestCase {
 	public ApplicationTest() {
 	}
+
+	public void testFilterLegacyTlsProtocolsRemovesOnlyLegacyProtocols() {
+		String[] filteredProtocols = RESTMusicService.filterLegacyTlsProtocols(new String[] {
+				"SSL",
+				"SSLv3",
+				"TLSv1",
+				"TLSv1.0",
+				"TLSv1.1",
+				"TLSv1.2",
+				"TLSv1.3",
+				"TLSv1.4"
+		});
+
+		assertDoesNotContain(filteredProtocols, "SSL");
+		assertDoesNotContain(filteredProtocols, "SSLv3");
+		assertDoesNotContain(filteredProtocols, "TLSv1");
+		assertDoesNotContain(filteredProtocols, "TLSv1.0");
+		assertDoesNotContain(filteredProtocols, "TLSv1.1");
+		assertContains(filteredProtocols, "TLSv1.2");
+		assertContains(filteredProtocols, "TLSv1.3");
+		assertContains(filteredProtocols, "TLSv1.4");
+	}
+
+	public void testFilterLegacyTlsProtocolsFailsClosedWithoutAcceptableProtocol() {
+		try {
+			RESTMusicService.filterLegacyTlsProtocols(new String[] {
+					"SSLv3",
+					"TLSv1",
+					"TLSv1.0",
+					"TLSv1.1"
+			});
+			fail("Expected filtering an all-legacy protocol set to fail closed");
+		} catch (IllegalStateException expected) {
+			// Expected: no provider-enabled protocol remains safe to use.
+		}
+	}
+
+	private void assertContains(String[] protocols, String expectedProtocol) {
+		for (String protocol : protocols) {
+			if (expectedProtocol.equals(protocol)) {
+				return;
+			}
+		}
+		fail("Expected protocol to remain enabled: " + expectedProtocol);
+	}
+
+	private void assertDoesNotContain(String[] protocols, String unwantedProtocol) {
+		for (String protocol : protocols) {
+			assertFalse("Legacy protocol must be removed: " + unwantedProtocol,
+					unwantedProtocol.equals(protocol));
+		}
+	}
 }
\ No newline at end of file
diff --git a/app/src/main/java/github/paroj/dsub2000/service/RESTMusicService.java b/app/src/main/java/github/paroj/dsub2000/service/RESTMusicService.java
index 8ba6bca..84d54ac 100644
--- a/app/src/main/java/github/paroj/dsub2000/service/RESTMusicService.java
+++ b/app/src/main/java/github/paroj/dsub2000/service/RESTMusicService.java
@@ -119,34 +119,127 @@ public class RESTMusicService implements MusicService {
 	private Integer instance;
 	private boolean hasInstalledGoogleSSL = false;
 
-    public RESTMusicService() {
-		TrustManager[] trustAllCerts = new TrustManager[]{
-			new X509TrustManager() {
-				public java.security.cert.X509Certificate[] getAcceptedIssuers() {
-					return null;
-				}
-				public void checkClientTrusted(
-						java.security.cert.X509Certificate[] certs, String authType) {
-				}
-				public void checkServerTrusted(
-						java.security.cert.X509Certificate[] certs, String authType) {
-				}
-			}
-		};
-		try {
-			SSLContext insecureSslContext = SSLContext.getInstance("TLS");
-			insecureSslContext.init(null, trustAllCerts, new java.security.SecureRandom());
-			insecureSslSocketFactory = insecureSslContext.getSocketFactory();
-		} catch (Exception e) {
-		}
-
-		selfSignedHostnameVerifier = new HostnameVerifier() {
-			public boolean verify(String hostname, SSLSession session) {
-				return true;
-			}
-		};
-    }
+        public RESTMusicService() {
+    		HttpsURLConnection.setDefaultSSLSocketFactory(new LegacyTlsFilteringSocketFactory(HttpsURLConnection.getDefaultSSLSocketFactory()));
+
+    		TrustManager[] trustAllCerts = new TrustManager[]{
+    			new X509TrustManager() {
+    				public java.security.cert.X509Certificate[] getAcceptedIssuers() {
+    					return null;
+    				}
+    				public void checkClientTrusted(
+    						java.security.cert.X509Certificate[] certs, String authType) {
+    				}
+    				public void checkServerTrusted(
+    						java.security.cert.X509Certificate[] certs, String authType) {
+    				}
+    			}
+    		};
+    		try {
+    			SSLContext insecureSslContext = SSLContext.getInstance("TLS");
+    			insecureSslContext.init(null, trustAllCerts, new java.security.SecureRandom());
+    			insecureSslSocketFactory = new LegacyTlsFilteringSocketFactory(insecureSslContext.getSocketFactory());
+    		} catch (Exception e) {
+    		}
+
+    		selfSignedHostnameVerifier = new HostnameVerifier() {
+    			public boolean verify(String hostname, SSLSession session) {
+    				return true;
+    			}
+    		};
+        }
 
+    	static String[] filterLegacyTlsProtocols(String[] enabledProtocols) {
+    		if (enabledProtocols == null) {
+    			throw new IllegalStateException("No TLS protocols are enabled");
+    		}
+
+    		List<String> filteredProtocols = new ArrayList<String>(enabledProtocols.length);
+    		for (String protocol : enabledProtocols) {
+    			if (!isLegacyTlsProtocol(protocol)) {
+    				filteredProtocols.add(protocol);
+    			}
+    		}
+
+    		if (filteredProtocols.isEmpty()) {
+    			throw new IllegalStateException("No acceptable TLS protocols remain enabled");
+    		}
+    		return filteredProtocols.toArray(new String[filteredProtocols.size()]);
+    	}
+
+    	private static boolean isLegacyTlsProtocol(String protocol) {
+    		return protocol != null && (protocol.startsWith("SSL")
+    				|| "TLSv1".equals(protocol)
+    				|| "TLSv1.0".equals(protocol)
+    				|| "TLSv1.1".equals(protocol));
+    	}
+
+    	private static class LegacyTlsFilteringSocketFactory extends SSLSocketFactory {
+    		private final SSLSocketFactory delegate;
+
+    		LegacyTlsFilteringSocketFactory(SSLSocketFactory delegate) {
+    			this.delegate = delegate;
+    		}
+
+    		@Override
+    		public String[] getDefaultCipherSuites() {
+    			return delegate.getDefaultCipherSuites();
+    		}
+
+    		@Override
+    		public String[] getSupportedCipherSuites() {
+    			return delegate.getSupportedCipherSuites();
+    		}
+
+    		@Override
+    		public java.net.Socket createSocket() throws IOException {
+    			return configureSocket(delegate.createSocket());
+    		}
+
+    		@Override
+    		public java.net.Socket createSocket(String host, int port) throws IOException {
+    			return configureSocket(delegate.createSocket(host, port));
+    		}
+
+    		@Override
+    		public java.net.Socket createSocket(String host, int port, java.net.InetAddress localHost, int localPort) throws IOException {
+    			return configureSocket(delegate.createSocket(host, port, localHost, localPort));
+    		}
+
+    		@Override
+    		public java.net.Socket createSocket(java.net.InetAddress host, int port) throws IOException {
+    			return configureSocket(delegate.createSocket(host, port));
+    		}
+
+    		@Override
+    		public java.net.Socket createSocket(java.net.InetAddress address, int port, java.net.InetAddress localAddress, int localPort) throws IOException {
+    			return configureSocket(delegate.createSocket(address, port, localAddress, localPort));
+    		}
+
+    		@Override
+    		public java.net.Socket createSocket(java.net.Socket socket, String host, int port, boolean autoClose) throws IOException {
+    			return configureSocket(delegate.createSocket(socket, host, port, autoClose));
+    		}
+
+    		private java.net.Socket configureSocket(java.net.Socket socket) throws IOException {
+    			if (!(socket instanceof javax.net.ssl.SSLSocket)) {
+    				socket.close();
+    				throw new SSLException("TLS socket factory returned a non-SSL socket");
+    			}
+
+    			try {
+    				javax.net.ssl.SSLSocket sslSocket = (javax.net.ssl.SSLSocket) socket;
+    				sslSocket.setEnabledProtocols(filterLegacyTlsProtocols(sslSocket.getEnabledProtocols()));
+    				return sslSocket;
+    			} catch (RuntimeException e) {
+    				try {
+    					socket.close();
+    				} catch (IOException ignored) {
+    				}
+    				throw e;
+    			}
+    		}
+    	}
     @Override
     public void ping(Context context, ProgressListener progressListener) throws Exception {
         Reader reader = getReader(context, progressListener, "ping");
````
