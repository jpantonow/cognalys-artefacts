<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Remove the unused key manager factory initialization

**Repository:** `FliegendeWurst/TriliumDroid`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `75875e2caca6` |
| Solution revision | `c3cf5a7391` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `c9da3caba2223056c0e25623be2479ca29890ce5` |

**Notes before approving** (for you; not part of the pull request):

- compatibility_contract: A reviewer must establish that the replacement preserves the intended certificate and hostname acceptance behavior rather than silently changing what the app trusts.
- runtime_behavior: Device testing must establish that ordinary TLS, the selected server certificate, hostname handling, and KeyChain mTLS continue to work. The automated pipeline does not exercise these paths.
- compatibility_contract: A review candidate must preserve the existing system-trust, user-selected certificate, and hostname-exception behavior. If a factory-produced manager cannot preserve it, there is no safe full fix on the present evidence.
- compatibility_contract: compatibility_status is regression_risk: a reviewer confirms the change preserves existing behaviour before publication
- The joint SSLContext finding remains unresolved. A reviewer must establish a factory-produced replacement that preserves system trust, the selected-certificate behavior and the hostname exception before a full fix can be published.
- Run the module build, unit tests, androidTest compilation and a source-level predicate recheck.
- On a device, verify ordinary TLS, selected and rejected certificates, the hostname exception and KeyChain mTLS. Confirm that removing the unused factory does not change connection initialization behavior.

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 75875e2caca6
```

This flag is a publication authorization; build success alone does not approve the finding.

What keeps it review-only after validation:

- compatibility_contract: A reviewer must establish that the replacement preserves the intended certificate and hostname acceptance behavior rather than silently changing what the app trusts.
- compatibility_contract: A review candidate must preserve the existing system-trust, user-selected certificate, and hostname-exception behavior. If a factory-produced manager cannot preserve it, there is no safe full fix on the present evidence.
- compatibility_contract: compatibility_status is regression_risk: a reviewer confirms the change preserves existing behaviour before publication

---

In `ConnectionUtil.reset`, we initialize a `KeyManagerFactory` with a null `KeyStore`, requesting the platform-default key source. RVSec reports the call because its rule requires a generated `KeyStore`, and loading the default source was not observed.

I removed the initialization and its import. This is safe because the factory’s key managers were never retrieved or installed.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/kotlin/eu/fliegendewurst/triliumdroid/sync/ConnectionUtil.kt` — `KeyManagerFactory import`

````kotlin
// Deleted: KeyManagerFactory import
````

#### `app/src/main/kotlin/eu/fliegendewurst/triliumdroid/sync/ConnectionUtil.kt` — `reset`

````kotlin
// Deleted: reset
````

### Unified diff

````diff
diff --git a/app/src/main/kotlin/eu/fliegendewurst/triliumdroid/sync/ConnectionUtil.kt b/app/src/main/kotlin/eu/fliegendewurst/triliumdroid/sync/ConnectionUtil.kt
index b0765f7..28b0245 100644
--- a/app/src/main/kotlin/eu/fliegendewurst/triliumdroid/sync/ConnectionUtil.kt
+++ b/app/src/main/kotlin/eu/fliegendewurst/triliumdroid/sync/ConnectionUtil.kt
@@ -38,7 +38,6 @@ import java.util.concurrent.TimeUnit
 import javax.crypto.Mac
 import javax.crypto.spec.SecretKeySpec
 import javax.net.ssl.HttpsURLConnection
-import javax.net.ssl.KeyManagerFactory
 import javax.net.ssl.SSLContext
 import javax.net.ssl.X509KeyManager
 import kotlin.io.encoding.Base64
@@ -181,10 +180,6 @@ object ConnectionUtil {
 			SyncTrustManager(SyncTrustManager.systemDefault(), serverCert as? X509Certificate)
 
 
-		val keyManagerFactory =
-			KeyManagerFactory.getInstance(KeyManagerFactory.getDefaultAlgorithm())
-		keyManagerFactory.init(null, null)
-
 		val km = object : X509KeyManager {
 			override fun getClientAliases(
 				keyType: String?,
````
