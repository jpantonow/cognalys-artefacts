<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Validate server certificates and hostnames by default

**Repository:** `Ashinch/ReadYou`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `6d0a3cf73013` |
| Solution revision | `e0cabb12cf` |
| Preview status | `READY_FOR_PUBLICATION_WITH_NOTES` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `a514835b82a27a478ed7f8191b78eab22ddc174a` |
| Draft rounds | `1 redraft after a refusal` |

**Read this draft first:** it stood only after 1 redraft after a refusal; the checks that refused this unit before passed it now, so read the diff closely before approving.

**Notes before approving** (for you; not part of the pull request):

- maintainer_decision: The maintainer must confirm the change from accepting arbitrary certificates and hostnames by default to validating them, including the effect on user-configured servers and client-certificate users.
- runtime_behavior: Verify on an Android device that system and installed user CAs work, hostname and certificate failures are rejected by default, and client-certificate authentication remains functional.
- Maintainer confirmation is required for the stricter default, including its effect on user-configured servers and client-certificate users.
- On an Android device, verify system and user-installed CA trust, rejection of untrusted certificates and hostname mismatches, client-certificate authentication, and explicitly selected trust-all behavior.
- Run the module build, existing unit tests, androidTest compilation, and an analyzer recheck. Explicit trust-all may still trigger the reported predicate.

This draft was generated for review and passed every check after validation; it is recommended for publication with the notes below. Read the diff, then authorize this exact finding with:

```bash
--approve-reviewed-finding 6d0a3cf73013
```

Notes from the verdict after validation:

- maintainer_decision: The maintainer must confirm the change from accepting arbitrary certificates and hostnames by default to validating them, including the effect on user-configured servers and client-certificate users.
- runtime_behavior: Verify on an Android device that system and installed user CAs work, hostname and certificate failures are rejected by default, and client-certificate authentication remains functional.
- Maintainer confirmation is required for the stricter default, including its effect on user-configured servers and client-certificate users.
- On an Android device, verify system and user-installed CA trust, rejection of untrusted certificates and hostname mismatches, client-certificate authentication, and explicitly selected trust-all behavior.
- Run the module build, existing unit tests, androidTest compilation, and an analyzer recheck. Explicit trust-all may still trigger the reported predicate.

---

In `setupSsl`, the injected client currently accepts every server certificate and hostname by default. RVSec’s rule flagged the `SSLContext.init` call because its application-defined trust manager was not observed coming from a `TrustManagerFactory`.

I changed the default in `app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt` to validate TLS connections, while keeping trust-all behavior available when explicitly requested. Clients using the injected client can no longer connect by default to servers with untrusted or hostname-mismatched certificates.

Servers whose certificate the system does not trust (self-signed or from a private CA), accepted silently until now, are rejected. The added network security config lets their users install that CA on the device; without it Android ignores user-installed CAs for apps targeting API 24 or later.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`:app:assembleFdroidDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt` — `cachingHttpClient trustAllCerts default`

````kotlin
    trustAllCerts: Boolean = false,
````

#### `app/src/main/res/xml/network_security_config.xml` — `network_security_config.xml`

````text
<?xml version="1.0" encoding="utf-8"?>
<network-security-config>
    <base-config cleartextTrafficPermitted="true">
        <trust-anchors>
            <certificates src="system" />
            <certificates src="user" />
        </trust-anchors>
    </base-config>
</network-security-config>
````

#### `app/src/main/AndroidManifest.xml` — `AndroidManifest.xml`

````text
<application
        android:networkSecurityConfig="@xml/network_security_config"
        
````

### Unified diff

````diff
diff --git a/app/src/main/AndroidManifest.xml b/app/src/main/AndroidManifest.xml
index 11fb45d..1baa634 100644
--- a/app/src/main/AndroidManifest.xml
+++ b/app/src/main/AndroidManifest.xml
@@ -31,6 +31,7 @@
     </queries>
 
     <application
+        android:networkSecurityConfig="@xml/network_security_config"
         android:name=".infrastructure.android.AndroidApp"
         android:allowBackup="true"
         android:enableOnBackInvokedCallback="false"
diff --git a/app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt b/app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt
index 45edfa5..24459a4 100644
--- a/app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt
+++ b/app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt
@@ -70,7 +70,7 @@ fun cachingHttpClient(
     context: Context,
     cacheDirectory: File? = null,
     cacheSize: Long = 10L * 1024L * 1024L,
-    trustAllCerts: Boolean = true,
+    trustAllCerts: Boolean = false,
     connectTimeoutSecs: Long = 30L,
     readTimeoutSecs: Long = 30L,
     clientCertificateAlias: String? = null,
diff --git a/app/src/main/res/xml/network_security_config.xml b/app/src/main/res/xml/network_security_config.xml
new file mode 100644
index 0000000..8a76775
--- /dev/null
+++ b/app/src/main/res/xml/network_security_config.xml
@@ -0,0 +1,9 @@
+<?xml version="1.0" encoding="utf-8"?>
+<network-security-config>
+    <base-config cleartextTrafficPermitted="true">
+        <trust-anchors>
+            <certificates src="system" />
+            <certificates src="user" />
+        </trust-anchors>
+    </base-config>
+</network-security-config>
````
