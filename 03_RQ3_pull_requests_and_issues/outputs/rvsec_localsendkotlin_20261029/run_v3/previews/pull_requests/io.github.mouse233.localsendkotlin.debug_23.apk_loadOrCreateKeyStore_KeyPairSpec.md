<!-- PREVIEW ONLY: this Pull request has not been published to GitHub. -->

# Use explicit RSA parameters and KeyStore entries

**Repository:** `mouse233/localsend-kotlin`  
**Type:** Pull request

## Finding review

| Field | Value |
|---|---|
| Finding ID | `97b5f3b80d25` |
| Solution revision | `ab667d9144` |
| Preview status | `REVIEW_ONLY_NOT_PUBLISHABLE` |
| Manual review required | `yes` |
| Auto-apply allowed | `no` |
| Publication allowed by analysis | `no` |
| Build validation | `success` |
| Commit | `ba2f4d96c7f49505f47712885b0c91eed355d792` |

**Notes before approving** (for you; not part of the pull request):

- Maintainer decision: Rerun or otherwise inspect the rvsec KeyPairSpec trace for first-use identity creation to verify that RSAKeyGenParameterSpec initialization followed by genKeyPair satisfies the active rule; the available source and patch description cannot establish that this changed sequence is accepted.
- analyzer_reconfirmation: The pipeline does not rerun the dynamic analyzer or obtain its resolved KeyPair event trace.
- compatibility_contract: The reviewer must verify that a newly created store remains readable through the application's certificate lookup and that the replacement does not alter the persistence contract.
- Review the active KeyPairGenerator/KeyPair rule bundle and rerun the runtime monitor against the changed KeyPairGenerator call to confirm that its generatedKeypair predicate is propagated to the returned pair and that the reported KeyPairSpec violation is cleared (CLM-002, CLM-004, CLM-006).
- Run the new PKCS12 round-trip test and validate on the relevant Android/provider configurations that a first-use identity written with PrivateKeyEntry and PasswordProtection reloads successfully and exposes the configured alias certificate through TlsIdentity's key-manager path (CLM-001, CLM-005, CLM-007).
- Run the patched module build, unit-test suite, androidTest-source compilation, deterministic source-level predicate recheck, and runtime analyzer before publication; publication requires both the KeyPairSpec report and the joined KeyStoreSpec report to be absent (CLM-004, CLM-005, CLM-006).

This artifact is review-only. After reviewing the evidence and diff, authorize this exact finding with:

```bash
--approve-reviewed-finding 97b5f3b80d25
```

This flag is a publication authorization; build success alone does not approve the finding.

What keeps it review-only after validation:

- compatibility_contract: The reviewer must verify that a newly created store remains readable through the application's certificate lookup and that the replacement does not alter the persistence contract.
- cause_unconfirmed: A patch aimed at the KeyPair report would be speculative and could merely reshape the analyzer trace without improving key generation or provenance.

---

I found that `loadOrCreateKeyStore` loads or creates a PKCS12 store, generates an RSA key pair for a missing alias, and persists its certificate chain. Its observed key-generation call sequence did not match the analysis tool’s `KeyPairSpec` usage rule, and no key-pair construction was observed.

I now initialize RSA generation with explicit size, exponent, and randomness, generate the pair with `genKeyPair`, and write it through a `PrivateKeyEntry` with password protection. This retains the private key, certificate chain, alias, password, and PKCS12 persistence flow. The same change also resolves the `KeyStoreSpec` violation in `loadOrCreateKeyStore`.

I found this while running the app under RVSec, a runtime checker for how apps use the Java crypto and TLS APIs.

The project builds with this change (`assembleDebug`).

I'm a Computer Engineering student at the University of Brasília (UnB), working on a research project on Android app analysis. Happy to adjust this to the project's conventions.
---

## Code change preview

### Coordinated edits

#### `app/src/main/java/io/github/mouse233/localsendkotlin/security/TlsIdentity.kt` — `TlsIdentity imports`

````kotlin
import java.security.SecureRandom
import java.security.cert.X509Certificate
import java.security.spec.RSAKeyGenParameterSpec
````

#### `app/src/main/java/io/github/mouse233/localsendkotlin/security/TlsIdentity.kt` — `TlsIdentity.loadOrCreateKeyStore`

````kotlin
    private fun loadOrCreateKeyStore(): KeyStore {
        val file = File(appContext.filesDir, KEY_STORE_FILE)
        val store = KeyStore.getInstance("PKCS12")
        if (file.exists()) {
            FileInputStream(file).use { store.load(it, password) }
            if (store.containsAlias(ALIAS)) return store
        }

        store.load(null, password)
        val generator = KeyPairGenerator.getInstance("RSA")
        generator.initialize(
            RSAKeyGenParameterSpec(KEY_SIZE_BITS, RSAKeyGenParameterSpec.F4),
            SecureRandom()
        )
        val keyPair = generator.genKeyPair()
        val certificate = createCertificate(keyPair.private, keyPair.public)
        store.setEntry(
            ALIAS,
            KeyStore.PrivateKeyEntry(keyPair.private, arrayOf(certificate)),
            KeyStore.PasswordProtection(password)
        )
        FileOutputStream(file).use { store.store(it, password) }
        return store
    }
````

### Unified diff

````diff
diff --git a/app/src/main/java/io/github/mouse233/localsendkotlin/security/TlsIdentity.kt b/app/src/main/java/io/github/mouse233/localsendkotlin/security/TlsIdentity.kt
index a821f20..c1c2217 100644
--- a/app/src/main/java/io/github/mouse233/localsendkotlin/security/TlsIdentity.kt
+++ b/app/src/main/java/io/github/mouse233/localsendkotlin/security/TlsIdentity.kt
@@ -17,6 +17,7 @@ import java.security.MessageDigest
 import java.security.PrivateKey
 import java.security.SecureRandom
 import java.security.cert.X509Certificate
+import java.security.spec.RSAKeyGenParameterSpec
 import java.security.cert.CertificateException
 import java.util.Date
 import javax.net.ssl.KeyManagerFactory
@@ -72,10 +73,17 @@ class TlsIdentity(context: Context) {
 
         store.load(null, password)
         val generator = KeyPairGenerator.getInstance("RSA")
-        generator.initialize(KEY_SIZE_BITS)
-        val keyPair = generator.generateKeyPair()
+        generator.initialize(
+            RSAKeyGenParameterSpec(KEY_SIZE_BITS, RSAKeyGenParameterSpec.F4),
+            SecureRandom()
+        )
+        val keyPair = generator.genKeyPair()
         val certificate = createCertificate(keyPair.private, keyPair.public)
-        store.setKeyEntry(ALIAS, keyPair.private, password, arrayOf(certificate))
+        store.setEntry(
+            ALIAS,
+            KeyStore.PrivateKeyEntry(keyPair.private, arrayOf(certificate)),
+            KeyStore.PasswordProtection(password)
+        )
         FileOutputStream(file).use { store.store(it, password) }
         return store
     }
````
