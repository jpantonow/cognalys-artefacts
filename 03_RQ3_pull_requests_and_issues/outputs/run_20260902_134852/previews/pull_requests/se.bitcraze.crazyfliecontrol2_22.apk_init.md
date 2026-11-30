<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Fix <init>

**Repository:** `bitcraze/crazyflie-android-client`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `73c0f0471033` |
| Solution revision | `1a143b57d4` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `941c2e2ee3c412ce4a93e38f50701af22261369b` |

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 73c0f0471033
```

This flag is a publication authorization; build success alone does not approve the finding.

---

## What does this implement/fix?

| Property | Value |
|---|---|
| Method | `<init>` |
| Class | `se.bitcraze.crazyfliecontrol.bootloader.TLSSocketFactory` |
| File | `src/se/bitcraze/crazyfliecontrol/bootloader/TLSSocketFactory.java` |
| Specification | `SSLContextSpec` |
| Analysis tool | `ape` |

## Summary

### Observed dynamic-analysis failure

The dynamic-analysis run by `ape` reported (`SSLContextSpec`) while exercising `se.bitcraze.crazyfliecontrol.bootloader.TLSSocketFactory.<init>`:

> expecting one of {TLSv1.2, TLSv1.3} but found TLS.

### Root cause

The reported detector predicate is triggered because TLSSocketFactory.<init> calls SSLContext.getInstance("TLS"). Separately, its socket configuration explicitly sets enabled protocols to TLSv1.1 and TLSv1.2.

### Correction strategy

Retain the provider-selected generic TLS SSLContext. At the created SSLSocket layer, obtain the provider-enabled protocol set, remove only explicit legacy SSL variants and TLSv1/TLSv1.0/TLSv1.1 names, retain TLSv1.2, TLSv1.3, and unknown future TLS names that were already enabled, and fail closed if no acceptable protocol remains. Do not construct a closed contemporary-version allowlist.

### Coordinated changes

- `src/se/bitcraze/crazyfliecontrol/bootloader/TLSSocketFactory.java`: Replaces the fixed TLSv1.1/TLSv1.2 array with provider-derived filtering. The helper preserves every non-legacy provider-enabled protocol, including TLSv1.2, TLSv1.3, and future names, and throws IOException before setEnabledProtocols when no acceptable protocol remains. The private checked-throw change remains compilable because all existing createSocket overrides already declare IOException.
- `src/se/bitcraze/crazyfliecontrol/bootloader/BootloaderActivity.java`: Replaces global HttpsURLConnection default-factory mutation with factory installation on this firmware-download connection before connect(). The TLS factory remains the existing implementation coordinated by the cross-file contract, and no trust manager, hostname verifier, certificate-validation behavior, or public/protected API is changed.
- `src/se/bitcraze/crazyfliecontrol/bootloader/FirmwareDownloader.java`: Installs the coordinated TLSSocketFactory on this metadata-download connection before any response operation can connect. This removes the process-wide default mutation while retaining the existing constructor failure handling and all certificate and hostname-verification defaults.

### Verification included

- Verify SSL-family names, TLSv1, TLSv1.0, and TLSv1.1 are excluded from a provider-enabled protocol list.
- Verify TLSv1.2, TLSv1.3, and an unknown future protocol name remain after filtering.
- Verify a socket with only filtered legacy protocols causes an IOException before connection use.
- Verify the affected HTTPS download connections install TLSSocketFactory without changing hostname-verification or trust behavior.
- Verify TLSSocketFactory removes legacy SSL-family names, TLSv1, TLSv1.0, and TLSv1.1 while retaining provider-enabled TLSv1.2, TLSv1.3, and unknown future protocols.
- Verify TLSSocketFactory fails closed when protocol filtering leaves no enabled protocol.
- Verify the firmware-release HttpsURLConnection receives TLSSocketFactory before connect without relying on reflection, if a compilable existing test seam is available.
- The coordinated TLSSocketFactory test coverage must verify removal of legacy SSL/TLSv1/TLSv1.0/TLSv1.1 names, retention of TLSv1.2, TLSv1.3, and unknown future protocol names, and fail-closed behavior when filtering leaves no enabled protocols.
- Connection-level validation should verify that the metadata connection receives its socket factory before connecting and that no process-wide default socket factory is changed.

### Residual review requirements

The patch remains review-only until these assumptions are confirmed:

- Provider protocol names use the standard uppercase SSL prefix and exact TLSv1, TLSv1.0, and TLSv1.1 spellings; unknown nonmatching protocol names must remain enabled by policy.
- The supplied target contains no existing test source suitable for adding the required protocol-filtering tests within this one-file edit; those tests must be supplied by the coordinated test validation.
- Endpoint compatibility and analyzer acceptance remain runtime validation concerns, including whether target Android TLS providers expose an acceptable protocol by default.
- TLSSocketFactory's constructor continues to declare KeyManagementException and NoSuchAlgorithmException as indicated by the supplied existing caller.
- When TLSSocketFactory construction fails, retaining the preexisting behavior of logging the exception and continuing with the platform connection factory is intentional; endpoint/runtime TLS compatibility should be validated during review.
- The supplied source establishes that this URL is an HttpsURLConnection; no non-HTTPS fallback is introduced.
- TLSSocketFactory construction continues to throw only KeyManagementException and NoSuchAlgorithmException, as implied by the supplied existing catch clauses.
- The supplied Android HttpsURLConnection implementation supports per-instance setSSLSocketFactory before connection; this is the standard HttpsURLConnection contract but requires runtime validation on supported Android versions.
- If TLSSocketFactory construction fails, preserving the existing catch-and-continue behavior means this request uses the platform default factory, exactly as the prior implementation did after a failed default-factory installation.

## How was this tested?

- [ ] No automated test edit was generated
- [x] Project compiles successfully (`assembleDebug`)
- [ ] Confirmed by a project maintainer

## Reviewer notes

Do not merge until these assumptions and blockers are resolved:

- TLS_PROTOCOL_FILTER_CONTRACT_NOT_TESTED: TLSv1, TLSv1.0, TLSv1.1, TLSv1.2, TLSv1.3, empty result, future protocol
- Provider protocol names use the standard uppercase SSL prefix and exact TLSv1, TLSv1.0, and TLSv1.1 spellings; unknown nonmatching protocol names must remain enabled by policy.
- The supplied target contains no existing test source suitable for adding the required protocol-filtering tests within this one-file edit; those tests must be supplied by the coordinated test validation.
- Endpoint compatibility and analyzer acceptance remain runtime validation concerns, including whether target Android TLS providers expose an acceptable protocol by default.
- TLSSocketFactory's constructor continues to declare KeyManagementException and NoSuchAlgorithmException as indicated by the supplied existing caller.
- When TLSSocketFactory construction fails, retaining the preexisting behavior of logging the exception and continuing with the platform connection factory is intentional; endpoint/runtime TLS compatibility should be validated during review.
- The supplied source establishes that this URL is an HttpsURLConnection; no non-HTTPS fallback is introduced.
- TLSSocketFactory construction continues to throw only KeyManagementException and NoSuchAlgorithmException, as implied by the supplied existing catch clauses.
- The supplied Android HttpsURLConnection implementation supports per-instance setSSLSocketFactory before connection; this is the standard HttpsURLConnection contract but requires runtime validation on supported Android versions.
- If TLSSocketFactory construction fails, preserving the existing catch-and-continue behavior means this request uses the platform default factory, exactly as the prior implementation did after a failed default-factory installation.
- This repository has no existing test infrastructure (no test/androidTest source root or *Test file), so this patch adds none and the fix is not verified automatically. Before merging, manually confirm: Legacy SSL, TLSv1, TLSv1.0, and TLSv1.1 names are removed.; TLSv1.2 and TLSv1.3 remain when originally enabled.; An unknown future TLS protocol name remains enabled.; Filtering fails closed when no acceptable protocol remains.

## Additional context

I’m an undergraduate Computer Engineering student at the University of Brasília (UnB), and this contribution is part of a research project involving software security analysis.

I’m happy to adjust the implementation to better match the project’s architecture, coding conventions, or maintainers’ recommendations.
---

## Code change preview

### Coordinated edits

#### `src/se/bitcraze/crazyfliecontrol/bootloader/TLSSocketFactory.java` — `TLSSocketFactory.enableTLSOnSocket and private protocol-filtering helpers`

````java
    private Socket enableTLSOnSocket(Socket socket) throws IOException {
        if(socket != null && (socket instanceof SSLSocket)) {
            SSLSocket sslSocket = (SSLSocket) socket;
            sslSocket.setEnabledProtocols(filterEnabledProtocols(sslSocket.getEnabledProtocols()));
        }
        return socket;
    }

    private String[] filterEnabledProtocols(String[] enabledProtocols) throws IOException {
        int secureProtocolCount = 0;
        for (String protocol : enabledProtocols) {
            if (protocol != null && !isLegacyProtocol(protocol)) {
                secureProtocolCount++;
            }
        }

        if (secureProtocolCount == 0) {
            throw new IOException("No secure TLS protocols are enabled");
        }

        String[] secureProtocols = new String[secureProtocolCount];
        int secureProtocolIndex = 0;
        for (String protocol : enabledProtocols) {
            if (protocol != null && !isLegacyProtocol(protocol)) {
                secureProtocols[secureProtocolIndex++] = protocol;
            }
        }
        return secureProtocols;
    }

    private boolean isLegacyProtocol(String protocol) {
        return protocol.startsWith("SSL")
                || "TLSv1".equals(protocol)
                || "TLSv1.0".equals(protocol)
                || "TLSv1.1".equals(protocol);
    }
````

#### `src/se/bitcraze/crazyfliecontrol/bootloader/BootloaderActivity.java` — `BootloaderActivity.DownloadTask.downloadFile`

````java
        private String downloadFile (String urlString, String fileName, String tagName) {
            InputStream input = null;
            OutputStream output = null;
            HttpsURLConnection connection = null;
            TLSSocketFactory tlsSocketFactory = null;

            // Retrofitting support for TLSv1.2, because GitHub only supports TLSv1.2
            try {
                tlsSocketFactory = new TLSSocketFactory();
            } catch (KeyManagementException | NoSuchAlgorithmException e) {
                e.printStackTrace();
            }

            try {
                URL url = new URL(urlString);
                connection = (HttpsURLConnection) url.openConnection();
                if (tlsSocketFactory != null) {
                    connection.setSSLSocketFactory(tlsSocketFactory);
                }
                connection.connect();

                // expect HTTP 200 OK, so we don't mistakenly save error report instead of the file
                if (connection.getResponseCode() != HttpsURLConnection.HTTP_OK) {
                    return "Server returned HTTP " + connection.getResponseCode() + " " + connection.getResponseMessage();
                }

                // this will be useful to display download percentage. it might be -1: server did not report the length
                int fileLength = connection.getContentLength();

                // download the file
                File outputFile = new File(BootloaderActivity.this.getExternalFilesDir(null) + "/" + BootloaderActivity.BOOTLOADER_DIR + "/" + tagName + "/", fileName);
                outputFile.getParentFile().mkdirs();
                input = connection.getInputStream();
                output = new FileOutputStream(outputFile);

                byte data[] = new byte[4096];
                long total = 0;
                int count;
                while ((count = input.read(data)) != -1) {
                    // allow canceling
                    if (isCancelled()) {
                        input.close();
                        return null;
                    }
                    total += count;
                    // publishing the progress....
                    if (fileLength > 0) { // only if total length is known
                        publishProgress((int) (total * 100 / fileLength));
                    }
                    output.write(data, 0, count);
                }
            } catch (Exception e) {
                return e.toString();
            } finally {
                try {
                    if (output != null) {
                        output.close();
                    }
                    if (input != null) {
                        input.close();
                    }
                } catch (IOException ignored) {

                }
                if (connection != null) {
                    connection.disconnect();
                }
            }
            return null;
        }
````

#### `src/se/bitcraze/crazyfliecontrol/bootloader/FirmwareDownloader.java` — `FirmwareDownloader.downloadUrl`

````java
    private String downloadUrl(String myUrl) throws IOException {
        BufferedReader reader = null;
        StringBuilder builder = new StringBuilder();
        URL url = new URL(myUrl);
        HttpsURLConnection urlConnection = (HttpsURLConnection) url.openConnection();

        // Retrofitting support for TLSv1.2, because GitHub only supports TLSv1.2
        try {
            urlConnection.setSSLSocketFactory(new TLSSocketFactory());
        } catch (KeyManagementException e) {
            e.printStackTrace();
        } catch (NoSuchAlgorithmException e) {
            e.printStackTrace();
        }

        try {
            String responseMsg = urlConnection.getResponseMessage();
            int responseCode = urlConnection.getResponseCode();

            if (responseCode == 200) {
                reader = new BufferedReader(new InputStreamReader(urlConnection.getInputStream(), "UTF-8"));
                String line;
                while ((line = reader.readLine()) != null) {
                    builder.append(line);
                }
            } else {
                Log.d(LOG_TAG, "The response is: " + responseMsg);
                return "The response is: " + responseMsg;
            }
        } finally {
            if (reader != null) {
                reader.close();
            }
            urlConnection.disconnect();
        }
        return builder.toString();
    }
````

### Unified diff

````diff
diff --git a/src/se/bitcraze/crazyfliecontrol/bootloader/BootloaderActivity.java b/src/se/bitcraze/crazyfliecontrol/bootloader/BootloaderActivity.java
index ef7db6d..b909df9 100644
--- a/src/se/bitcraze/crazyfliecontrol/bootloader/BootloaderActivity.java
+++ b/src/se/bitcraze/crazyfliecontrol/bootloader/BootloaderActivity.java
@@ -261,10 +261,11 @@ public class BootloaderActivity extends Activity {
             InputStream input = null;
             OutputStream output = null;
             HttpsURLConnection connection = null;
+            TLSSocketFactory tlsSocketFactory = null;
 
             // Retrofitting support for TLSv1.2, because GitHub only supports TLSv1.2
             try {
-                HttpsURLConnection.setDefaultSSLSocketFactory(new TLSSocketFactory());
+                tlsSocketFactory = new TLSSocketFactory();
             } catch (KeyManagementException | NoSuchAlgorithmException e) {
                 e.printStackTrace();
             }
@@ -272,6 +273,9 @@ public class BootloaderActivity extends Activity {
             try {
                 URL url = new URL(urlString);
                 connection = (HttpsURLConnection) url.openConnection();
+                if (tlsSocketFactory != null) {
+                    connection.setSSLSocketFactory(tlsSocketFactory);
+                }
                 connection.connect();
 
                 // expect HTTP 200 OK, so we don't mistakenly save error report instead of the file
diff --git a/src/se/bitcraze/crazyfliecontrol/bootloader/FirmwareDownloader.java b/src/se/bitcraze/crazyfliecontrol/bootloader/FirmwareDownloader.java
index e45e62a..66f5bb8 100644
--- a/src/se/bitcraze/crazyfliecontrol/bootloader/FirmwareDownloader.java
+++ b/src/se/bitcraze/crazyfliecontrol/bootloader/FirmwareDownloader.java
@@ -193,18 +193,17 @@ public class FirmwareDownloader {
         BufferedReader reader = null;
         StringBuilder builder = new StringBuilder();
         URL url = new URL(myUrl);
+        HttpsURLConnection urlConnection = (HttpsURLConnection) url.openConnection();
 
         // Retrofitting support for TLSv1.2, because GitHub only supports TLSv1.2
         try {
-            HttpsURLConnection.setDefaultSSLSocketFactory(new TLSSocketFactory());
+            urlConnection.setSSLSocketFactory(new TLSSocketFactory());
         } catch (KeyManagementException e) {
             e.printStackTrace();
         } catch (NoSuchAlgorithmException e) {
             e.printStackTrace();
         }
 
-        HttpsURLConnection urlConnection = (HttpsURLConnection) url.openConnection();
-
         try {
             String responseMsg = urlConnection.getResponseMessage();
             int responseCode = urlConnection.getResponseCode();
diff --git a/src/se/bitcraze/crazyfliecontrol/bootloader/TLSSocketFactory.java b/src/se/bitcraze/crazyfliecontrol/bootloader/TLSSocketFactory.java
index 85a1128..97de9af 100644
--- a/src/se/bitcraze/crazyfliecontrol/bootloader/TLSSocketFactory.java
+++ b/src/se/bitcraze/crazyfliecontrol/bootloader/TLSSocketFactory.java
@@ -67,10 +67,40 @@ public class TLSSocketFactory extends SSLSocketFactory {
         return enableTLSOnSocket(internalSSLSocketFactory.createSocket(address, port, localAddress, localPort));
     }
 
-    private Socket enableTLSOnSocket(Socket socket) {
+    private Socket enableTLSOnSocket(Socket socket) throws IOException {
         if(socket != null && (socket instanceof SSLSocket)) {
-            ((SSLSocket) socket).setEnabledProtocols(new String[] {"TLSv1.1", "TLSv1.2"});
+            SSLSocket sslSocket = (SSLSocket) socket;
+            sslSocket.setEnabledProtocols(filterEnabledProtocols(sslSocket.getEnabledProtocols()));
         }
         return socket;
     }
+
+    private String[] filterEnabledProtocols(String[] enabledProtocols) throws IOException {
+        int secureProtocolCount = 0;
+        for (String protocol : enabledProtocols) {
+            if (protocol != null && !isLegacyProtocol(protocol)) {
+                secureProtocolCount++;
+            }
+        }
+
+        if (secureProtocolCount == 0) {
+            throw new IOException("No secure TLS protocols are enabled");
+        }
+
+        String[] secureProtocols = new String[secureProtocolCount];
+        int secureProtocolIndex = 0;
+        for (String protocol : enabledProtocols) {
+            if (protocol != null && !isLegacyProtocol(protocol)) {
+                secureProtocols[secureProtocolIndex++] = protocol;
+            }
+        }
+        return secureProtocols;
+    }
+
+    private boolean isLegacyProtocol(String protocol) {
+        return protocol.startsWith("SSL")
+                || "TLSv1".equals(protocol)
+                || "TLSv1.0".equals(protocol)
+                || "TLSv1.1".equals(protocol);
+    }
 }
\ No newline at end of file
````
