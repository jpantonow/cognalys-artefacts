<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use certificate and hostname validation by default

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
| Commit | `c0d5f82e9d6ae48cc5e4141da0cbb296ff254b9c` |

**Notes before approving** (for you; not part of the pull request):

- maintainer_decision: The maintainer must confirm the authorized default change: servers with untrusted certificates or mismatched hostnames will no longer connect by default. Users of private CAs may install their CA using the supplied configuration.
- runtime_behavior: Verify on a device that platform and user-installed CA validation, hostname verification, and client-certificate authentication work as intended.
- Maintainer review: confirm the default rejection of untrusted certificates and hostname mismatches, including the impact on user-configured servers.
- Device validation: check valid chains and matching hostnames, rejection of untrusted chains and mismatches, user-installed CA trust, client-certificate authentication, and explicitly requested trust-all behavior.

This draft was generated for review and passed every check after validation; it is recommended for publication with the notes below. Read the diff, then authorize this exact finding with:

```bash
--approve-reviewed-finding 6d0a3cf73013
```

Notes from the verdict after validation:

- maintainer_decision: The maintainer must confirm the authorized default change: servers with untrusted certificates or mismatched hostnames will no longer connect by default. Users of private CAs may install their CA using the supplied configuration.
- runtime_behavior: Verify on a device that platform and user-installed CA validation, hostname verification, and client-certificate authentication work as intended.
- settled by validation: The explicit trust-all path retains the custom manager passed to SSLContext.init. A whole-file check for the reported predicate can therefore still find it; the pipeline recheck must determine whether the policy-compliant change passes.
- Maintainer review: confirm the default rejection of untrusted certificates and hostname mismatches, including the impact on user-configured servers.
- Device validation: check valid chains and matching hostnames, rejection of untrusted chains and mismatches, user-installed CA trust, client-certificate authentication, and explicitly requested trust-all behavior.

---

In `setupSsl`, the default trust-all branch accepts server certificates without checking them and accepts every hostname. RVSec reports that `SSLContext.init` receives an app-defined trust manager not observed coming from a `TrustManagerFactory`.

I switch the default to the existing validating path, so the call no longer uses that trust-all manager by default. Explicit trust-all and client-certificate support remain available. Users can no longer connect by default to servers with untrusted certificates or mismatched hostnames.

Servers whose certificate the system does not trust (self-signed or from a private CA), accepted silently until now, are rejected. The added network security config lets their users install that CA on the device; without it Android ignores user-installed CAs for apps targeting API 24 or later.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`:app:assembleFdroidDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/me/ash/reader/infrastructure/di/OkHttpClientModule.kt` — `trustAllCerts`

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
